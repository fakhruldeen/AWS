# ⚖️ Distinction 14: AWS 2026 Agentic & AI Productivity Stack — Strands Agents vs. Bedrock AgentCore vs. Kiro vs. Amazon Quick vs. AWS Transform

> **Blueprint Alignment:** Official Exam Guide `v1.2` (October 29, 2026) — Tasks `1.3`, `2.1`, `2.3`, `5.1`  
> **Domains:** Domain 1, Domain 2, Domain 5

---

## 1. Exact Role Comparison Matrix

| AWS Offering | Category in `v1.2` | What It Does | When to Pick It on the Exam |
| :--- | :--- | :--- | :--- |
| **Strands Agents** | Developer Tools | Open-source, model-driven **Python SDK** for building single- and multi-agent apps with native `MCP` tool support | *"Developers want an open-source AWS SDK to write model-driven multi-agent code with MCP tools"* |
| **Amazon Bedrock AgentCore** | Machine Learning | Serverless **enterprise production platform** for agents (`Runtime`, `Memory`, `Gateway/MCP`, `Identity`, `Policy`, `Observability`) | *"Deploy, isolate, scale, monitor, and enforce user-delegated Identity & deterministic tool Policies on production agents"* |
| **Kiro** | Developer Tools | **Agentic AI IDE** built around **spec-driven development** (requirements → design specs → tasks → verified code) | *"Engineering team wants an AWS agentic IDE for spec-driven software development"* |
| **Amazon Quick** | Analytics & GenAI | Unified **AI-powered BI, natural-language analytics, research, and enterprise workflow workspace** | *"Business analysts want no-code natural-language Q&A over corporate dashboards and documents"* |
| **AWS Transform** | Machine Learning | **Agentic AI modernization service** automating upgrades of legacy `.NET`, `Java`, `VMware`, and `Mainframe` workloads | *"Automate large-scale modernization and migration of legacy mainframe/Java/.NET applications"* |

---

## 2. How They Fit Together
- **Build an agent:** Write code with **`Strands Agents`** (using **`MCP`** tools) inside **`Kiro`**.
- **Run & secure it at scale:** Deploy to **`Amazon Bedrock AgentCore`** (`AgentCore Runtime` + `AgentCore Memory` + `AgentCore Gateway` + `AgentCore Identity` + `Policy in AgentCore`).
- **Empower non-developers / modernize legacy apps:** Use **`Amazon Quick`** for business intelligence/workflows and **`AWS Transform`** for legacy application modernization.
