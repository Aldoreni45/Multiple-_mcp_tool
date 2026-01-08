import asyncio

from  dotenv import load_dotenv
import os

from langchain_groq import ChatGroq
from mcp_use import MCPClient,MCPAgent

async def run_memory_chat():
    # Connect to MCP server
    config_file = "server/model.json"

    load_dotenv()

    groq_api_key = os.getenv("GROQ_API_KEY")
    if not groq_api_key:
        raise ValueError("GROQ_API_KEY environment variable not set")
    
    client = MCPClient.from_config_file(config_file)
    groq_client = ChatGroq(api_key=groq_api_key, model="qwen/qwen3-32b")

    agent = MCPAgent(
        client=client,
        llm=groq_client,
        verbose=True,
        max_steps=5,
        memory_enabled=True,
    )

    print("\n===== Interactive MCP Chat =====")
    print("Type 'exit' or 'quit' to end the conversation")
    print("Type 'clear' to clear conversation history")
    print("==================================\n")

    try:
        # Main chat loop
        while True:
            # Get user input
            user_input = input("\nYou: ")

            # Check for exit command
            if user_input.lower() in ["exit", "quit"]:
                print("Ending conversation...")
                break

            # Check for clear history command
            if user_input.lower() == "clear":
                agent.clear_conversation_history()
                print("Conversation history cleared.")
                continue

            # Get response from agent
            print("\nAssistant: ", end="", flush=True)

            try:
                # Run the agent with the user input (memory handling is automatic)
                response = await agent.run(user_input)
                print(response)

            except Exception as e:
                print(f"\nError: {e}")

    finally:
        # Clean up
        if client and client.sessions:
            await client.close_all_sessions()



if __name__ == "__main__":

    asyncio.run(run_memory_chat())