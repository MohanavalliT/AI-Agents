import os
from langchain.agents import initialize_agent, Tool
from langchain_community.chat_models import ChatOpenAI
from dotenv import load_dotenv
from agentic_system.tools import (
    open_app, write_file, move_copy_file, adjust_brightness, adjust_volume, set_reminder, list_files, search_file, delete_file, open_and_write_notepad
)

load_dotenv()

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.1,
    base_url="https://api.nexus.navigatelabsai.com",
    api_key=os.getenv("API_KEY")
)

tools = [
    Tool(
        name="Open Application",
        func=open_app.run,
        description="Opens an application by name."
    ),
    Tool(
        name="Write File",
        func=write_file.run,
        description="Writes text to a file."
    ),
    Tool(
        name="Open Notepad and Write",
        func=open_and_write_notepad.run,
        description="Opens Notepad and writes the given content to it. Use this for commands like 'open notepad and write ...' or 'write ... in notepad'."
    ),
    Tool(
        name="Move or Copy File",
        func=move_copy_file.run,
        description="Moves or copies a file."
    ),
    Tool(
        name="Adjust Brightness",
        func=adjust_brightness.run,
        description="Adjusts system brightness."
    ),
    Tool(
        name="Adjust Volume",
        func=adjust_volume.run,
        description="Adjusts system volume."
    ),
    Tool(
        name="Set Reminder",
        func=set_reminder.run,
        description="Sets a reminder."
    ),
    Tool(
        name="List Files",
        func=list_files.run,
        description="Lists files in a folder."
    ),
    Tool(
        name="Search File",
        func=search_file.run,
        description="Searches for a file."
    ),
    Tool(
        name="Delete File",
        func=delete_file.run,
        description="Deletes a file."
    ),
]

agent = initialize_agent(
    tools,
    llm,
    agent="chat-conversational-react-description",
    verbose=True,
    memory=None  # We'll manage chat history manually for now
)

# Maintain chat history for conversational agent
chat_history = []

def process_user_input(user_input):
    global chat_history
    # The conversational agent expects an input dict with 'input' and 'chat_history'
    try:
        result = agent.invoke({
            "input": user_input,
            "chat_history": chat_history
        })
        # The result may contain 'output' and possibly updated chat_history
        if "chat_history" in result:
            chat_history = result["chat_history"]
        elif hasattr(agent, "memory") and hasattr(agent.memory, "chat_memory"):
            chat_history = getattr(agent.memory.chat_memory, "messages", chat_history)
        return result["output"] if "output" in result else str(result)
    except Exception as e:
        return f"Error: {e}"
