from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.langchain_tool import LangchainTool
from langchain_tavily import TavilySearch


def get_current_time(timezone: str) -> dict:
    """Get the current date and time in a given time zone.

    Use this whenever the user asks what time or date it is somewhere.

    Args:
        timezone: An IANA time zone name, e.g. "Asia/Kolkata",
            "America/New_York" or "Europe/London".

    Returns:
        A dict with "status" ("success" or "error"). On success it also has
        "timezone", "date", "time" and "weekday". On error it has
        "error_message".
    """
    try:
        now = datetime.now(ZoneInfo(timezone))
    except ZoneInfoNotFoundError:
        return {
            "status": "error",
            "error_message": (
                f"Unknown time zone '{timezone}'. "
                "Use an IANA name like 'Asia/Kolkata'."
            ),
        }
    return {
        "status": "success",
        "timezone": timezone,
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M"),
        "weekday": now.strftime("%A"),
    }


tavily_tool = LangchainTool(
    tool=TavilySearch(max_results=5, topic="general")
)


root_agent = Agent(
    model=LiteLlm(model="groq/openai/gpt-oss-120b"),
    name="root_agent",
    description=(
        "A helpful assistant that can search the web and tell the time anywhere."
    ),
    instruction=(
        "Answer user questions accurately.\n"
        "- Use the Tavily search tool for current information and cite its sources.\n"
        "- For calculations, work through the steps and explain the result.\n"
        "- Use get_current_time whenever the user asks for the time or date "
        "somewhere. Never guess the current time.\n"
    ),
    tools=[tavily_tool, get_current_time],
    #  generate_content_config=types.GenerateContentConfig(
    #     tool_config=types.ToolConfig(include_server_side_tool_invocations=True),
    # )
)
