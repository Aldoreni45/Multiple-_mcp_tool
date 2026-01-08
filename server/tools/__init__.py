from .weather_tool import register as register_weather_tool
from .math_tool import register as register_math_tool
from .text_tool import register as register_text_tool

def register_all_tools(mcp):
    register_weather_tool(mcp)
    register_math_tool(mcp)
    register_text_tool(mcp)

