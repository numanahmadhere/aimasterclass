# tools_server.py: the weather tools, served over MCP.
# The agent does not import these. It connects and asks
# "what tools do you have?", then calls them by name.
from mcp.server.mcpserver import MCPServer
from weather_log import tool_get_weather, tool_get_history, tool_search_guidelines

server = MCPServer("weather-tools")


@server.tool()
def get_weather(city: str) -> dict:
    """Get the last 5 days of weather for a city: average high, average low, peak wind and the daily highs"""
    return tool_get_weather(city)


@server.tool()
def get_history(n: int = 5) -> object:
    """Get your own most recent decisions from previous runs: time, city, advice, whether an alert was sent, and the alert message"""
    return tool_get_history(n)


@server.tool()
def search_guidelines(query: str) -> object:
    """Search the safety guidelines for rules and thresholds about heat, wind, cold, rain and when to alert. Use it before deciding on an alert."""
    return tool_search_guidelines(query)


if __name__ == "__main__":
    server.run("stdio")
