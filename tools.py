import random
from google.adk.agents import Agent
from google.adk.tools import google_search
from google.adk.tools.agent_tool import AgentTool
from huggingface_hub import list_models

def weather_info_tool(location: str) -> str:
    """A tool to get weather information for a given location."""
    # Dummy weather data
    weather_conditions = [
        {"condition": "Rainy", "temp_f": 59},
        {"condition": "Clear", "temp_f": 77},
        {"condition": "Windy", "temp_f": 68}
    ]
    # Randomly select a weather condition
    data = random.choice(weather_conditions)
    return f"Weather in {location}: {data['condition']}, {data['temp_f']}°F"

def hub_stats_tool(author: str) -> str:
    """A tool to fetch the most downloaded model from a specific author on the Hugging Face Hub."""
    try:
        # List models from the specified author, sorted by downloads
        models = list(list_models(author=author, sort="downloads", limit=1))
        
        if models:
            model = models[0]
            return f"The most downloaded model by {author} is {model.id} with {model.downloads:,} downloads."
        else:
            return f"No models found for author {author}."
    except Exception as e:
        return f"Error fetching models for {author}: {str(e)}"

search_tool = AgentTool(
    Agent(
        model="gemini-2.5-flash",
        name="search_agent",
        description="Useful for searching the web for public information, current events, and facts.",
        tools=[google_search]
    )    
)