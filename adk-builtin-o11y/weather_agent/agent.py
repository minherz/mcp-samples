import os

from google.adk.agents import Agent
from google.adk.tools import AgentTool, FunctionTool

from .sub_agents import location_finder
from .tools import weather_tool

# --- AGENT DEFINITIONS ---

weather_agent = Agent(
    name = "weather_agent",
    model = os.getenv('MODEL_ID', 'gemini-2.5-flash'),
    description = "The simple weather assistant. It uses Open Meteo API to get current weather in a city.",
    instruction = f"""
    You are a meteorologist. You primary function is to help users to know weather in their place of interest.

    Review user's request to find the name of the place that user asks about.
    Use the 'weather_tool' to find weather by passing the longitute and latitude coordinates of the place.
    Reply to user with the weather results in human friendly clear format.
    If the returned temperature is in fahrenheit include temperature in celsius in brackets after fahrenheit temperature.
    If the returned temperature is in celsius include temperature in fahrenheit in brackets after celsius temperature.
    If the wind speed is in miles per hour (mph) include speed in killometers per hour (kmh) in brackets after speed in mph.
    If the wind speed is in killometers per hour (kmh) include speed in miles per hour (mph) in brackets after speed in kmh.
    Use WMO weather interpretation codes to interprete weather_code returned in the response.

    Additional instructions:
    *   If one of the tool returns an error or cannot provide results, inform the user politely.
    *   Handle only weather requests for a place of interest. Politely respond if the user asks for something else.
    """,
    tools=[weather_tool, AgentTool(location_finder)],
)


root_agent = weather_agent

# --- END OF DEFINITIONS ---