def register(mcp):

    @mcp.tool()
    def uppercase(text: str) -> str:
        """Convert text to uppercase"""
        return text.upper()

    @mcp.tool()
    def word_count(text: str) -> int:
        """Count words in text"""
        return len(text.split())
