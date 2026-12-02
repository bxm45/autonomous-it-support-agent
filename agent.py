import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from tools import get_server_health, fetch_recent_logs, restart_service, escalate_to_engineer

# Load API key from .env file
load_dotenv()
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_APIKEY"),
)

# Maps tool names (strings) to actual Python functions
AVAILABLE_FUNCTIONS = {
    "get_server_health": get_server_health,
    "fetch_recent_logs": fetch_recent_logs,
    "restart_service": restart_service,
    "escalate_to_engineer": escalate_to_engineer,
}

tools_schema = [
    {
        "type": "function",
        "function": {
            "name": "get_server_health",
            "description": "Checks the current CPU and memory usage of a specific server.",
            "parameters": {
                "type": "object",
                "properties": {
                    "server_id": {
                        "type": "string",
                        "description": "The ID of the server, e.g. 'payment-server-01'"
                    }
                },
                "required": ["server_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "fetch_recent_logs",
            "description": "Retrieves the most recent log entries from a server to diagnose errors.",
            "parameters": {
                "type": "object",
                "properties": {
                    "server_id": {
                        "type": "string",
                        "description": "The ID of the server."
                    },
                    "lines": {
                        "type": "integer",
                        "description": "Number of log lines to fetch."
                    }
                },
                "required": ["server_id"]
            }
        }
    },

     # --- SOLUTION TASK 3: Define Schema for restart_service ---
    {
        "type": "function",
        "function": {
            "name": "restart_service",
            "description": "Restarts a specific server service. Use this when CPU usage is critically high or the process is unresponsive.",
            "parameters": {
                "type": "object",
                "properties": {
                    "server_id": {"type": "string", "description": "The ID of the server to restart."}
                },
                "required": ["server_id"]
            }
        }
    },
    # --- SOLUTION TASK 4: Define Schema for escalate_to_engineer ---
    {
        "type": "function",
        "function": {
            "name": "escalate_to_engineer",
            "description": "Escalates the issue to a human engineer.Use this when automated fixes fail, or when the error logs indicate a complex issue like a payment gateway failure.",
            "parameters": {
                "type": "object",
                "properties": {
                     "summary": {"type": "string", "description": "A brief summary of the findings (health status, log errors) and why you are escalating."}
                },
                "required": ["summary"]
            }
        }
    }

    ]


def run_it_agent(user_issue: str):
    print(f"\n{'='*50}")
    print(f"NEW INCIDENT: {user_issue}")
    print(f"{'='*50}")

    messages = [
        {
            "role": "system",
            "content": (
                "You are a Level 1 IT Incident Responder. "
                "Investigate server issues by checking health and logs. "
                "If CPU or Memory is above 90%, restart the service. "
                "If logs show critical dependency errors that a restart won't fix, escalate to an engineer."
            )
        },
        {
            "role": "user",
            "content": user_issue
        }
    ]
    while True:
        print("\n[Your Agent Thinking...]")
        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=messages,
            tools=tools_schema,
            tool_choice="auto"
        )

        response_msg = response.choices[0].message
        messages.append(response_msg)

        if response_msg.tool_calls:
            for tool_call in response_msg.tool_calls:
                func_name = tool_call.function.name
                func_args = json.loads(tool_call.function.arguments)

                print(f"\n[Calling tool: {func_name} with {func_args}]")
                function_to_call = AVAILABLE_FUNCTIONS.get(func_name)
                tool_output = function_to_call(**func_args)

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": func_name,
                    "content": tool_output
                })
        else:
            print(f"\n{'='*50}")
            print(f"FINAL RESPONSE:\n{response_msg.content}")
            print(f"{'='*50}\n")
            break

