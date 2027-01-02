import os
import json
import time
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from google import genai
from google.genai import types

from day3.tools import search_services, calc_quote

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_NAME = "gemini-3.5-flash-lite"
MAX_STEPS = 5

LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "agent.log"

# Tool 1: Search available EzuraArc services
search_services_declaration = types.FunctionDeclaration(
    name="search_services",
    description=(
        "Search the fictional EzuraArc service catalogue "
        "using keywords. Use this tool when the user asks "
        "about available services. Returns matching services "
        "with their names and descriptions."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Keywords describing the service the user needs."
            }
        },
        "required": ["query"]
    }
)


# Tool 2: Calculate a sample service quotation
calc_quote_declaration = types.FunctionDeclaration(
    name="calc_quote",
    description=(
        "Calculate a sample price range for a supported "
        "EzuraArc service based on the number of pages. "
        "Use this tool whenever the user asks for a price "
        "estimate. Never calculate or invent prices yourself."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {
            "service": {
                "type": "string",
                "description": "Exact supported service name."
            },
            "pages": {
                "type": "integer",
                "description": "Number of pages requested. Must be positive."
            }
        },
        "required": ["service", "pages"]
    }
)


# Combine both function declarations into one Gemini tool
ezuraarc_tools = types.Tool(
    function_declarations=[
        search_services_declaration,
        calc_quote_declaration
    ]
)


print("Gemini tool declarations created successfully!")

for function in ezuraarc_tools.function_declarations:
    print(f"- {function.name}: {function.description}")


def execute_tool(tool_name, arguments):

    try:
        if tool_name == "search_services":
            return search_services(**arguments)

        elif tool_name == "calc_quote":
            return calc_quote(**arguments)

        else:
            return {
                "error": f"Unknown tool: {tool_name}"
            }

    except (TypeError, ValueError) as error:
        return {
            "error": f"Invalid tool arguments: {str(error)}"
        }

    except Exception as error:
        return {
            "error": f"Tool execution failed: {str(error)}"
        }


def log_tool_call(tool_name, arguments, result, elapsed_time):

    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "tool_name": tool_name,
        "arguments": arguments,
        "result": result,
        "time_taken_seconds": round(elapsed_time, 4)
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(log_entry, ensure_ascii=False) + "\n")


def run_agent(user_message):

    conversation = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_message)]
        )
    ]

    for step in range(MAX_STEPS):

        print(f"\n--- Agent Step {step + 1} ---")

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=conversation,
            config=types.GenerateContentConfig(
                tools=[ezuraarc_tools]
            )
        )

        model_content = response.candidates[0].content
        conversation.append(model_content)

        function_calls = response.function_calls

        if not function_calls:
            print("\nAgent:", response.text)
            return

        for function_call in function_calls:

            print(f"Tool requested: {function_call.name}")
            print(f"Arguments: {function_call.args}")

            arguments = dict(function_call.args)

            start_time = time.perf_counter()

            result = execute_tool(
                function_call.name,
                arguments
            )

            elapsed_time = time.perf_counter() - start_time

            log_tool_call(
                function_call.name,
                arguments,
                result,
                elapsed_time
            )

            print("Tool result:", result)

            function_response = types.Part.from_function_response(
                name=function_call.name,
                response={"result": result}
            )

            conversation.append(
                types.Content(
                    role="user",
                    parts=[function_response]
                )
            )

    print("\nAgent stopped: Maximum step limit reached.")

if __name__ == "__main__":

    print("EzuraArc Agent is ready!")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        run_agent(user_input)    