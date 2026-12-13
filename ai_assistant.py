
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

from hardware_tools import execute_hardware_tool


# Load API key from local .env file.
load_dotenv()

# First check environment variables.
API_KEY = os.getenv("GEMINI_API_KEY")

# If not found, check Streamlit Cloud Secrets.
if not API_KEY:
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except Exception:
        API_KEY = None

if not API_KEY:
    raise ValueError(
        "Gemini API key not found. Check your .env file or Streamlit secrets."
    )

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"

conversation_history = []


# Define the hardware functions Gemini can request.
hardware_tool = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="get_cpu_info",
            description="Get the laptop's processor, CPU cores and CPU usage."
        ),
        types.FunctionDeclaration(
            name="get_memory_info",
            description="Get the laptop's available RAM and memory usage."
        ),
        types.FunctionDeclaration(
            name="get_disk_info",
            description="Get disk and partition information."
        ),
        types.FunctionDeclaration(
            name="get_os_info",
            description="Get the operating system and Linux kernel details."
        ),
        types.FunctionDeclaration(
            name="get_gpu_info",
            description="Get available GPU and PCI device information."
        )
    ]
)


SYSTEM_INSTRUCTION = """
You are a Linux Hardware Q&A Assistant.

You have access to five hardware tools:
- get_cpu_info
- get_memory_info
- get_disk_info
- get_os_info
- get_gpu_info

IMPORTANT RULES:

1. For every question asking about actual laptop hardware,
   you MUST call the relevant hardware function.
2. Never answer hardware questions using assumptions
   or previously supplied hardware information.
3. Wait for the actual tool result before answering.
4. Never invent hardware specifications.
5. Explain technical concepts in simple language.
6. Remember previous conversation messages.
7. Understand follow-up questions using conversation history.
8. Mention WSL2 limitations when relevant.
9. Never claim a tool was executed unless it was executed.
10. For general educational questions, answer using your
    general knowledge without unnecessarily calling tools.
"""


def answer_hardware_question(question):
    """
    Answer hardware questions using Gemini function calling.
    """

    global conversation_history

    # Add the user's question to conversation history.
    conversation_history.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=question)]
        )
    )

    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=conversation_history,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                tools=[hardware_tool],
                tool_config=types.ToolConfig(
                    function_calling_config=types.FunctionCallingConfig(
                        mode="ANY"
                    )
                ),
                automatic_function_calling=types.AutomaticFunctionCallingConfig(
                    disable=True
                )
            )
        )

        # Allow a maximum of three tool-calling rounds.
        for _ in range(3):

            function_calls = response.function_calls

            if not function_calls:
                break

            # Preserve Gemini's function-call response.
            conversation_history.append(
                response.candidates[0].content
            )

            function_response_parts = []

            for function_call in function_calls:

                tool_name = function_call.name

                print(f"\n[TOOL CALLED: {tool_name}]")

                # Execute only approved hardware functions.
                result = execute_hardware_tool(tool_name)

                print("[TOOL EXECUTION RESULT]", result["success"])

                function_response_parts.append(
                    types.Part.from_function_response(
                        name=tool_name,
                        response=result
                    )
                )

            # Send actual tool results back to Gemini.
            conversation_history.append(
                types.Content(
                    role="user",
                    parts=function_response_parts
                )
            )

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=conversation_history,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_INSTRUCTION,
                    tools=[hardware_tool],
                    automatic_function_calling=types.AutomaticFunctionCallingConfig(
                        disable=True
                    )
                )
            )

        if response.text:

            conversation_history.append(
                types.Content(
                    role="model",
                    parts=[types.Part.from_text(text=response.text)]
                )
            )

            return response.text

        return "The AI model did not return a text response."

    except Exception as error:

        # Remove the latest unanswered question.
        if (
            conversation_history
            and conversation_history[-1].role == "user"
        ):
            conversation_history.pop()

        return f"Gemini API error: {error}"


def reset_conversation():
    """Clear previous conversation history."""

    conversation_history.clear()

    return "Conversation history cleared."
