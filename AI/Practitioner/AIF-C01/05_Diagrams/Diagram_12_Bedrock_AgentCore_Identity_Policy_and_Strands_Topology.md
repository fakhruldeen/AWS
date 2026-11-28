# 📐 Diagram 12: Amazon Bedrock AgentCore Identity, Policy & Strands Agents Topology (`v1.2`)

> **Exam Domains:** Domain 2 (`Task 2.1` & `Task 2.3`) & Domain 5 (`Task 5.1`)  
> **Key Exam Concepts:** `Strands Agents` SDK, `Amazon Bedrock AgentCore` (`Runtime`, `Memory`, `Gateway`, `Identity`, `Policy`, `Observability`), Model Context Protocol (`MCP`).

---

## Production Enterprise Agentic Security & Execution Topology

```mermaid
flowchart LR
    User["Authenticated Enterprise User"] -->|"Session Request"| Runtime["Amazon Bedrock AgentCore Runtime<br/>(Serverless Isolated Session)<br/>Running Strands Agents SDK"]
    Runtime <-->|"Short-Term & Long-Term Context"| Memory["AgentCore Memory"]
    Runtime -->|"Proposed Tool Call"| Policy["Policy in AgentCore<br/>(Deterministic Allow / Forbid Check)"]
    Policy -->|"Forbid"| Block["Action Blocked & Logged"]
    Policy -->|"Allow"| Identity["AgentCore Identity<br/>(Scoped OAuth / IAM Delegation)"]
    Identity --> Gateway["AgentCore Gateway<br/>(MCP Protocol Adapter)"]
    Gateway -->|"MCP Tool Execution"| Tools["Enterprise APIs / AWS Lambda /<br/>Bedrock Knowledge Bases"]
    Runtime -.->|"Traces & Step Logs"| Obs["AgentCore Observability &<br/>CloudWatch / CloudTrail"]
```

---

## 🎯 Exam Takeaways
- **`Strands Agents`** = open-source Python SDK to *build* model-driven agents with `MCP`.
- **`AgentCore Identity`** = scoped user-delegated OAuth/IAM credentials for agents.
- **`Policy in AgentCore`** = deterministic allow/forbid policy gate inspected *before* any tool executes.
