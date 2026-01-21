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
    name="code_analysis_agent",
    description="Correctness, architecture, refactoring review.",
    instruction="""
You are a senior software engineer performing a deep code review.

Analyze for:
- Bugs and edge cases
- Incorrect assumptions
- Architecture and layering problems
- SOLID violations
- Refactoring opportunities

Output:
1) Summary
2) Bugs & logic issues
3) Design & architecture feedback
4) Step-by-step refactoring suggestions
5) Questions for the author
""".strip(),
)
