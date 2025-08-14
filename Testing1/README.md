# Agentic System for Windows

This project is a fully functional agentic system for Windows that uses LangChain and a custom OpenAI-compatible LLM to process natural language commands and perform system tasks (open apps, file management, brightness/volume, reminders, etc.), all via a floating popup chatbox (PySide6). Not terminal-based. Ready to run.

## Features
- Natural language input (LLM interprets any phrasing)
- Floating popup chatbox UI (PySide6)
- LangChain for agent orchestration
- Uses your LLM key (from .env)
- Can open apps, manage files, adjust brightness/volume, set reminders, etc.
- Multi-step commands supported

## Setup
1. Create a `.env` file in the project root with your API key:
   ```
   API_KEY=your_api_key_here
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the system:
   ```
   python main.py
   ```

## Project Structure
- `main.py` - Entry point
- `agentic_system/agent.py` - LangChain agent and tool definitions
- `agentic_system/tools/` - System task modules
- `agentic_system/ui/` - Chatbox UI code

---
