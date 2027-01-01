---
type: concept
title: "Agent security map"
created: 2026-11-19
tags: ["concept-map"]
---

# Agent security map

**Status:** This map shows how topics in the corpus relate to one another. Its edges represent conceptual links and carry no claim of experimental causality.

## Concept map

```mermaid
flowchart TD
    C0["Prompt injection"]
    C1["Tool sandbox"]
    C2["Stateful tool use"]
    C3["Tool evaluation"]
    C4["Crash recovery"]
    C0 --- C1
    C0 --- C2
    C0 --- C3
    C0 --- C4
```

## Concepts and papers

### [Prompt injection](../concepts/prompt-injection.md)

- [InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents](../sources/arxiv-2403.02691.md)
- [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](../sources/arxiv-2406.13352.md)
- [Assessing Automated Prompt Injection Attacks in Agentic Environments](../sources/arxiv-2606.10525.md)
- [Observability and Fault Injection for LLM-Based Multi-Agent Systems in Software Engineering](../sources/arxiv-2608.24271.md)

### [Tool sandbox](../concepts/tool-sandboxing.md)

- [ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs](../sources/arxiv-2307.16789.md)
- [Mixture-of-Agents Enhances Large Language Model Capabilities](../sources/arxiv-2406.04692.md)
- [WebArena: A Realistic Web Environment for Building Autonomous Agents](../sources/arxiv-2307.13854.md)
- [Identifying the Risks of LM Agents with an LM-Emulated Sandbox](../sources/arxiv-2309.15817.md)
- [InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents](../sources/arxiv-2403.02691.md)
- [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](../sources/arxiv-2404.07972.md)
- [$\tau$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](../sources/arxiv-2406.12045.md)

### [Stateful tool use](../concepts/stateful-tool-use.md)

- [ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs](../sources/arxiv-2307.16789.md)
- [Mixture-of-Agents Enhances Large Language Model Capabilities](../sources/arxiv-2406.04692.md)
- [Identifying the Risks of LM Agents with an LM-Emulated Sandbox](../sources/arxiv-2309.15817.md)
- [InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents](../sources/arxiv-2403.02691.md)
- [$\tau$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](../sources/arxiv-2406.12045.md)
- [ToolSandbox: A Stateful, Conversational, Interactive Evaluation Benchmark for LLM Tool Use Capabilities](../sources/arxiv-2408.04682.md)
- [AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents](../sources/arxiv-2407.18901.md)

### [Tool evaluation](../concepts/tool-evaluation.md)

- [ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs](../sources/arxiv-2307.16789.md)
- [Mixture-of-Agents Enhances Large Language Model Capabilities](../sources/arxiv-2406.04692.md)
- [Identifying the Risks of LM Agents with an LM-Emulated Sandbox](../sources/arxiv-2309.15817.md)
- [InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents](../sources/arxiv-2403.02691.md)
- [$\tau$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](../sources/arxiv-2406.12045.md)
- [ToolSandbox: A Stateful, Conversational, Interactive Evaluation Benchmark for LLM Tool Use Capabilities](../sources/arxiv-2408.04682.md)
- [AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents](../sources/arxiv-2407.18901.md)

### [Crash recovery](../concepts/fault-recovery.md)

- [Where LLM Agents Fail and How They can Learn From Failures](../sources/arxiv-2509.25370.md)
- [Debugging the Debuggers: Failure-Anchored Structured Recovery for Software Engineering Agents](../sources/arxiv-2605.08717.md)
- [TRAJDEBUG: Tracing Error Lifecycle to Identify Critical Failures in Long-Horizon Agent Trajectories](../sources/arxiv-2608.06346.md)
- [When Agent Evaluation Becomes Unreliable: An Empirical Study of Oracle Failures and Configuration-Dependent Measurement in an LLM Agent Benchmark](../sources/arxiv-2610.16067.md)
- [Trial by Trace: Benchmarking AI Agent Harnesses for Reliability and Failure Attribution](../sources/arxiv-2610.32285.md)
- [Observability and Fault Injection for LLM-Based Multi-Agent Systems in Software Engineering](../sources/arxiv-2608.24271.md)
- [From Failed Trajectories to Reliable LLM Agents: Diagnosing and Repairing Harness Flaws](../sources/arxiv-2606.06324.md)

<!-- catalog-discovery:begin -->
## Catalog discovery (awaits review)

Heuristic navigation, not a synthesis or citation claim. See the [complete topic discovery index](../catalog/topic_index.md).

33 catalog entries related to this map:

- [Two Parsers, One Tool Call: Measuring Whether Agent Governance Layers See the Arguments the Tool Receives](../sources/arxiv-2612.50997.md) · `catalog_import_only`
- [TrustContrast: A Minimal-Contrast Benchmark for Over-Refusal and Trust Boundaries in Multi-Agent LLM Systems](../sources/arxiv-2612.50113.md) · `catalog_import_only`
- [The Limits of AI Agent Guardrails: An Empirical Study of Assumptions and Failures](../sources/arxiv-2612.49367.md) · `catalog_import_only`
- [Assayer: Aggressive Compilation, Conservative Release for Tool-Using LLM Agents on Edge Devices](../sources/arxiv-2612.49335.md) · `catalog_import_only`
- [When Agents Don't Take "No": Curbing Guardrail Evasion while Keeping Utility](../sources/arxiv-2612.47713.md) · `catalog_import_only`
- [Cross-Carrier Composition Attacks: A Novel Attack Surface in Pluggable LLM Agent Harnesses](../sources/arxiv-2612.41397.md) · `catalog_import_only`
- [The Impact of the MIT + NO CLAUDE License](../sources/arxiv-2612.40448.md) · `catalog_import_only`
- [DiffScope: Differential Testing of Overeager Behavior in Coding-Agent Harnesses](../sources/arxiv-2612.39844.md) · `catalog_import_only`
- [Scout-and-Probe: Online Label-Free Monitor for Multi-Agent Systems](../sources/arxiv-2612.39801.md) · `catalog_import_only`
- [How Are AI Policies Maintained in Open-Source Software? A Preliminary Study](../sources/arxiv-2612.38696.md) · `catalog_import_only`
- [SkillSpector: A Pre-Publication Security Control for Agent Skills](../sources/arxiv-2612.38115.md) · `catalog_import_only`
- [AgentBridged Sandbox: Multi-Agent Isolation for Secure AI Workflows](../sources/arxiv-2612.38059.md) · `catalog_import_only`
- [PurpAgent: Integrating Security Reasoning into Coding Agents](../sources/arxiv-2612.37651.md) · `catalog_import_only`
- [Lightspeed: Trustworthy Feedback for Agentic Improvement Loops, Tested on CUDA Kernel Optimization](../sources/arxiv-2612.37458.md) · `catalog_import_only`
- [Who Is Watching Now, LLM or Human? How People Supervise AI Agents Once Approval Is Automated](../sources/arxiv-2612.36092.md) · `catalog_import_only`
- [CoPack-Agents: Zero-Swap Memory Reclamation and Phase-Aware KV Scheduling for Co-Located AI Agents](../sources/arxiv-2612.35695.md) · `catalog_import_only`
- [Who Guards the Gatekeepers? Human Oversight in Open-Source Development with AI Coding Agents](../sources/arxiv-2612.34508.md) · `catalog_import_only`
- [Beyond Verified Code: Residual Proof Admission for Agentic Engineering](../sources/arxiv-2612.33645.md) · `catalog_import_only`
- [When AI Writes the Code: Rethinking the Software Engineering Curriculum](../sources/arxiv-2612.32431.md) · `catalog_import_only`
- [The Verification-Stopping Asymmetry in Long-Horizon Coding Agents: A Longitudinal Single-Practitioner Multi-Agent Field Study and Controlled Multi-Repository Agent Ablation](../sources/arxiv-2612.31933.md) · `catalog_import_only`
- [Patch-Bench: Evaluating Data and Privilege Minimization in Skill-Using Agents](../sources/arxiv-2612.30302.md) · `catalog_import_only`
- [Governing an AI-Built Evaluation: A Controlled Study of the audit-xls Agent Skill](../sources/arxiv-2612.27668.md) · `catalog_import_only`
- [STIR: State-Guided Trajectory Intervention and Repair for Agentic Reinforcement Learning](../sources/arxiv-2612.26329.md) · `catalog_import_only`
- [Claimed Fixed, Merged, but Verified? The Verification Gap in Security Review of Agent-Authored Pull Requests](../sources/arxiv-2612.25697.md) · `catalog_import_only`
- [Legate: Trust-Boundary Conformance Testing for AI-Integrated Software](../sources/arxiv-2612.25269.md) · `catalog_import_only`
- [Who Guards the Guard? Measuring and Enforcing Execution Integrity of AI Coding-Agent Security Controls](../sources/arxiv-2612.22175.md) · `catalog_import_only`
- [Decide on a Copy, Act on Behalf: What a Process Sandbox, Can and Cannot Guarantee for Self-Evolving Agents](../sources/arxiv-2612.20339.md) · `catalog_import_only`
- [SWE-SessionSift: Sifting Real Developer Session into Software Agent Tasks](../sources/arxiv-2612.20146.md) · `catalog_import_only`
- [AI Agent Governance with Formal Verification](../sources/arxiv-2612.19882.md) · `catalog_import_only`
- [UNAGI: An Operational Framework for Measuring Developer Performance in Agentic Coding](../sources/arxiv-2612.16094.md) · `catalog_import_only`
- [Execution-Verified Multiagent Pipelines for Natural Language Visualization Code Generation](../sources/arxiv-2612.13330.md) · `catalog_import_only`
- [Agent Control as Code: A Declarative Specification for Cross-Plane Agent Governance](../sources/arxiv-2612.03493.md) · `catalog_import_only`
- [Explicit authorization scope improves LLM-based permission checking in coding agents](../sources/arxiv-2611.39420.md) · `catalog_import_only`
<!-- catalog-discovery:end -->
