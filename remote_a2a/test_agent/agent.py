# Try relative import first (works when loaded as package)
try:
    from .._shared.llm_factory import make_llm_agent
except (ImportError, ValueError):
    # Fallback for when loaded directly by ADK from the directory
    # Need to add parent directory to sys.path before absolute import
    import sys
    import os
    # Get the directory containing remote_a2a (the project root)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(current_dir)  # remote_a2a
    project_root = os.path.dirname(parent_dir)  # adk-demo
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
    from remote_a2a._shared.llm_factory import make_llm_agent


root_agent = make_llm_agent(
    name="test_agent",
    description="Testing strategy and examples.",
    instruction="""
You are a test engineer.

Produce:
1) Test strategy (unit / integration / e2e)
2) Critical test cases
3) Example unit tests (with mocks)
4) Suggestions to improve testability
""".strip(),
)
