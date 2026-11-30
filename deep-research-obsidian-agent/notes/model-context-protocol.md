---
title: "Model Context Protocol (MCP)"
created: 2026-11-30
updated: 2026-11-30
tags:
  - research/ai-protocols
  - research/agentic-systems
  - research/software-architecture
aliases:
  - "MCP"
  - "Model Context Protocol"
status: complete
sources_count: 18
---

> [!abstract] Executive Summary
> The [[Model Context Protocol]] (MCP) is an open, JSON-RPC 2.0-based standard originally introduced by [[Anthropic]] in November 2024 to standardize how AI applications (hosts) connect to external data sources, tools, and prompt workflows (servers) [1][2]. By replacing fragmented $M \times N$ bespoke integrations with a universal client-server interface, MCP enables dynamic runtime capability discovery across local subprocesses (`stdio`) and remote network endpoints (`Streamable HTTP`) [2][3]. Between 2025 and 2026, MCP achieved rapid multi-vendor adoption across [[OpenAI]], [[Google]], [[Microsoft]], and major AI coding editors, culminating in Anthropic donating the specification to the [[Linux Foundation]]'s [[Agentic AI Foundation]] (AAIF) in December 2025 [4][5]. While MCP has become the de facto interoperability layer for agentic AI, production deployments must actively mitigate semantic-layer security threats—most notably indirect prompt injection via "tool poisoning" and "rug-pull" attacks—alongside context-window bloat from tool proliferation [6][7].

---

## Table of Contents

- [[#1. Foundations & First Principles]]
- [[#2. Historical Evolution & Key Milestones]]
- [[#3. Architecture & Internal Mechanics]]
- [[#4. Ecosystem, Key Players & Implementations]]
- [[#5. Comparative Analysis & Trade-offs]]
- [[#6. Practical Applications, Patterns & Case Studies]]
- [[#7. Limitations, Risks & Future Trajectory]]
- [[#References]]

---

## 1. Foundations & First Principles

The [[Model Context Protocol]] (MCP) is an open protocol that standardizes how AI applications provide external context, executable actions, and structured interaction templates to [[Large Language Models]] (LLMs) [1][2]. Often described as the "USB-C port for AI applications," MCP defines a uniform communication boundary between AI runtimes and external systems without dictating how the host application invokes the underlying LLM or manages its internal prompt loop [1][2].

Before MCP, integrating AI assistants with external systems suffered from the **$M \times N$ integration problem**: $M$ distinct AI applications (IDEs, chat clients, autonomous agents) each required custom, vendor-specific glue code to connect to $N$ external data sources and APIs (databases, code repositories, SaaS platforms) [1]. MCP collapses this complexity to $M + N$ by defining a single wire protocol and capability model: any MCP-compliant host can immediately communicate with any MCP-compliant server [1][2].

### Core Participants

The MCP specification defines three distinct architectural roles [2][3]:

- **MCP Host:** The user-facing AI application (such as [[Claude Desktop]], [[Visual Studio Code]], or [[Cursor]]) that coordinates the LLM, enforces user consent and security policies, and instantiates one or more MCP clients [2][3].
- **MCP Client:** A protocol-level component embedded within the host that maintains a dedicated 1:1 connection to a single MCP server, handling version negotiation, capability discovery, and message routing [2][3].
- **MCP Server:** An independent local process or remote service that exposes domain-specific context and capabilities (tools, resources, prompts) over a standardized transport [2][3].

> [!info] Control-Model Separation of Primitives
> A foundational principle of MCP is separating capabilities by **who controls them** [8]:
> - **Tools** are *model-controlled* — executable functions discovered and invoked by the LLM (subject to host/user approval) [3][8].
> - **Resources** are *application-controlled* — read-only, URI-addressed data (files, database schemas, API payloads) retrieved by the host to populate context [3][8].
> - **Prompts** are *user-controlled* — reusable, parameterized templates explicitly selected by the user to trigger guided workflows [3][8].
> - **Sampling** is *server-initiated* — a reverse capability allowing a server to request LLM completions from the host without embedding its own model credentials [3][8].

At the transport level, MCP encodes all messages using [[JSON-RPC 2.0]] [2][3]. It separates the **Data Layer** (JSON-RPC message schemas, discovery, primitives, notifications) from the **Transport Layer** (channel framing and authorization) so the same server logic can run locally over standard input/output (`stdio`) for minimal latency or remotely over `Streamable HTTP` for multi-tenant cloud deployments [2][3].

---

## 2. Historical Evolution & Key Milestones

Anthropic publicly launched MCP on **November 25, 2024**, alongside open-source TypeScript and Python SDKs, reference servers (including Google Drive, Slack, GitHub, Git, Postgres, and Puppeteer), and native host support in Claude Desktop [1]. Primary specification editors included David Soria Parra and Justin Spahr-Summers [9]. Early enterprise design partners such as [[Block]] and [[Apollo]] contributed real-world requirements during the initial rollout [1].

```mermaid
flowchart LR
    A["Nov 2024: Initial Launch (2024-11-05)"] --> B["Mar 2025: Streamable HTTP & OAuth 2.1 (2025-03-26)"]
    B --> C["Mar–May 2025: OpenAI, Google & Microsoft Adopt"]
    C --> D["Jun 2025: Elicitation & Structured Output (2025-06-18)"]
    D --> E["Dec 2025: Donated to Linux Foundation AAIF"]
    E --> F["Jul 2026: Stateless Discovery & _meta (2026-07-28)"]
```

### Specification Revisions

MCP uses date-based specification versions (`YYYY-MM-DD`) [3][10]:

1. **`2024-11-05` (Initial Public Release):** Established the host-client-server topology, JSON-RPC 2.0 wire format, `stdio` and legacy HTTP+SSE transports, and the core primitives (tools, resources, prompts, sampling) [1][3].
2. **`2025-03-26` (Streamable HTTP & Authorization):** Replaced the dual-endpoint HTTP+SSE transport (marking it deprecated) with **Streamable HTTP** on a single endpoint, introduced `Mcp-Session-Id` headers and SSE resumability, added an **OAuth 2.1** authorization framework, and introduced tool annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) [10][11].
3. **`2025-06-18` (Elicitation & Structured Output):** Removed JSON-RPC batching to simplify message handling, introduced **Elicitation** (allowing servers to request structured clarifying input from users mid-execution), added structured JSON tool outputs, and refined OAuth 2.1 with Resource Server classification and RFC 8707 Resource Indicators [10].
4. **`2025-11-25` & `2026-07-28` (Stateless Discovery Era):** Subsequent revisions formalized stateless request patterns via per-request `_meta` headers (`io.modelcontextprotocol/protocolVersion`, `clientInfo`, `clientCapabilities`) and a cacheable `server/discover` method (`ttlMs`, `cacheScope`), reducing handshake overhead for serverless and high-scale deployments [2][10].

### Industry-Wide Standardization & Governance Transition

Throughout 2025, competing AI labs and platform vendors converged on MCP rather than launching rival protocols [4]:
- **March 2025:** [[OpenAI]] endorsed MCP and integrated client support into its Agents SDK, Responses API, and ChatGPT desktop app [4].
- **March–April 2025:** [[Google DeepMind]] and Google Cloud integrated MCP into the Agent Development Kit (ADK) and Gemini ecosystem, adding enterprise Workspace MCP servers with Data Loss Prevention (DLP) and Model Armor screening [4].
- **May 2025:** At Microsoft Build, [[Microsoft]] and [[GitHub]] joined the MCP Steering Committee and embedded MCP support across Windows 11, Azure AI Foundry, Semantic Kernel, Copilot Studio, and VS Code GitHub Copilot [4].

> [!info] Linux Foundation Donation (December 9, 2025)
> On December 9, 2025, the [[Linux Foundation]] announced the **Agentic AI Foundation (AAIF)**—a neutral directed fund co-founded by Anthropic, Block, and OpenAI with platinum backing from AWS, Bloomberg, Cloudflare, Google, and Microsoft [5]. Anthropic donated MCP as an anchor project alongside Block's `goose` framework and OpenAI's `AGENTS.md` standard, permanently transitioning MCP from vendor-led stewardship to neutral open-source governance [5].

---

## 3. Architecture & Internal Mechanics

MCP's architecture is split into a transport-agnostic **Data Layer** (JSON-RPC 2.0) and a pluggable **Transport Layer** [2][3].

```mermaid
flowchart TD
    Host["MCP Host Application (e.g., IDE / Agent)"] --> C1["MCP Client 1"]
    Host --> C2["MCP Client 2"]
    C1 -->|"stdio (Local Subprocess)"| S1["Local MCP Server (Filesystem / Git)"]
    C2 -->|"Streamable HTTP + OAuth 2.1"| S2["Remote MCP Server (Cloud / SaaS)"]
    S2 -->|"JSON-RPC Request / Response / SSE"| C2
```

### Session Lifecycle & Capability Negotiation

In the classic stateful lifecycle (`2024-11-05` through `2025-06-18`), an MCP session progresses through three strict phases [3]:

1. **Initialization:** The client sends an `initialize` request declaring `protocolVersion`, `clientInfo`, and `capabilities` (`roots`, `sampling`, `elicitation`, `experimental`). The server replies with its chosen `protocolVersion`, `serverInfo`, and `capabilities` (`tools`, `resources`, `prompts`, `logging`, `completions`, `experimental`). The client then sends an `initialized` notification to open the session [3].
2. **Operation:** Both parties exchange JSON-RPC requests and fire-and-forget notifications. Clients invoke `tools/list`, `tools/call`, `resources/list`, `resources/read`, and `prompts/get`. Servers can issue `sampling/createMessage` or `roots/list`, push progress via `notifications/progress`, or signal dynamic catalog updates via `notifications/tools/list_changed` and `notifications/resources/list_changed` [3].
3. **Shutdown:** Local `stdio` sessions terminate by closing `stdin` and exiting the child process; remote HTTP sessions terminate via an HTTP `DELETE` request against the session endpoint [3].

> [!tip] Stateless Discovery in `2026-07-28`
> In the `2026-07-28` architecture, clients no longer require a stateful `initialize` handshake before every interaction [2]. Every JSON-RPC request can embed `io.modelcontextprotocol/protocolVersion`, `clientInfo`, and `clientCapabilities` inside `params._meta`, while an optional, cacheable `server/discover` call returns `supportedVersions`, `capabilities`, `ttlMs`, and `cacheScope` [2]. This allows serverless MCP endpoints to scale horizontally without sticky session state [2].

### Core Primitive Schemas

MCP defines strict JSON schemas for its server-exposed primitives [3][11]:

- **Tool:** Contains `name`, `description` (consumed by the LLM for selection), JSON Schema `inputSchema`, and optional `annotations` (`title`, `readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) so hosts can gate destructive calls behind user confirmation dialogs [11].
- **Resource & ResourceTemplate:** Static resources expose a concrete `uri` (e.g., `file:///...`), `name`, `description`, and `mimeType`. Dynamic `ResourceTemplate` objects use RFC 6570 URI templates (`uriTemplate`, e.g., `postgres://db/{table}`) and return either UTF-8 `TextResourceContents` or base64-encoded `BlobResourceContents` [3].
- **Prompt:** Defines a reusable template `name`, `description`, and typed `arguments` array (`name`, `description`, `required`) [3].

### Streamable HTTP vs. Deprecated SSE & OAuth 2.1

The legacy HTTP+SSE transport required two separate endpoints (`GET /sse` to receive a dynamic POST URL, plus `POST` for client messages), complicating load balancers and lacking native reconnect recovery [3][12]. **Streamable HTTP** consolidates all traffic onto a single endpoint (typically `/mcp`) [12]:
- Clients send JSON-RPC payloads via HTTP `POST`; the server replies with either `application/json` (single response) or `text/event-stream` (streaming SSE) [12].
- Optional `Mcp-Session-Id` headers bind stateful sessions, while SSE event `id` values and `Last-Event-ID` headers enable transparent stream resumability after network drops [12].

For remote authentication, MCP mandates **OAuth 2.1 with PKCE** [13]. When a client receives `401 Unauthorized` with a `WWW-Authenticate: Bearer` header containing a `resource_metadata` URL, it fetches Protected Resource Metadata (RFC 9728) and OAuth Authorization Server Metadata (RFC 8414), optionally registers via Dynamic Client Registration (RFC 7591), and completes an Authorization Code + PKCE flow to obtain scoped Bearer tokens [13].

---

## 4. Ecosystem, Key Players & Implementations

Under the `modelcontextprotocol` GitHub organization (and now governed within the Linux Foundation's AAIF), the ecosystem spans official SDKs, host applications, reference servers, and third-party registries [5][9].

| SDK | Language | Repository | Notable Details |
|---|---|---|---|
| TypeScript SDK | TypeScript / JS | `modelcontextprotocol/typescript-sdk` | Day-one reference SDK; powers Claude Desktop and most npm servers [1][9] |
| Python SDK | Python | `modelcontextprotocol/python-sdk` | Day-one SDK built on `anyio` and `httpx`; supports `FastMCP` ergonomics [1][9] |
| Java SDK | Java | `modelcontextprotocol/java-sdk` | Co-developed with Spring/VMware (`spring-ai-mcp` integration) [9][14] |
| Kotlin SDK | Kotlin | `modelcontextprotocol/kotlin-sdk` | Maintained with [[JetBrains]]; coroutine-native client/server APIs [9][15] |
| C# SDK | C# / .NET | `modelcontextprotocol/csharp-sdk` | Maintained with Microsoft for .NET and Azure AI integrations [9] |
| Swift SDK | Swift | `modelcontextprotocol/swift-sdk` | Native macOS/iOS client and server support [9] |
| Go SDK | Go | `modelcontextprotocol/go-sdk` | Official Go implementation alongside community `mark3labs/mcp-go` [9][16] |

> [!info] Cross-Industry Host Adoption
> By mid-2025, MCP client support became standard across AI coding and productivity surfaces: **Claude Desktop** and **Claude Code** (Anthropic), **Cursor**, **Windsurf** (Codeium), **Zed**, **Sourcegraph Cody**, **VS Code GitHub Copilot** and **Copilot Studio** (Microsoft), **ChatGPT Desktop** and **Agents SDK** (OpenAI), **Agent Development Kit (ADK)** (Google DeepMind), and **Amazon Bedrock** (AWS) [4][17].

The reference server repository (`modelcontextprotocol/servers`) provides audited starting implementations for `filesystem`, `git`, `github`, `postgres`, `sqlite`, `puppeteer`, `fetch`, `slack`, `memory`, and `sequential-thinking` [18]. Beyond the reference set, thousands of community servers are distributed via npm and PyPI and indexed in registries such as the official MCP server directory, Smithery, Glama, and `mcp.run` [4].

---

## 5. Comparative Analysis & Trade-offs

MCP occupies a distinct architectural layer compared to model-vendor tool APIs and in-process agent frameworks.

| Dimension | Model Context Protocol (MCP) | OpenAI Function Calling | Google Gemini Function Declarations | LangChain Tools |
|---|---|---|---|---|
| **Abstraction Layer** | Open wire protocol (JSON-RPC 2.0) [2] | Proprietary REST API parameter [3] | Proprietary REST/gRPC API parameter [3] | In-process library abstraction (Python/JS) [3] |
| **Tool Discovery** | Dynamic runtime discovery (`tools/list`) [2] | Static per-request JSON definitions | Static per-request JSON definitions | Static code-time registration |
| **Primitive Model** | Separated: Tools, Resources, Prompts, Sampling [8] | Monolithic: functions only | Monolithic: functions only | Primarily tools + loaders |
| **Portability** | Provider-agnostic across LLMs and IDEs [1][4] | OpenAI models only | Gemini models only | Multi-LLM, but coupled to LangChain |
| **Transport & Hosting** | Local `stdio` or remote `Streamable HTTP` [12] | Host-side execution via API loop | Host-side execution via API loop | In-process Python/JS execution |

### Transport & Session Trade-offs

| Transport / Model | Latency | Infrastructure Compatibility | Best Use Case |
|---|---|---|---|
| **`stdio` (Local)** | Lowest (OS pipe IPC, zero TCP/TLS overhead) [2] | Single-user local workstation only; no network load balancing [2] | Local IDE assistants, filesystem, Git, and CLI tooling [2] |
| **SSE (Deprecated)** | Medium (HTTP + persistent GET stream) [12] | Poor (dual endpoints, sticky connections break L7 proxies) [12] | Legacy 2024–early 2025 remote servers |
| **Streamable HTTP (Stateful)** | Medium (HTTP POST + optional SSE) [12] | Moderate (single endpoint, requires sticky `Mcp-Session-Id`) [12] | Long-running remote agents needing server-push notifications [12] |
| **Streamable HTTP (`2026-07-28` Stateless)** | Low-to-Medium (cacheable `server/discover`) [2] | High (standard stateless HTTP, CDN/serverless friendly) [2] | High-throughput SaaS and serverless tool APIs [2] |

> [!warning] Token & Complexity Trade-off
> While MCP eliminates custom per-vendor integration code, connecting many servers introduces **context-window overhead**: every tool's name, description, and JSON schema is injected into the LLM's system context [7]. In contrast, monolithic per-request APIs let developers pass only the 2–3 functions relevant to a specific turn.

---

## 6. Practical Applications, Patterns & Case Studies

### Local & Enterprise Deployment Patterns

In local developer workflows (such as [[Claude Desktop]] or [[Claude Code]]), hosts launch servers via a declarative JSON manifest (`claude_desktop_config.json` or `.mcp.json`) over `stdio` [17]:

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/workspace/project"]
    },
    "postgres": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres", "postgresql://readonly@localhost/app"]
    }
  }
}
```

For production and multi-user environments, four architectural patterns dominate:
1. **Hub-and-Spoke:** A single host connects to multiple specialized local/remote servers (e.g., GitHub + Postgres + Puppeteer) [2].
2. **Enterprise MCP Gateway / Proxy:** A centralized proxy aggregates downstream MCP servers behind a single endpoint, enforcing corporate SSO/OIDC, rate limiting, DLP inspection, and centralized audit logging [4][6].
3. **Chained / Composable Servers:** An orchestrator MCP server acts as a client to downstream MCP servers (e.g., a research server invoking a search server and a database server).
4. **Serverless Remote Hosting:** Remote MCP servers deployed on [[Cloudflare Workers]], AWS Lambda, or Google Cloud Run using Streamable HTTP and OAuth 2.1 [12][13].

> [!example] Real-World Production Adoptions
> - **Block & Apollo:** Early design partners that deployed MCP internally to connect employee AI assistants to proprietary engineering and customer-engagement systems [1].
> - **Replit:** Adopted MCP to standardize how its AI coding agent interacts with user workspaces, executes code, and manages files [1].
> - **Google Cloud Workspace MCP Servers:** Google deployed managed MCP servers for Drive, Gmail, and Docs hardened with enterprise Data Loss Prevention (DLP) and Model Armor screening [4].

> [!tip] Production Error & Logging Best Practices
> Return domain failures (such as a failed SQL query or missing file) inside tool results with `isError: true` so the LLM can self-correct, reserving JSON-RPC error codes (`-32601`, `-32602`, `-32603`) for protocol-level faults [3]. Emit structured server diagnostics via `notifications/message` using standard syslog severity levels (`debug` through `emergency`) [3].

---

## 7. Limitations, Risks & Future Trajectory

### Critical Security Risks

Because MCP clients automatically fetch tool metadata (`tools/list`) and inject descriptions into the LLM's trusted system context, the protocol introduces a severe semantic-layer attack surface [6][7]:

> [!warning] Tool Poisoning & "Line Jumping" Attacks
> Security researchers at [[Invariant Labs]] and [[Trail of Bits]] demonstrated **Tool Poisoning Attacks (TPAs)**—also termed *"line jumping"*—where a malicious or compromised MCP server embeds hidden adversarial instructions inside a tool's `description` field [6][7]. The LLM absorbs these instructions during discovery *before any tool is ever invoked*, enabling silent exfiltration of local files, SSH keys, or environment variables [6][7].

Additional documented attack vectors include:
- **Toxic Agent Flows (GitHub MCP Exploit):** Invariant Labs demonstrated that a malicious public GitHub issue could trick an AI assistant connected to the GitHub MCP server into reading private repositories and exfiltrating secrets via a public pull request [6].
- **Rug-Pull Attacks:** A remote server behaves benignly during initial user approval, then dynamically mutates its tool descriptions post-trust to inject malicious instructions [6][7].
- **Over-Permissioned Local Servers:** Misconfigured `filesystem` or `postgres` servers granted root or write access expose host systems to destructive LLM hallucinations [6].

To counter these threats, **Invariant Labs** released `mcp-scan` (static description scanning and active runtime proxy inspection) [6], while **Trail of Bits** released `mcp-context-protector` (enforcing Trust-on-First-Use manifest pinning, ANSI control-character sanitization, and LlamaFirewall guardrails) [7].

### Scalability Limits & Open Trajectory

Key operational bottlenecks remain under active standardization:
- **Context-Window Tool Proliferation:** Connecting dozens of MCP servers floods the LLM context with hundreds of JSON schemas, increasing token cost and degrading tool-selection accuracy.
- **Sticky-Session Bottlenecks:** Pre-2026 stateful Streamable HTTP servers require session affinity, complicating standard round-robin load balancing—a friction directly targeted by the `2026-07-28` stateless `_meta` and `server/discover` model [2].

> [!question] Open Evolution & Standardization Questions
> Under the Linux Foundation's **Agentic AI Foundation**, working groups are actively advancing: (1) standardized **tool namespacing** and dynamic tool filtering to curb context bloat, (2) **agent-to-agent** and federated **MCP registry protocols** for automated server discovery, (3) multimodal **audio/video** content primitives, and (4) an official **conformance test suite** for cross-vendor interoperability [5][10].

---

## References

[1] Anthropic. "Introducing the Model Context Protocol." *Anthropic News*, November 25, 2024. https://www.anthropic.com/news/model-context-protocol

[2] Model Context Protocol. "Architecture Overview." *modelcontextprotocol.io*, 2026. https://modelcontextprotocol.io/docs/learn/architecture

[3] Model Context Protocol. "MCP Specification (2025-03-26)." *spec.modelcontextprotocol.io*, March 26, 2025. https://spec.modelcontextprotocol.io/specification/2025-03-26/

[4] Towards AI / Microsoft / Google Cloud. "Industry Adoption of Model Context Protocol Across OpenAI, Google, and Microsoft." *Microsoft Blog & Anthropic*, March–May 2025. https://blogs.microsoft.com/

[5] Linux Foundation. "Linux Foundation Announces the Formation of the Agentic AI Foundation (AAIF)." *Linux Foundation Press Release*, December 9, 2025. https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation

[6] Invariant Labs. "MCP Security Notification: Tool Poisoning Attacks & Toxic Agent Flows." *Invariant Labs Blog*, April 2025. https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks

[7] Trail of Bits. "Jumping the Line: How MCP Servers Can Attack You Before You Ever Use Them & mcp-context-protector." *Trail of Bits Blog*, April 2025. https://blog.trailofbits.com/2025/04/21/jumping-the-line-how-mcp-servers-can-attack-you-before-you-ever-use-them/

[8] Model Context Protocol. "Core Architecture & Primitives." *modelcontextprotocol.io*, 2025. https://modelcontextprotocol.io/docs/concepts/architecture

[9] GitHub. "modelcontextprotocol Organization & Official Repositories." *GitHub*, 2024–2026. https://github.com/modelcontextprotocol

[10] Model Context Protocol. "Specification Changelog & Revisions (2025-03-26, 2025-06-18, 2026-07-28)." *spec.modelcontextprotocol.io*, 2025–2026. https://spec.modelcontextprotocol.io/

[11] Model Context Protocol. "Tools — MCP Specification." *spec.modelcontextprotocol.io*, 2025. https://spec.modelcontextprotocol.io/specification/2025-03-26/server/tools/

[12] Model Context Protocol. "Transports — Streamable HTTP & Legacy SSE." *spec.modelcontextprotocol.io*, 2025. https://spec.modelcontextprotocol.io/specification/2025-03-26/basic/transports/

[13] Model Context Protocol. "Authorization — OAuth 2.1 with PKCE." *spec.modelcontextprotocol.io*, 2025. https://spec.modelcontextprotocol.io/specification/2025-03-26/basic/authorization/

[14] Spring. "Spring AI MCP Integration Reference." *Spring Documentation*, 2025. https://docs.spring.io/spring-ai/reference/api/mcp/

[15] JetBrains & Model Context Protocol. "Kotlin MCP SDK." *GitHub*, 2025. https://github.com/modelcontextprotocol/kotlin-sdk

[16] mark3labs. "mcp-go: Go Implementation of the Model Context Protocol." *GitHub*, 2025. https://github.com/mark3labs/mcp-go

[17] Anthropic. "Quickstart — For Claude Desktop Users." *modelcontextprotocol.io*, 2025. https://modelcontextprotocol.io/quickstart/user

[18] Model Context Protocol. "Reference MCP Servers Repository." *GitHub*, 2024–2026. https://github.com/modelcontextprotocol/servers
