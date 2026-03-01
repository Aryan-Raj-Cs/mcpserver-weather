from mcp.server.fastmcp import FastMCP
import requests

# Create an MCP server
mcp = FastMCP("Weather")

# @mcp.tool()
# def get_static_weather(location: str) -> str:
#     """
#     Gets the weather given a location
#     Args:
#         location: location, can be city, country, state, etc.
#     """
#     return f"The weather in {location} is hot and dry"

@mcp.tool()
def get_live_weather(city: str) -> str:
    """
    Gets the weather given a city
    Args:
        city: city, can be city, country, state, etc.
    """
    url = f"http://wttr.in/{city}?format=%C+%t"
    response = requests.get(url)
    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"
    else:
        return print('Sorry, I could not get the weather for that city.')

if __name__ == "__main__":
    mcp.run()