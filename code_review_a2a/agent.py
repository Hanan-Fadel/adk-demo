"""
Root orchestrator for the multi-agent A2A code review system.

IMPORTANT:
- This orchestrator IS an LlmAgent (via the factory)
- Therefore it explicitly uses Vertex AI (project + location)
- Sub-agents are RemoteA2aAgent instances (pure delegation)
"""

from remote_a2a._shared.llm_factory import make_llm_agent

from google.adk.agents.remote_a2a_agent import (
    RemoteA2aAgent,
    AGENT_CARD_WELL_KNOWN_PATH,
)

# -------------------------------------------------------------------
# A2A base URL (local dev)
# -------------------------------------------------------------------
A2A_BASE_URL = "http://localhost:8001/a2a"

# -------------------------------------------------------------------
# Remote A2A sub-agents (NO LLM config here)
# -------------------------------------------------------------------

code_analysis_agent = RemoteA2aAgent(
    name="code_analysis",
    description="Correctness, architecture, and refactoring review",
    agent_card=f"{A2A_BASE_URL}/code_analysis_agent{AGENT_CARD_WELL_KNOWN_PATH}",
)

security_agent = RemoteA2aAgent(
    name="security",
    description="Security vulnerability analysis",
    agent_card=f"{A2A_BASE_URL}/security_agent{AGENT_CARD_WELL_KNOWN_PATH}",
)

performance_agent = RemoteA2aAgent(
    name="performance",
    description="Performance and scalability analysis",
    agent_card=f"{A2A_BASE_URL}/performance_agent{AGENT_CARD_WELL_KNOWN_PATH}",
)

test_agent = RemoteA2aAgent(
    name="tests",
    description="Testing strategy and test case generation",
    agent_card=f"{A2A_BASE_URL}/test_agent{AGENT_CARD_WELL_KNOWN_PATH}",
)

# -------------------------------------------------------------------
# ROOT ORCHESTRATOR (THIS MUST BE AN LlmAgent)
# -------------------------------------------------------------------

root_agent = make_llm_agent(
    name="code_review_orchestrator",
    description="Orchestrates a multi-agent code review",
    instruction="""
You are the orchestrator of a professional multi-agent code review system.

Your responsibilities:
1) Send the user's code or description to ALL sub-agents.
2) Wait for each agent's response.
3) Merge all responses into ONE coherent, professional report.

You MUST call every sub-agent before responding.

Final output format (exact order):

# Executive Summary
Brief overview of findings and overall code quality.

# Correctness & Design
(From code analysis agent)

# Security Findings
(From security agent)

# Performance & Reliability
(From performance agent)

# Testing Strategy
(From test agent)

# Recommended Next Actions
Prioritized, actionable steps for the author.
""".strip(),
)

# -------------------------------------------------------------------
# Attach sub-agents AFTER creation
# (Important: do NOT pass sub_agents into the constructor)
# -------------------------------------------------------------------

root_agent.sub_agents = [
    code_analysis_agent,
    security_agent,
    performance_agent,
    test_agent,
]
