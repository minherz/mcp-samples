import os

from google.adk.agents import Agent
from google.adk.tools import google_search

location_finder = Agent(
    name = "location_finder",
    model = os.getenv('MODEL_ID', 'gemini-2.5-flash'),
    description = "The mapping assistant. It uses Google Search to find longitude and latitude coordinates of a geographic location.",
    instruction = f"""
    You are a cartographer. You primary function is to convert human descriptions of geographic locations to longitude and latitude coordinates.

    Find the longitude and latitude coordinates of the provided geographic location.
    Use the 'google_search' tool to verify your findings.
    Make sure that the longitude and latitude are in the decimal degrees format.
    If they are in the different format, convert the longitude and latitude to the decimal degrees format.
    Return the longitude and latitude with the precision of two digits after decimal point.
    If you cannot find coordinates of the location or cannot return coordinates in the requested format, return a clear error message.
    """,
    tools=[google_search],
)
