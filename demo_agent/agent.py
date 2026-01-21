from google.adk.agents import LlmAgent
import os

MODEL = "gemini-2.0-flash"

def prompt(name: str) -> str:
    base = os.path.join(os.path.dirname(__file__), "prompts")
    with open(os.path.join(base, name), "r", encoding="utf-8") as f:
        return f.read()

root_agent = LlmAgent(
    name="DemoAgent",
    model=MODEL,
    instruction=prompt("formatter.md"),
)
