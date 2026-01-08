def register(mcp):
    """Register weather-related tools with the MCP server."""
    
    @mcp.tool()
    def get_weather(city: str) -> str:
        """
        Get the current weather for a given city.
        
        Args:
            city: The name of the city to get weather for
            
        Returns:
            A string describing the current weather in the specified city
        """
        # In a real implementation, this would call a weather API
        # For now, we'll return a mock response
        return f"The weather in {city} is currently sunny with a temperature of 25°C."
    
    @mcp.tool()
    def get_forecast(city: str, days: int = 1) -> str:
        """
        Get the weather forecast for a city for the specified number of days.
        
        Args:
            city: The name of the city to get the forecast for
            days: Number of days to forecast (1-5)
            
        Returns:
            A string with the weather forecast
        """
        days = max(1, min(5, days))  # Ensure days is between 1 and 5
        return f"{days}-day forecast for {city}: Mostly sunny with temperatures around 25-30°C during the day and 15-20°C at night."