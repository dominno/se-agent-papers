---
type: concept
title: "Testing and validation map"
created: 2026-11-19
tags: ["concept-map"]
---

# Testing and validation map

**Status:** This map shows how topics in the corpus relate to one another. Its edges represent conceptual links and carry no claim of experimental causality.

## Concept map

```mermaid
flowchart TD
    C0["Unit tests"]
    C1["Mutation testing"]
    C2["Regression tests"]
    C3["Acceptance tests"]
    C4["Agent and LLM benchmarks"]
    C0 --- C1
    C0 --- C2
    C0 --- C3
    C0 --- C4
```

## How to interpret a passing test

- **Task outcomes and process quality.** AgentLens classified 122 of 1,136 successful runs as Lucky Passes. Fifteen of those runs used a valid alternative strategy. [Table 23](https://arxiv.org/pdf/2605.12925v5#page=35)
- **Task outcomes and harness behavior.** In TraceTrial-Bench, 1,065 of 3,420 runs completed the task despite failing at least one harness criterion. [Table 10](https://arxiv.org/pdf/2610.32285v1#page=19)
- **Consistency across repeated trials.** In τ-bench, pass^k requires success in all k attempts on the same task. For GPT-4o in retail, pass^1 was 61.2% and pass^8 fell below 25%. [Definition](https://arxiv.org/pdf/2406.12045v1#page=5) · [Table 2 and Figure 4](https://arxiv.org/pdf/2406.12045v1#page=7)

## Concepts and papers

### [Unit tests](../concepts/unit-testing.md)

- [AgentCoder: Multi-Agent-based Code Generation with Iterative Testing and Optimisation](../sources/arxiv-2312.13010.md)
- [DocPrompting: Generating Code by Retrieving the Docs](../sources/arxiv-2207.05987.md)
- [CodeT: Code Generation with Generated Tests](../sources/arxiv-2207.10397.md)
- [RepoCoder: Repository-Level Code Completion Through Iterative Retrieval and Generation](../sources/arxiv-2303.12570.md)
- [Code Generation with AlphaCodium: From Prompt Engineering to Flow Engineering](../sources/arxiv-2401.08500.md)
- [Automated Unit Test Improvement using Large Language Models at Meta](../sources/arxiv-2402.09171.md)
- [Repoformer: Selective Retrieval for Repository-Level Code Completion](../sources/arxiv-2403.10059.md)

### [Mutation testing](../concepts/mutation-testing.md)

- [Does mutation testing improve testing practices?](../sources/arxiv-2103.07189.md)

### [Regression tests](../concepts/regression-testing.md)

- [SWE-Chain: Benchmarking Coding Agents on Chained Release-Level Package Upgrades](../sources/arxiv-2605.14415.md)
- [RoadmapBench: Evaluating Long-Horizon Agentic Software Development Across Version Upgrades](../sources/arxiv-2605.15846.md)
- [Predictive Test Selection](../sources/arxiv-1810.05286.md)
- [Does mutation testing improve testing practices?](../sources/arxiv-2103.07189.md)
- [Fine-Grained Assertion-Based Test Selection](../sources/arxiv-2403.16001.md)

### [Acceptance tests](../concepts/acceptance-testing.md)

- [WebArena: A Realistic Web Environment for Building Autonomous Agents](../sources/arxiv-2307.13854.md)
- [AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents](../sources/arxiv-2407.18901.md)
- [FeatureBench: Benchmarking Agentic Coding for Complex Feature Development](../sources/arxiv-2602.10975.md)
- [SWE-INTERACT: Reimagining SWE Benchmarks as User-Driven Long-Horizon Coding Sessions](../sources/arxiv-2606.30573.md)

### [Agent and LLM benchmarks](../concepts/benchmarks.md)

- [AgentCoder: Multi-Agent-based Code Generation with Iterative Testing and Optimisation](../sources/arxiv-2312.13010.md)
- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](../sources/arxiv-2405.15793.md)
- [SWE-Doctor: Guiding Software Engineering Agents with Runtime Diagnosis from Multi-Faceted Bug Reproduction Tests](../sources/arxiv-2607.00990.md)
- [Can Large Language Models Resolve Real Java Merge Conflicts? An Evaluation with a Calibrated LLM-as-Judge](../sources/arxiv-2607.27674.md)
- [Harness-of-Harness: Multi-Day Autonomous Software Development with Continual Improvement](../sources/arxiv-2609.01481.md)
- [ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs](../sources/arxiv-2307.16789.md)
- [WebArena: A Realistic Web Environment for Building Autonomous Agents](../sources/arxiv-2307.13854.md)

<!-- catalog-discovery:begin -->
## Catalog discovery (awaits review)

Heuristic navigation, not a synthesis or citation claim. See the [complete topic discovery index](../catalog/topic_index.md).

221 catalog entries related to this map:

- [Can We Catch Silent Handoff Failures in Agent Teams Before Code Exists? A Metamorphic Testing Approach](../sources/arxiv-2612.51150.md) · `catalog_import_only`
- [Verifying the Verifiers: A Calibrated Audit of 15 Agent Benchmarks](../sources/arxiv-2612.50941.md) · `catalog_import_only`
- [EviFix: Strategy-Constrained Evidence Reasoning for Automated Vulnerability Repair](../sources/arxiv-2612.50929.md) · `catalog_import_only`
- [SWE-Steer: Evaluating Agent Correction from Error-State Software Engineering Sessions](../sources/arxiv-2612.50907.md) · `catalog_import_only`
- [SWE-Unship: When Passing Tests Should Fail](../sources/arxiv-2612.50871.md) · `catalog_import_only`
- [RLReviewer: Structured Code Review Comment Generation with Verification-Guided Reinforcement Learning](../sources/arxiv-2612.50659.md) · `catalog_import_only`
- [XTwin: A Zero-Middleware Governance and Reliability Microkernel for Always-On LLM Agents](../sources/arxiv-2612.50241.md) · `catalog_import_only`
- [WebDevHorizon: Evaluating Coding Agents on Complete Web Feature Delivery](../sources/arxiv-2612.50184.md) · `catalog_import_only`
- [EvoCost: Cost-Effective Agents via Harness Self-Evolution](../sources/arxiv-2612.50163.md) · `catalog_import_only`
- [TrustContrast: A Minimal-Contrast Benchmark for Over-Refusal and Trust Boundaries in Multi-Agent LLM Systems](../sources/arxiv-2612.50113.md) · `catalog_import_only`
- [Sensitive Benchmark, Inert Patches: A Positive-Controlled Replay of Budgeted LLM Agents for Repository Performance Optimization](../sources/arxiv-2612.49863.md) · `catalog_import_only`
- [Decision instability beyond retrieval metrics in consolidated agent memory](../sources/arxiv-2612.49782.md) · `catalog_import_only`
- [Spire: Agentic Verification for Stronger Guarantees in Real-World Rust Systems](../sources/arxiv-2612.49650.md) · `catalog_import_only`
- [How Faithful Is Environment Generation? Shared Drift in LLM-Built Benchmarks](../sources/arxiv-2612.49496.md) · `catalog_import_only`
- [FullStackArena: Evaluating Browser Agents in Dynamic and Temporally Evolving Full-Stack Environments](../sources/arxiv-2612.49404.md) · `catalog_import_only`
- [Does a Benchmark Auditor Beat Flagging Everything? Pricing Defects in Evaluation Environments by Expected Loss](../sources/arxiv-2612.49351.md) · `catalog_import_only`
- [Framed or Unframed? What D-POAF Adds to AI Coding Agents: Context, Traceability and Governed Adaptation](../sources/arxiv-2612.49169.md) · `catalog_import_only`
- [When Agents Don't Take "No": Curbing Guardrail Evasion while Keeping Utility](../sources/arxiv-2612.47713.md) · `catalog_import_only`
- [RealCodeBench: Bridging the Gap Between Coding Agent Benchmarks and Real-World Experience](../sources/arxiv-2612.46964.md) · `catalog_import_only`
- [When Requirements Leave Choices Open: How Coding Agents Ask, Assume, and Implement](../sources/arxiv-2612.46079.md) · `catalog_import_only`
- [FlashCodeReview: Efficient Agentic Code Review with Breadth-First Reasoning](../sources/arxiv-2612.45092.md) · `catalog_import_only`
- [webProgramBench: Can Coding Agents Reconstruct Live Applications from Scratch via Black-Box Interaction?](../sources/arxiv-2612.44359.md) · `catalog_import_only`
- [Ruler-SI: Noise-Calibrated Adaptive Validation for Agent Self-Improvement](../sources/arxiv-2612.43788.md) · `catalog_import_only`
- [Team Agents for Multi-User Collaboration: Coordination Mechanisms and Governance](../sources/arxiv-2612.42483.md) · `catalog_import_only`
- [Teaching Coding Agents Engineering Judgment](../sources/arxiv-2612.42393.md) · `catalog_import_only`
- [State Independence in Web API Testing: Patterns and Implications for LLM-Based Test Generation](../sources/arxiv-2612.42172.md) · `catalog_import_only`
- [Hy3DUniverse: Benchmarking Coding Agents for 3D Creation](../sources/arxiv-2612.42043.md) · `catalog_import_only`
- [AutoSE: A Local-First Software Engineering Agent for Small Open-Weight Models](../sources/arxiv-2612.41927.md) · `catalog_import_only`
- [Solo or Spawn: Do Coding Agents Delegate When It Pays Off?](../sources/arxiv-2612.41716.md) · `catalog_import_only`
- [AfterSWE: What Coding Agents Leave Behind](../sources/arxiv-2612.41689.md) · `catalog_import_only`
- [RSIBench: Can AI Agents Improve Their Own Harnesses?](../sources/arxiv-2612.41450.md) · `catalog_import_only`
- [Patch-Conditioned Regression Recovery from Partial Success in Coding Agents](../sources/arxiv-2612.41320.md) · `catalog_import_only`
- [3DGameAgentBench: Evaluating Coding Agents under Changing Game Requirements](../sources/arxiv-2612.41291.md) · `catalog_import_only`
- [CPE: Certified Partial Execution for Consensus-Based Program Selection](../sources/arxiv-2612.40978.md) · `catalog_import_only`
- [The Ontology Bound: Measuring What Evaluations of Enterprise LLM Agents Can Detect](../sources/arxiv-2612.40776.md) · `catalog_import_only`
- [All Gates Green: What Automated Checks Catch and Miss in an LLM Engine for Early-Stage Product Innovation](../sources/arxiv-2612.40769.md) · `catalog_import_only`
- [BenchSage: Building Executable Agent Benchmarks from Plain-Language Requests](../sources/arxiv-2612.40707.md) · `catalog_import_only`
- [Scout: Knowledge-Grounded, Telemetry-Gated Multi-Agent Bug Finding for a Production DBMS](../sources/arxiv-2612.40654.md) · `catalog_import_only`
- [Expecto: Extracting Formal Specifications from Natural Language Description for Trustworthy Oracles](../sources/arxiv-2612.40337.md) · `catalog_import_only`
- [MEM-GEPA: Experience-Driven Evolution of LLM-Based Agents through Mutation Memory](../sources/arxiv-2612.40020.md) · `catalog_import_only`
- [DiffScope: Differential Testing of Overeager Behavior in Coding-Agent Harnesses](../sources/arxiv-2612.39844.md) · `catalog_import_only`
- [WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?](../sources/arxiv-2612.39766.md) · `catalog_import_only`
- [The Harness: One Agent Harness for Anything that Acts](../sources/arxiv-2612.39739.md) · `catalog_import_only`
- [EditRL: Adapting Coding Agents to Proprietary Code with Static Analysis and Execution Feedback](../sources/arxiv-2612.39703.md) · `catalog_import_only`
- [Coding Agents Can Write Code. Can They Delete It?](../sources/arxiv-2612.39207.md) · `catalog_import_only`
- [Beyond the Protocol: Understanding and Addressing Issues in Model Context Protocol Application Development](../sources/arxiv-2612.38522.md) · `catalog_import_only`
- [Trace Bilevel Skills: Learning Reusable Agent Skills from Execution Traces](../sources/arxiv-2612.38377.md) · `catalog_import_only`
- [AgentBridged Sandbox: Multi-Agent Isolation for Secure AI Workflows](../sources/arxiv-2612.38059.md) · `catalog_import_only`
- [Adaptive Test Selection and Refinement for Reinforcement Learning in Program Repair and Unit Test Generation](../sources/arxiv-2612.37932.md) · `catalog_import_only`
- [Efficient Assertion Judgment Needs More than a Good Detector: A Measurement Audit of Budget-Constrained Agentic Verification](../sources/arxiv-2612.37895.md) · `catalog_import_only`
- [Production Engineering Benchmark (PEB): Grading AI Agents on Live Production Systems](../sources/arxiv-2612.37838.md) · `catalog_import_only`
- [When Code Models Inherit Mistakes: A Counterfactual Study of Error Transfer in LLM-Based Program Repair](../sources/arxiv-2612.37761.md) · `catalog_import_only`
- [DeepSWE-Pro: Can Coding Agents Complete Long-Horizon Tasks with Interdependent Requirements?](../sources/arxiv-2612.37611.md) · `catalog_import_only`
- [Self-Improving Skills from Failure: Learning to Recover, Remember, and Evolve](../sources/arxiv-2612.37318.md) · `catalog_import_only`
- [SREORG: Refinement-Aware Program Specification Reorganization](../sources/arxiv-2612.36505.md) · `catalog_import_only`
- [When Does the Harness Matter for LLM-Driven Discovery?](../sources/arxiv-2612.36303.md) · `catalog_import_only`
- [When the Story Changes the Review: Measuring Framing Robustness in AI Code Reviewers](../sources/arxiv-2612.36207.md) · `catalog_import_only`
- [CFR-bench: A benchmark for evaluating large language models on complex code reasoning](../sources/arxiv-2612.36165.md) · `catalog_import_only`
- [VE-Coder: Harnessing Coding Agents for Video Editing](../sources/arxiv-2612.36125.md) · `catalog_import_only`
- [Anchor: Automated Generation of Specification and Proof for System Verification](../sources/arxiv-2612.35716.md) · `catalog_import_only`
- [ETHOGRAM: Clustering Tool-Use Traces by Executable Behavior](../sources/arxiv-2612.35583.md) · `catalog_import_only`
- [Prometheon: LLM-Driven Application Generation under Logic-Based Methodological Governance with Verifiable Artifact Chains](../sources/arxiv-2612.35537.md) · `catalog_import_only`
- [Verification Loops in Agentic Workflows: When They Help, When They Hurt, and Where to Place Them](../sources/arxiv-2612.35337.md) · `catalog_import_only`
- [What Passing Tests Fail to Reveal About Automated C-to-Rust Translation](../sources/arxiv-2612.35176.md) · `catalog_import_only`
- [Senior SWE-bench: Evaluating Coding Agents as Senior Software Engineers](../sources/arxiv-2612.35119.md) · `catalog_import_only`
- [ARBB: A Tool for Agentic Black-Box Testing of REST APIs with Metamorphic Oracles](../sources/arxiv-2612.35107.md) · `catalog_import_only`
- [Toward Reproducible Prompt Transfer in Collaborative LLM-Assisted Software Engineering](../sources/arxiv-2612.34681.md) · `catalog_import_only`
- [Beyond Code Generation: Evaluating LLM Agents' Software Engineering Capabilities via Board Game Digitization](../sources/arxiv-2612.34655.md) · `catalog_import_only`
- [GRACE-Bench: Can Coding Agents Make Game Systems Work Together?](../sources/arxiv-2612.34164.md) · `catalog_import_only`
- [ProgramBench Pro: Can Coding Agents Rebuild Real-World GUI Applications?](../sources/arxiv-2612.33947.md) · `catalog_import_only`
- [KiroLean: Lean-Checked Contracts for Context, Memory, and Tool Use in Agent Harnesses](../sources/arxiv-2612.33911.md) · `catalog_import_only`
- [SubmodTSO: Effective Blackbox Test Suite Optimization using Submodular Objectives](../sources/arxiv-2612.33797.md) · `catalog_import_only`
- [Beyond Verified Code: Residual Proof Admission for Agentic Engineering](../sources/arxiv-2612.33645.md) · `catalog_import_only`
- [The Reliability of Test-Execution Feedback from LLM-Generated Tests in Code Refinement](../sources/arxiv-2612.33596.md) · `catalog_import_only`
- [FrontierAnimation: Benchmarking the Limits of Coding Agents on Complex 2D and 3D Animation Tasks](../sources/arxiv-2612.33372.md) · `catalog_import_only`
- [Same Code, Different Behavior: A Controlled Mutation Study of Code--Documentation Inconsistency in Coding Agents](../sources/arxiv-2612.33345.md) · `catalog_import_only`
- [VeriBRT: Plan-Guided, Evidence-Based Automated Bug Reproduction](../sources/arxiv-2612.33162.md) · `catalog_import_only`
- [Choose Your Moment: Selective Evolution of LLM Agents via Latent Reasoning Dynamics](../sources/arxiv-2612.33056.md) · `catalog_import_only`
- [Generalization Beyond Coding: An Empirical Comparison of Coding Agents and Purpose-Built Agents](../sources/arxiv-2612.33016.md) · `catalog_import_only`
- [Traceback to the Future: What Logs Add to LLM-Based Root-Cause Localization](../sources/arxiv-2612.32895.md) · `catalog_import_only`
- [When AI Writes the Code: Rethinking the Software Engineering Curriculum](../sources/arxiv-2612.32431.md) · `catalog_import_only`
- [MiaodaBench: Benchmarking End-to-End Application Construction](../sources/arxiv-2612.32326.md) · `catalog_import_only`
- [Runtime Intervention for Reliable Coding Agents](../sources/arxiv-2612.32257.md) · `catalog_import_only`
- [Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents](../sources/arxiv-2612.32088.md) · `catalog_import_only`
- [Learning to Evolve: Skill-Policy Co-Evolution for Self-Evolving Agents](../sources/arxiv-2612.32082.md) · `catalog_import_only`
- [The Verification-Stopping Asymmetry in Long-Horizon Coding Agents: A Longitudinal Single-Practitioner Multi-Agent Field Study and Controlled Multi-Repository Agent Ablation](../sources/arxiv-2612.31933.md) · `catalog_import_only`
- [Do Learned Correctness Evaluators Improve Cross-Generator Code Selection?](../sources/arxiv-2612.31789.md) · `catalog_import_only`
- [Browser-Based Evaluation Can Overstate Gains in Web App Generation](../sources/arxiv-2612.31761.md) · `catalog_import_only`
- [DeeperSWE: Same Repository, Deeper Tasks for Coding Agents](../sources/arxiv-2612.30583.md) · `catalog_import_only`
- [Patch-Bench: Evaluating Data and Privilege Minimization in Skill-Using Agents](../sources/arxiv-2612.30302.md) · `catalog_import_only`
- [Small Coding Agents Fail at the Edit, Not the Search: An Error Budget for Gemma 4 on Grader-Faithful Software Tasks](../sources/arxiv-2612.30224.md) · `catalog_import_only`
- [Should the Gate Read the Agent's Explanation? A Pre-Registered Test of Correlated Failure in LLM Action Gates](../sources/arxiv-2612.29776.md) · `catalog_import_only`
- [Newer Models, Same Mistakes: Measuring Package Hallucination Across Successive Language Model Releases](../sources/arxiv-2612.29676.md) · `catalog_import_only`
- [CVDP-Verified: Auditing Verifier Soundness, Automated Harness Repair, and Cross-Family Equivalence Gaps in Hardware LLM Benchmarks](../sources/arxiv-2612.29579.md) · `catalog_import_only`
- [Recurva: Explicit Recursive Self-Improvement via Nested Loops](../sources/arxiv-2612.29132.md) · `catalog_import_only`
- [SWELSP: Symbol-Indexed Navigation for Efficient Coding Agents](../sources/arxiv-2612.29124.md) · `catalog_import_only`
- [TwinEnv-Bench: Beyond Greenhouse Sandboxes via Counterfactual Evaluation of Reactive and Proactive Environment Adaptation in Software Agents](../sources/arxiv-2612.28863.md) · `catalog_import_only`
- [Assayer: A Self-Applicable Graph Format for Evolving Multi-Agent Systems](../sources/arxiv-2612.28472.md) · `catalog_import_only`
- [GameEvoBench: Evaluating Multimodal Coding Agents under Evolving Game Requirements](../sources/arxiv-2612.28293.md) · `catalog_import_only`
- [ODFuse: Observation-Dependency-Guided Step Fusion for Efficient Tool-Use Agents](../sources/arxiv-2612.28010.md) · `catalog_import_only`
- [Loghub-3.0: A Large-Scale SWE-Aligned Observability Benchmark for Agentic Cloud Systems](../sources/arxiv-2612.27806.md) · `catalog_import_only`
- [Governing an AI-Built Evaluation: A Controlled Study of the audit-xls Agent Skill](../sources/arxiv-2612.27668.md) · `catalog_import_only`
- [When Skill Libraries Help Coding Agents: Lessons for Practice](../sources/arxiv-2612.26833.md) · `catalog_import_only`
- [Ask2Solve: Teaching Coding Agents to Ask in Multi-Turn Conversations](../sources/arxiv-2612.26814.md) · `catalog_import_only`
- [Remask to Repair: Efficient Test-Gated Edit-First Code Repair for Diffusion and Autoregressive Models](../sources/arxiv-2612.26721.md) · `catalog_import_only`
- [SciProgramBench: Can Coding Agents Rebuild Scientific Software from Scratch?](../sources/arxiv-2612.26678.md) · `catalog_import_only`
- [Why LLM Routing Is Hard](../sources/arxiv-2612.26120.md) · `catalog_import_only`
- [Rechecking Root-Cause Analysis Benchmark Comparisons Without Reruns](../sources/arxiv-2612.26092.md) · `catalog_import_only`
- [Software Engineering 3.0: A Specification-Driven Agentic Engineering Paradigm](../sources/arxiv-2612.25996.md) · `catalog_import_only`
- [3DSceneBench: Can Coding Agents Build Functional and Versatile 3D Worlds?](../sources/arxiv-2612.25847.md) · `catalog_import_only`
- [What does it cost an AI reviewer to find a bug?](../sources/arxiv-2612.25690.md) · `catalog_import_only`
- [NavRSI: Navigating Multi-Objective Recursive Self-Improvement of Agent Harnesses](../sources/arxiv-2612.25663.md) · `catalog_import_only`
- [Solving Tasks or Building Spaghetti Repositories? SpaghettiCodeBench: Benchmarking Repository Maintainability Beyond Task Completion](../sources/arxiv-2612.25624.md) · `catalog_import_only`
- [Red-Teaming the Grader: Mutation-Validated Constraint Checking for Tool-Agent Benchmarks](../sources/arxiv-2612.25276.md) · `catalog_import_only`
- [Legate: Trust-Boundary Conformance Testing for AI-Integrated Software](../sources/arxiv-2612.25269.md) · `catalog_import_only`
- [Think harder, not hotter? Temperature and reasoning effort in LLM unit test generation](../sources/arxiv-2612.25263.md) · `catalog_import_only`
- [BoRSI: Brain-Oriented Recursive Self-Improvement for Agents](../sources/arxiv-2612.24958.md) · `catalog_import_only`
- [Harness Matters: Code Execution versus Analytical Tools for Agentic Root Cause Analysis](../sources/arxiv-2612.24182.md) · `catalog_import_only`
- [Hinge: Learning Efficient Long-Horizon Software Agents from Compaction Boundaries](../sources/arxiv-2612.23859.md) · `catalog_import_only`
- [SWE-sweep-GUI: Long-Horizon GUI Software Testing for Coding Agents](../sources/arxiv-2612.23840.md) · `catalog_import_only`
- [Not Done Yet: Preserving Resource Obligations for Opaque Agent Tools](../sources/arxiv-2612.23645.md) · `catalog_import_only`
- [SkillSkepticBench: Auditing Skill Applicability and Precondition Gating via Counterfactual Pairs](../sources/arxiv-2612.23635.md) · `catalog_import_only`
- [RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement](../sources/arxiv-2612.23623.md) · `catalog_import_only`
- [LLM Tool Use over MCP: Tool-Level Experience and Cross-Server Interoperability in Engineering Design](../sources/arxiv-2612.23474.md) · `catalog_import_only`
- [FalseLead: Auditing Research Records for Reliable AI Self-Improvement](../sources/arxiv-2612.23467.md) · `catalog_import_only`
- [Same Issues, Different Fixes: Code Quality in LLM-Generated and Human-Written Patches](../sources/arxiv-2612.23351.md) · `catalog_import_only`
- [Auditing the Winner: An Upper Bound on What Critic Disagreement Adds Beyond the Selector on SWE-Agent Trajectories](../sources/arxiv-2612.22849.md) · `catalog_import_only`
- [Evaluating Recursive Self-Improvement for Agent Token Efficiency](../sources/arxiv-2612.22689.md) · `catalog_import_only`
- [RSI-Audit: Measuring Frontier Agents on Auditing RL Environments for Recursive Self-Improvement](../sources/arxiv-2612.22670.md) · `catalog_import_only`
- [Do We Need Specialized Prompt Optimizers Anymore? A Prompt Harness for Turning Coding Agents into Prompt Scientists](../sources/arxiv-2612.22663.md) · `catalog_import_only`
- [4DCodeArena: Benchmarking Coding Agents for Executable 4D World Modeling](../sources/arxiv-2612.22564.md) · `catalog_import_only`
- [Testing Context Compression for Long AI Agent Runs: An Evidence-Retention Benchmark](../sources/arxiv-2612.22551.md) · `catalog_import_only`
- [The Hidden Domain Model: A Generative Benchmark for Domain Model Reconstruction from Incomplete Requirements](../sources/arxiv-2612.22397.md) · `catalog_import_only`
- [Do AI-Generated Tests Verify Anything?](../sources/arxiv-2612.22284.md) · `catalog_import_only`
- [Endless-Harness: Parallel Context Management and On-Demand Skill Routing for Long-Horizon Agents](../sources/arxiv-2612.22220.md) · `catalog_import_only`
- [A Specification-Driven Framework for AI-Assisted Legacy Software Modernization: Understand, Modernize, Validate](../sources/arxiv-2612.22166.md) · `catalog_import_only`
- [Requirements as Oracle: Agentic Exploration over Simulated Software for Acceptance Test Generation](../sources/arxiv-2612.22161.md) · `catalog_import_only`
- [AgentMerge: Topology-Agnostic Role Merging for Token-Efficient LLM-based Multi-Agent Systems](../sources/arxiv-2612.22073.md) · `catalog_import_only`
- [Structure-Aware Uncertainty in LLM Code Generation: From Error Prediction to Agentic Routing](../sources/arxiv-2612.22031.md) · `catalog_import_only`
- [SWE-Quant: Benchmarking Coding Agents on Real-World Quantitative Finance Tasks](../sources/arxiv-2612.21946.md) · `catalog_import_only`
- [From Retrieval to Prompt Construction: Diagnosing Information Loss in Single-Pass Bug Fixing](../sources/arxiv-2612.21797.md) · `catalog_import_only`
- [RSI-Drift: Do Recursively Self-Improving Agents Evolve in the Right Direction When the World Changes?](../sources/arxiv-2612.21771.md) · `catalog_import_only`
- [SWE-KERNEL-BENCH: A Live Benchmark for GPU Kernel Generation](../sources/arxiv-2612.21630.md) · `catalog_import_only`
- [AIRun: A Production Framework for Failure-Driven MCP Tool Evolution](../sources/arxiv-2612.21382.md) · `catalog_import_only`
- [Dragstrip: Measuring GPU Optimization by Coding Agents as Pass Rates Approach Saturation](../sources/arxiv-2612.21036.md) · `catalog_import_only`
- [WorkMem: Evolving Workspace Memory for Long-Horizon Agents](../sources/arxiv-2612.20547.md) · `catalog_import_only`
- [Structured Comp-UT: Regression-Aware Compositional Unit Tests and Execution-Gated Verification for Repository-Level Software Engineering](../sources/arxiv-2612.20535.md) · `catalog_import_only`
- [SWE-OpenHarmony: Benchmarking AI Coding Agents for Implementing OpenHarmony Apps](../sources/arxiv-2612.20489.md) · `catalog_import_only`
- [InfraMaint: Can Coding Agents Maintain Low-Resource AI Infrastructure?](../sources/arxiv-2612.20437.md) · `catalog_import_only`
- [SWE-SessionSift: Sifting Real Developer Session into Software Agent Tasks](../sources/arxiv-2612.20146.md) · `catalog_import_only`
- [AI Agent Governance with Formal Verification](../sources/arxiv-2612.19882.md) · `catalog_import_only`
- [Are We Testing the Target or the Stub? A Study of LLM-Generated Fuzz Harnesses for Autonomous Driving Software Stack](../sources/arxiv-2612.19864.md) · `catalog_import_only`
- [Beyond Correctness: Benchmarking and Improving API-Level Efficiency in LLM-Generated Code](../sources/arxiv-2612.19722.md) · `catalog_import_only`
- [MCP-Web: Effortlessly Exposing Frontend State, Actions, and UIs as Tools to AI Agents at Scale](../sources/arxiv-2612.19621.md) · `catalog_import_only`
- [Validate the Evaluator Before You Optimize: Scenario-Aware Diagnosis and Intervention for RAG-Based Software Systems](../sources/arxiv-2612.19492.md) · `catalog_import_only`
- [Where Does Multi-Agent Help? Ceiling Effects, Verified Repair, and a Safety-Refusal Confound](../sources/arxiv-2612.19414.md) · `catalog_import_only`
- [HarnessKG: Evolving Hypergraph Memory for LLM Context Engineering](../sources/arxiv-2612.19018.md) · `catalog_import_only`
- [ReachabilityBench: Diagnosing LLMs on Controlled Method-Reachability Tasks](../sources/arxiv-2612.18450.md) · `catalog_import_only`
- [GenByCode: Can Coding Agents Do the Job of Image Generation Models?](../sources/arxiv-2612.18142.md) · `catalog_import_only`
- [Decide Whether to Scan, Not Which Rules: A Cost Study of Selective Static Security Analysis and LLM Selectors in CI](../sources/arxiv-2612.17523.md) · `catalog_import_only`
- [AgentOpt v0.2 Technical Report: Cost-Efficient Multi-Objective Client-Side Optimization for LLM Agent Systems](../sources/arxiv-2612.17228.md) · `catalog_import_only`
- [Can Coding Agents Build Search Engines?](../sources/arxiv-2612.16984.md) · `catalog_import_only`
- [What Makes a Good Rubric Reward? Reinforcement Learning for Coding Agents Beyond Correctness](../sources/arxiv-2612.16829.md) · `catalog_import_only`
- [UNAGI: An Operational Framework for Measuring Developer Performance in Agentic Coding](../sources/arxiv-2612.16094.md) · `catalog_import_only`
- [Rethinking Mutation Testing When the Natural Language Specification Is the Program](../sources/arxiv-2612.16085.md) · `catalog_import_only`
- [Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode](../sources/arxiv-2612.15434.md) · `catalog_import_only`
- [CATCH: Counterfactual Assessment of Trajectory Context Handling for Long-Horizon Agents](../sources/arxiv-2612.15367.md) · `catalog_import_only`
- [EvoHint: Evolving Agent Harnesses through a Learnable Hint Generator](../sources/arxiv-2612.15347.md) · `catalog_import_only`
- [HarnessWorld: Learning to Look Ahead for Efficient Recursive Self-Improvement of Agent Harnesses](../sources/arxiv-2612.15249.md) · `catalog_import_only`
- [Which Rules Govern Which Actions: Specification Modeling of Agent Skills](../sources/arxiv-2612.14628.md) · `catalog_import_only`
- [Mutation Testing and Fuzzing at Scale: Growing the WebGPU Conformance Test Suite](../sources/arxiv-2612.14035.md) · `catalog_import_only`
- [MiniMax Code: Harness Engineering for Agent Efficiency](../sources/arxiv-2612.13801.md) · `catalog_import_only`
- [Spec2Repo: Benchmarking Coding Agents on Software Generation from Behavioral Specifications](../sources/arxiv-2612.13254.md) · `catalog_import_only`
- [When Solver Progress Outruns Selection in Self-Evolving Agents](../sources/arxiv-2612.12902.md) · `catalog_import_only`
- [Measuring the Mistakes: Evaluating Code Hallucinations in LLMs](../sources/arxiv-2612.12651.md) · `catalog_import_only`
- [Guarding Memory Validity: Learning Joint Schema and Content Maintenance for Trustworthy Self-Evolving Agents](../sources/arxiv-2612.12580.md) · `catalog_import_only`
- [Trustworthiness of Coding Agents: A Software Development Lifecycle-Oriented Survey](../sources/arxiv-2612.11858.md) · `catalog_import_only`
- [Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent](../sources/arxiv-2612.11850.md) · `catalog_import_only`
- [Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents](../sources/arxiv-2612.07455.md) · `catalog_import_only`
- [GoodCodeBench: Evaluating Repository-Level Maintainability Agents from Real Code Reviews](../sources/arxiv-2612.07307.md) · `catalog_import_only`
- [HarnessTax: How Much Does the Harness Matter for Coding Agents?](../sources/arxiv-2612.05657.md) · `catalog_import_only`
- [Are They Really Multi-Agent? Architectures, Claims, and Containers in LangGraph Systems](../sources/arxiv-2612.05071.md) · `catalog_import_only`
- [Don't Over-Engineer It: AI Coding Agents Write Too Much Code, and a Short Prompt Reduces It](../sources/arxiv-2612.04613.md) · `catalog_import_only`
- [Locally Correct, Globally Wrong: The Defects Humans Had to Catch in an Agent-Built System](../sources/arxiv-2612.04234.md) · `catalog_import_only`
- [Trace Comparison for Actionable Diagnostics and Improvement of Agentic Systems](../sources/arxiv-2612.04118.md) · `catalog_import_only`
- [Agent Control as Code: A Declarative Specification for Cross-Plane Agent Governance](../sources/arxiv-2612.03493.md) · `catalog_import_only`
- [ProgramGen: Scalable Environment Construction for Long-Horizon Coding Agents](../sources/arxiv-2612.03336.md) · `catalog_import_only`
- [MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing](../sources/arxiv-2612.02506.md) · `catalog_import_only`
- [Green CI, Swallowed Errors: LLM Agents Clear Warnings but Keep the Bug](../sources/arxiv-2612.02421.md) · `catalog_import_only`
- [When Does Feedback Help? Evaluating Feedback for Iterative Refinement in Coding Agents](../sources/arxiv-2612.02313.md) · `catalog_import_only`
- [Evaluating Code Slop in Long-Horizon Coding Agents](../sources/arxiv-2612.01914.md) · `catalog_import_only`
- [Proceeding After Seeing: When Coding Agents Act on Users' False Claims About the Code](../sources/arxiv-2612.01056.md) · `catalog_import_only`
- [FineCR: A Fine-Grained Benchmark for Evaluating LLMs on Raising Code Review and its Resolution](../sources/arxiv-2612.01019.md) · `catalog_import_only`
- [J2KMigBench: Evaluating LLMs on Java-to-Kotlin Migration in Real-World Repositories](../sources/arxiv-2612.00798.md) · `catalog_import_only`
- [Context Clash: Prevalence and Limits of Lightweight Detectors for Cross-Tool Coding-Agent Instruction Conflicts](../sources/arxiv-2612.00485.md) · `catalog_import_only`
- [Model or Scaffold? Decomposing the Ability of AI Coding Agents with Explanatory Item Response Theory](../sources/arxiv-2611.41619.md) · `catalog_import_only`
- [SWE-GPU-Bench: Can Language Models Solve Real-World GPU Software Engineering Tasks?](../sources/arxiv-2611.41278.md) · `catalog_import_only`
- [BECOS: Consolidating Session Evidence for Coding Teams](../sources/arxiv-2611.40983.md) · `catalog_import_only`
- [BTAE: Bottom-Up Traceable Agentic Engineering via Deterministic Knowledge Graphs and Four-Dimensional Epistemic Governance](../sources/arxiv-2611.40640.md) · `catalog_import_only`
- [Everything Is a Commit: git-harness, a Git-Native Coding Agent Harness](../sources/arxiv-2611.40368.md) · `catalog_import_only`
- [Scaffold, Fill, Verify: An Industrial Experience Report on Agentic Generation of Integration Pipelines](../sources/arxiv-2611.40322.md) · `catalog_import_only`
- [Certifying That an Agent Skill Helps: Anytime-Valid, Resubmission-Proof and Verifiable Admission for Skill Registries](../sources/arxiv-2611.40028.md) · `catalog_import_only`
- [Agent Skills Under Change: A Lifecycle Benchmark and Coordinate-Guided Updates](../sources/arxiv-2611.39662.md) · `catalog_import_only`
- [Explicit authorization scope improves LLM-based permission checking in coding agents](../sources/arxiv-2611.39420.md) · `catalog_import_only`
- [What Do Explanations and Fixes Add to LLM Code Review? A Replication on Audited Benchmarks](../sources/arxiv-2611.39209.md) · `catalog_import_only`
- [SWE-Team-Bench: Benchmarking Coding-Agent Teams over Personal Workspaces](../sources/arxiv-2611.38759.md) · `catalog_import_only`
- [From Software Factory to Solution Factory: Bounded, Human-Gated Recursive Self-Improvement of an LLM Agent Pipeline Across Projects](../sources/arxiv-2611.38501.md) · `catalog_import_only`
- [Wait... what was I doing? How Context Compaction Methods Shape a Coding Agent's Task Continuity](../sources/arxiv-2611.38421.md) · `catalog_import_only`
- [An Agent-Based Approach for Automating Behavior-Driven Development](../sources/arxiv-2611.38338.md) · `catalog_import_only`
- [SkillACE: Fine-Grained Agent Skill Evolution via an Adaptive Error Taxonomy](../sources/arxiv-2611.37670.md) · `catalog_import_only`
- [SWE-sweep: Can Agents Autonomously Find and Fix Bugs?](../sources/arxiv-2611.35250.md) · `catalog_import_only`
- [How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches](../sources/arxiv-2611.34875.md) · `catalog_import_only`
- [SpecEngineeringBench: Evaluating Coding Agents as Autonomous Specification Engineers](../sources/arxiv-2611.32973.md) · `catalog_import_only`
- [Spec-Test Coverage Gap: Detecting Overspecified Tests in SWE-Bench-Style Benchmarks](../sources/arxiv-2611.31839.md) · `catalog_import_only`
- [RepoLaunch: Automating Build and Management of Code Repositories across Languages and Platforms](../sources/arxiv-2603.05026.md) · `catalog_import_only`
- [Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions](../sources/arxiv-2507.05257.md) · `catalog_import_only`
- [SWE-smith: Scaling Data for Software Engineering Agents](../sources/arxiv-2504.21798.md) · `catalog_import_only`
- [Why Do Multi-Agent LLM Systems Fail?](../sources/arxiv-2503.13657.md) · `catalog_import_only`
- [SWE-bench Multimodal: Do AI Systems Generalize to Visual Software Domains?](../sources/arxiv-2410.03859.md) · `catalog_import_only`
- [AI Agents That Matter](../sources/arxiv-2407.01502.md) · `catalog_import_only`
- [Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation](../sources/arxiv-2305.01210.md) · `catalog_import_only`
<!-- catalog-discovery:end -->
