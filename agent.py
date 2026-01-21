from google.adk.agents import Agent

from retriever import guest_info_tool
from tools import weather_info_tool, hub_stats_tool, search_tool

root_agent = Agent(
    name="alfred_agent",
    model="gemini-2.5-flash",
    description="Agent to answer questions about party guests.",
    instruction="You are a helpful agent who can answer user questions about guests at the party.",
    tools=[
        guest_info_tool,
        weather_info_tool,
        hub_stats_tool,
        search_tool,
    ],
)