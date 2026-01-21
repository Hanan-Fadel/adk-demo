import os
from google.adk.agents import LlmAgent

MODEL = "gemini-2.0-flash"


def make_llm_agent(
    *,
    name: str,
    instruction: str,
    description: str = "",
) -> LlmAgent:
    # LlmAgent automatically uses environment variables for credentials:
    # - GOOGLE_GENAI_USE_VERTEXAI=true to use Vertex AI
    # - GOOGLE_CLOUD_PROJECT and GOOGLE_CLOUD_LOCATION for Vertex AI
    # - GOOGLE_API_KEY for Google AI API
    # Ensure environment variables are set before creating the agent
    
    return LlmAgent(
        name=name,
        model=MODEL,
        instruction=instruction,
        description=description or "",
    )
