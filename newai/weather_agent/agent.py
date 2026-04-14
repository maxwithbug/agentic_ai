# # from dotenv import load_dotenv
# # from openai import OpenAI
# # import json
# # import requests
# # load_dotenv()
#
# # client = OpenAI(
# #     base_url="http://localhost:11434/v1",
# #     api_key="api_key",  # Ollama doesn't need a real key, but the library requires a string
# # )
#
#
# # def get_weather(city: str):
# #     url = f"https://wttr.in/{city.lower()}?format=%C+%t"
# #     response = requests.get(url)
# #     if response.status_code == 200:
# #         return f"thet werather in {city} is {response.text}"
#
# #     return "somthing went wrong "
#
# # available_tool = {"get_weather": get_weather}
#
# # # Chain Of Thought: The model is encouraged to break down reasoning step by step before arriving at an answer.
#
# # SYSTEM_PROMPT = """
# #     You are an helpfull AI assistant who is specialized in resolving user query.
# #     For the given user input, analyse the input and break down the problem step by step.
#
# #     The steps are you get a user input, you analyse, you think, you think again, and think for several times and then return the output with an explanation.
#
# #     Follow the steps in sequence that is "analyse", "think", "output", "validate" and finally "result".
# #     you can aslo call a tool  if required from the list of available tools
# #     for every tool call wait for the observe step which is the output frrom called tool
#
# #     Rules:
# #     1. Follow the strict JSON output as per schema.
# #     2. Always perform one step at a time and wait for the next input.
# #     3. Carefully analyse the user query,
#
# #     Output Format:
# #     {{ "step": "START"|"PLAN"|"OUTPUT"|"TOOL"  , "content": "string" "tool":"string", "input" :"string" }}
#
# #     Available Tools:
# #     - get_weather: takes city name as an input string and retrurns the weather info about the city
#
# #     Example 1 :
# #     Input: What is 2 + 2
# #     Output: {{ "step": "analyse", "content": "Alight! The user is interest in maths query and he is asking a basic arthematic operation" }}
# #     Output: {{ "step": "think", "content": "To perform this addition, I must go from left to right and add all the operands." }}
# #     Output: {{ "step": "output", "content": "4" }}
# #     Output: {{ "step": "validate", "content": "Seems like 4 is correct ans for 2 + 2" }}
# #     Output: {{ "step": "result", "content": "2 + 2 = 4 and this is calculated by adding all numbers" }}
#
# #     Example 2 :
# #     Input: What is 2 + 2 * 5 / 3
# #     Output: {{ "step": "analyse", "content": "Alight! The user is interest in maths query and he is asking a basic arthematic operations" }}
# #     Output: {{ "step": "think", "content": "To perform this addition, I must use BODMAS rule" }}
# #     Output: {{ "step": "validate", "content": "Correct, using BODMAS is the right approach here" }}
# #     Output: {{ "step": "think", "content": "First I need to solve division that is 5 / 3 which gives 1.66666666667" }}
# #     Output: {{ "step": "validate", "content": "Correct, using BODMAS the division must be performed" }}
# #     Output: {{ "step": "think", "content": "Now as I have already solved 5 / 3 now the equation looks lik 2 + 2 * 1.6666666666667" }}
# #     Output: {{ "step": "validate", "content": "Yes, The new equation is absolutely correct" }}
# #     Output: {{ "step": "validate", "think": "The equation now is 2 + 3.33333333333" }}
# #     and so on.....
#
# #     Example 3:
# #     START: What is the weather of delhi ?
# #     PLAN: {{ "step": "analyse", "content": "The user is inquiring about real-time weather information for a specific location: Delhi, India." }}
# #     PLAN: { "step": "analyse", "content": "The user is interested in getting the current weather for Delhi, India." }
# #     PLAN: { "step": "think", "content": "I need to check my available tools to find one that can fetch real-time weather data." }
# #     PLAN: { "step": "validate", "content": "The 'get_weather' tool is identified as the correct tool for this request." }
# #     PLAN: { "step": "think", "content": "I will now prepare the tool call using 'delhi' as the input for the city parameter." }
# #     PLAN: { "step": "observe", "content": "Calling the get_weather tool for the city: delhi", "tool": "get_weather", "params": { "city": "delhi" } }
# #     PLAN: { "step": "final_answer", "content": "The current weather in Delhi is 28°C with clear skies." }
# #     PLAN: {{ "step": "TOOL":"tool", "get_weather", "input":"kolkata" }}
# #     PLAN: {{ "step": "observe":"tool", "get_weather", "output":"the temp of kolkata is cloudy with 20C" }}
# #     PLAN: {{ "step": "PLAN":"content:"greate i got the weather info about kolkata" }}
# #     PLAN: {{ "step": "PLAN":"content:"greate i got the weather info about kolkata" }}
# #     OUTPUT: {{ "step": "OUTPUT":"the current weather of kolkata is  20C with some cloudy sky" }}
#
#
# # """
# #                                         #  Output: {{ "step": "think", "content": "To provide an accurate answer, I need to access a weather API or a search tool to fetch the current temperature, humidity, and sky conditions for Delhi." }}
# #                                         # Output: {{ "step": "validate", "content": "Correct, weather is dynamic data that cannot be answered via internal knowledge alone; an external lookup is required." }}
# #                                         # Output: {{ "step": "think", "content": "I will now perform a search for 'current weather in Delhi' to get the most recent data for March 2026." }}
# #                                         # Output: {{ "step": "validate", "content": "The search query is specific and will yield the necessary parameters like Celsius, wind speed, and precipitation." }}
# #                                         # Output: {{ "step": "think", "content": "Based on the fetched data, the temperature is 28°C with clear skies and 40% humidity." }}
# #                                         # Output: {{ "step": "validate", "content": "The data retrieved is consistent with the current seasonal patterns in North India." }}
# #                                         # Output: {{ "step": "final_answer", "content": "The current weather in Delhi is 28°C with clear skies and a light breeze." }}
#
#
# #                                         # response = client.chat.completions.create(
# #                                         #     model="gpt-4.1-mini",
# #                                         #     response_format={"type": "json_object"},
# #                                         #     messages=[
# #                                         #         { "role": "system", "content": SYSTEM_PROMPT },
# #                                         #         { "role": "user", "content": "What is 5 / 2 * 3 to the power 4" },
# #                                         #         { "role": "assistant", "content": json.dumps({ "step": "analyse", "content": "The user is asking to calculate the value of the expression 5 divided by 2, multiplied by 3 raised to the power of 4." })  },
# #                                         #         { "role": "assistant", "content": json.dumps({"step": "think", "content": "According to the order of operations (PEMDAS/BODMAS), I need to calculate the exponent first: 3 to the power 4. Then I perform the division 5/2. Finally, I multiply the results."})  },
# #                                         #         { "role": "assistant", "content": json.dumps({"step": "output", "content": "3 to the power 4 equals 81, 5 divided by 2 equals 2.5, and 2.5 multiplied by 81 equals 202.5"})  },
# #                                         #         { "role": "assistant", "content": json.dumps({"step": "validate", "content": "Double-checking the calculations: 3^4 = 81 is correct, 5/2 = 2.5 is correct, and 2.5 * 81 = 202.5 is also correct."})  },
# #                                         #         { "role": "assistant", "content": json.dumps({"step": "result", "content": "The value of the expression 5 / 2 * 3^4 is 202.5, computed by first calculating 3^4 = 81, then dividing 5 by 2 to get 2.5, and multiplying 2.5 by 81."})  },
#
# #                                         #     ]
# #                                         # )
#
# #                                         # print("\n\n🤖:", response.choices[0].message.content, "\n\n")
#
#
# # messages = [{"role": "system", "content": SYSTEM_PROMPT}]
# #                                         #available_tool = {"get_weather": get_weather}  # Define this globally
#
#
# # while True :
# #     query = input("> ")
# #     messages.append({"role": "user", "content": query})
#
# #     while True:
# #         response = client.chat.completions.create(
# #             model="gemma3:270m",  # or "gemma3:270m or llama3"
# #             response_format={"type": "json_object"},
# #             messages=messages,
# #         )
#
# #         messages.append(
# #             {"role": "assistant", "content": response.choices[0].message.content}
# #         )
# #         parsed_response = json.loads(response.choices[0].message.content)
#
# #         if parsed_response.get("step") == "TOOL":
#
#
# #             tool_to_call = parsed_response.get("tool")
# #             tool_input = parsed_response.get("tool")
#
# #             # tool_input = parsed_response.get("input")
# #             print(f"🛠️:{tool_to_call}({tool_input})")
#
#
# #             tool_response = available_tool[tool_to_call](tool_input)
# #             print(f"🛠️:{tool_to_call}({tool_input})={tool_response}")
#
# #                                                             # if parsed_response.get("step") == "TOOL":
# #                                                             #     tool_to_call = parsed_response.get("tool")
# #                                                             #     tool_input = parsed_response.get("input") # Fixed this line
#
# #                                                             # if tool_to_call in available_tool:
# #                                                             #     tool_response = available_tool[tool_to_call](tool_input)
# #             messages.append(
# #                 {
# #                     "role": "developer",
# #                     "content": json.dumps(
# #                         {
# #                             "step": "observe",
# #                             "tool": tool_to_call,
# #                             "input": tool_input,
# #                             "output": tool_response,
# #                         }
# #                     ),
# #                 }
# #             )
# #             continue
#
# #         if parsed_response.get("step") == "think":
# #             # Make a Claude API Call and append the result as validate
# #             messages.append({"role": "assistant", "content": "<>"})
# #             continue
#
# #         if parsed_response.get("step") != "result":
# #             print("          🧠:", parsed_response.get("content"))
# #             continue
#
# #         print("🤖:", parsed_response.get("content"))
# #         break
#
#
# # ____-----______-------______-------______-------GEMINI CODE ____-----______-------______-------______-------
#

# PROBLEM IS OLLAMA DOSEN'T  HAVE PARSE IT HAS CREATE


#
# from dotenv import load_dotenv
# from openai import OpenAI
# import json
# import requests
# from pydantic import BaseModel, Field
# from typing import Optional
#
# load_dotenv()
#
# # Pointing to local Ollama Docker/Desktop
# client = OpenAI(
#     base_url="http://localhost:11434/v1",
#     api_key="api_key",
# )
#
#
# def get_weather(city: str):
#     # Fixed string formatting and basic error handling
#     url = f"https://wttr.in/{city.lower()}?format=%C+%t"
#     try:
#         response = requests.get(url)
#         if response.status_code == 200:
#             return f"The weather in {city} is {response.text}"
#         return "Weather service currently unavailable."
#     except Exception:
#         return "Could not connect to weather service."
#
#
# available_tool = {"get_weather": get_weather}
#
# SYSTEM_PROMPT = """
#     You are a highly analytical and helpful AI assistant. Your goal is to resolve user queries by breaking them down into logical, verifiable steps.
#
#     ### EXECUTION RULES:
#     1. **Step-by-Step:** You must always follow the sequence: analyse -> think -> validate -> (optional TOOL) -> result.
#     2. **Single Output:** Perform only ONE step at a time. Do not jump to the result immediately.
#     3. **JSON Format:** Your entire response must be a single, valid JSON object.
#     4. **Wait for Input:** After a "TOOL" call or a "think" step, wait for the next system/user observation.
#
#     ### SCHEMA:
#     {
#       "step": "analyse" | "think" | "validate" | "TOOL" | "result",
#       "content": "Your reasoning or final answer here",
#       "tool": "name_of_tool_if_applicable",
#       "input": "parameter_for_tool_if_applicable"
#     }
#
#     ### AVAILABLE TOOLS:
#     - get_weather: Takes a 'city' string. Use this for ANY location-based weather queries.
#
#     ### EXAMPLES:
#
#     Example 1 (General Knowledge):
#     User: Why is the sky blue?
#     Output: { "step": "analyse", "content": "The user is asking for a scientific explanation regarding the color of the sky." }
#     Output: { "step": "think", "content": "This involves Rayleigh scattering, where shorter blue wavelengths of sunlight are scattered more by the atmosphere." }
#     Output: { "step": "validate", "content": "Rayleigh scattering is the correct physical principle here. I should explain it simply." }
#     Output: { "step": "result", "content": "The sky appears blue because of Rayleigh scattering. As sunlight reaches Earth's atmosphere, it is scattered in all directions by the gases and particles in the air. Blue light travels in shorter, smaller waves and is scattered more than the other colors, which is why we see a blue sky." }
#
#     Example 2 (Task Execution):
#     User: What's the weather like in London?
#     Output: { "step": "analyse", "content": "The user wants real-time data for London. I must use a tool." }
#     Output: { "step": "TOOL", "tool": "get_weather", "input": "london" }
#     [System provides Observation]
#     Output: { "step": "result", "content": "The current weather in London is 12°C with light rain." }
#
#     Example 3 (Logic/Math):
#     User: If I have 3 apples and buy 2 more, how many do I have?
#     Output: { "step": "analyse", "content": "Basic addition problem: 3 + 2." }
#     Output: { "step": "think", "content": "Calculate 3 + 2 = 5." }
#     Output: { "step": "validate", "content": "The math is correct. No complex variables involved." }
#     Output: { "step": "result", "content": "You now have 5 apples." }
# """
#
# print('\n\n\n')
#
# # pydentic formatting
# class Myoutputformat(BaseModel):
#     step: str = Field(
#         ..., description="the ID of the step example : PLAN,OUTPUT,TOOL,etc"
#     )
#     content: Optional[str] = Field(
#         None, description="the optional string content for the step"
#     )
#     tool: Optional[str] = Field(
#         None, description="the name of the tool to call if applicable"
#     )
#     input: Optional[str] = Field(
#         None, description="the input paramas for the step"
#     )
#
#
#
#
#
#
# messages = [{"role": "system", "content": SYSTEM_PROMPT}]
#
# while True:
#     query = input("> ")
#     if query.lower() in ["exit", "quit"]:
#         break
#
#     messages.append({"role": "user", "content": query})
#
#     while True:
#         response = client.chat.completions.parse(
#             model="gemma3:270m",
#             response_format=Myoutputformat,
#             messages=messages,
#         )
#
#         resp_content = response.choices[0].message.content
#         messages.append(
#             {"role": "assistant", "content":resp_content}
#         )
#
#         try:
#             parsed_response = response.choices[0].message.parsed
#         except json.JSONDecodeError:
#             print("Error: AI returned invalid JSON")
#             break
#
#         step = parsed_response.step
#
#         # //START
#         if parsed_response.step=='START':
#             print('🔥',parsed_response.content)
#             continue
#
#         # TOOL CALL LOGIC
#         if step == "TOOL":
#             tool_name = parsed_response.tool
#             tool_input = parsed_response.input
#
#             print(f"🛠️  Calling: {tool_name}({tool_input})...")
#
#             if tool_name in available_tool:
#                 result = available_tool[tool_name](tool_input)
#                 print(f"🛠️  Response: {result}")
#
#                 # Append observation for the AI to see
#                 messages.append(
#                     {
#                         "role": "user",
#                         "content": json.dumps({"step": "observe", "output": result}),
#                     }
#                 )
#                 continue  # Loop back so AI can process the tool result
#             else:
#                 print(f"❌ Tool {tool_name} not found.")
#                 break
#
#         # THINKING LOGIC
#         if step in ["analyse", "think", "validate"]:
#             print(f"   🧠 {step.upper()}: {parsed_response.content}")
#             # We don't 'break' here because we want the AI to keep moving to the next step
#             continue
#
#         # FINAL RESULT LOGIC
#         if step == "result":
#             print(f"🤖: {parsed_response.content}")
#             break
#
#         # Fallback if AI gets stuck
#         break


# ----------_________---------__________-----------__________


# from dotenv import load_dotenv
# from openai import OpenAI
# import json
# import requests

# load_dotenv()

# # Connect to local Ollama
# client = OpenAI(
#     base_url="http://localhost:11434/v1",
#     api_key="api_key",
# )


# def get_weather(city: str):
#     url = f"https://wttr.in/{city.lower()}?format=%C+%t"
#     try:
#         response = requests.get(url, timeout=5)
#         if response.status_code == 200:
#             return f"The weather in {city} is {response.text}"
#         return "Weather service currently unavailable."
#     except Exception:
#         return "Could not connect to weather service."


# available_tool = {"get_weather": get_weather}


# SYSTEM_PROMPT = """
# You are a highly analytical AI assistant.

# Always respond with a JSON object following this schema:

# {
#   "step": "analyse" | "think" | "validate" | "TOOL" | "result",
#   "content": "reasoning or final answer",
#   "tool": "tool name if needed",
#   "input": "tool input"
# }

# Rules:
# 1. Only one step per response.
# 2. Follow order: analyse -> think -> validate -> (optional TOOL) -> result
# 3. Wait for observation after tool call.
# 4. Response must be valid JSON.
# """

# print("\n🤖 Weather Agent Ready! Type 'exit' to stop.\n")

# messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# while True:
#     query = input("> ")

#     if query.lower() in ["exit", "quit"]:
#         print("Goodbye!")
#         break

#     messages.append({"role": "user", "content": query})

#     while True:

#         response = client.chat.completions.create(
#             model="gemma3:270m",
#             response_format={"type": "json_object"},
#             messages=messages,
#         )

#         resp_content = response.choices[0].message.content

#         try:
#             parsed = json.loads(resp_content)
#         except json.JSONDecodeError:
#             print("❌ Model returned invalid JSON")
#             break

#         messages.append({"role": "assistant", "content": resp_content})

#         step = parsed.get("step")

#         # TOOL CALL
#         if step == "TOOL":

#             tool_name = parsed.get("tool")
#             tool_input = parsed.get("input")

#             print(f"🛠 Calling {tool_name}({tool_input})")

#             if tool_name in available_tool:

#                 result = available_tool[tool_name](tool_input)

#                 print(f"🛠 Result: {result}")

#                 messages.append(
#                     {
#                         "role": "user",
#                         "content": json.dumps({"step": "observe", "output": result}),
#                     }
#                 )

#                 continue

#             else:
#                 print("❌ Tool not found")
#                 break

#         # THINKING STEPS
#         elif step in ["analyse", "think", "validate"]:

#             print(f"🧠 {step.upper()}: {parsed.get('content')}")
#             continue

#         # FINAL RESULT
#         elif step == "result":

#             print(f"\n🤖 {parsed.get('content')}\n")
#             break

#         else:
#             print("⚠ Unknown step")
#             break


# from dotenv import load_dotenv
# from openai import OpenAI
# import json
# import requests

# load_dotenv()

# # Connect to Ollama
# client = OpenAI(
#     base_url="http://localhost:11434/v1",
#     api_key="api_key",
# )

# # ---------------- TOOL ---------------- #


# def get_weather(city: str):
#     url = f"https://wttr.in/{city.lower()}?format=%C+%t"
#     try:
#         response = requests.get(url, timeout=5)
#         if response.status_code == 200:
#             return f"The weather in {city} is {response.text}"
#         return "Weather service currently unavailable."
#     except Exception:
#         return "Could not connect to weather service."


# available_tool = {"get_weather": get_weather}

# # ---------------- SYSTEM PROMPT ---------------- #

# SYSTEM_PROMPT = """
# #     You are a highly analytical and helpful AI assistant. Your goal is to resolve user queries by breaking them down into logical, verifiable steps.
# #
# #     ### EXECUTION RULES:
# #     1. **Step-by-Step:** You must always follow the sequence: analyse -> think -> validate -> (optional TOOL) -> result.
# #     2. **Single Output:** Perform only ONE step at a time. Do not jump to the result immediately.
# #     3. **JSON Format:** Your entire response must be a single, valid JSON object.
# #     4. **Wait for Input:** After a "TOOL" call or a "think" step, wait for the next system/user observation.
# #
# #     ### SCHEMA:
# #     {
# #       "step": "analyse" | "think" | "validate" | "TOOL" | "result",
# #       "content": "Your reasoning or final answer here",
# #       "tool": "name_of_tool_if_applicable",
# #       "input": "parameter_for_tool_if_applicable"
# #     }
# #
# #     ### AVAILABLE TOOLS:
# #     - get_weather: Takes a 'city' string. Use this for ANY location-based weather queries.
# #
# #     ### EXAMPLES:
# #
# #     Example 1 (General Knowledge):
# #     User: Why is the sky blue?
# #     Output: { "step": "analyse", "content": "The user is asking for a scientific explanation regarding the color of the sky." }
# #     Output: { "step": "think", "content": "This involves Rayleigh scattering, where shorter blue wavelengths of sunlight are scattered more by the atmosphere." }
# #     Output: { "step": "validate", "content": "Rayleigh scattering is the correct physical principle here. I should explain it simply." }
# #     Output: { "step": "result", "content": "The sky appears blue because of Rayleigh scattering. As sunlight reaches Earth's atmosphere, it is scattered in all directions by the gases and particles in the air. Blue light travels in shorter, smaller waves and is scattered more than the other colors, which is why we see a blue sky." }
# #
# #     Example 2 (Task Execution):
# #     User: What's the weather like in London?
# #     Output: { "step": "analyse", "content": "The user wants real-time data for London. I must use a tool." }
# #     Output: { "step": "TOOL", "tool": "get_weather", "input": "london" }
# #     [System provides Observation]
# #     Output: { "step": "result", "content": "The current weather in London is 12°C with light rain." }
# #
# #     Example 3 (Logic/Math):
# #     User: If I have 3 apples and buy 2 more, how many do I have?
# #     Output: { "step": "analyse", "content": "Basic addition problem: 3 + 2." }
# #     Output: { "step": "think", "content": "Calculate 3 + 2 = 5." }
# #     Output: { "step": "validate", "content": "The math is correct. No complex variables involved." }
# #     Output: { "step": "result", "content": "You now have 5 apples." }
# # """

# print("\n🤖 Weather Agent Ready! Type 'exit' to quit.\n")

# messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# # ---------------- MAIN LOOP ---------------- #

# while True:

#     query = input("> ")

#     if query.lower() in ["exit", "quit"]:
#         print("Goodbye!")
#         break

#     messages.append({"role": "user", "content": query})

#     while True:

#         response = client.chat.completions.create(
#             model="gemma3:270m",
#             response_format={"type": "json_object"},
#             messages=messages,
#         )

#         resp_content = response.choices[0].message.content

#         try:
#             parsed = json.loads(resp_content)
#         except json.JSONDecodeError:
#             print("❌ Model returned invalid JSON")
#             break

#         messages.append({"role": "assistant", "content": resp_content})

#         step = parsed.get("step", "").lower().strip()

#         # ---------------- TOOL ---------------- #

#         if step == "tool":

#             tool_name = parsed.get("tool")
#             tool_input = parsed.get("input")

#             print(f"🛠 Calling {tool_name}({tool_input})")

#             if tool_name in available_tool:

#                 result = available_tool[tool_name](tool_input)

#                 print(f"🛠 Result: {result}")

#                 messages.append(
#                     {
#                         "role": "user",
#                         "content": json.dumps({"step": "observe", "output": result}),
#                     }
#                 )

#                 continue

#             else:
#                 print("❌ Tool not found")
#                 break

#         # ---------------- THINKING ---------------- #

#         elif step in ["analyse", "analysis", "think", "thinking", "validate"]:

#             print(f"🧠 {step.upper()}: {parsed.get('content')}")
#             continue

#         # ---------------- RESULT ---------------- #

#         elif step in ["result", "final"]:

#             print(f"\n🤖 {parsed.get('content')}\n")
#             break

#         # ---------------- UNKNOWN ---------------- #

#         else:

#             print(f"⚠ Unknown step: {step}")
#             break


from dotenv import load_dotenv
from openai import OpenAI
import json
import requests
import os
from pydantic import BaseModel, Field
from typing import Optional 


load_dotenv()


# pipe = pipeline(
#     "image-text-to-text",
#     model="google/gemma-3-27b-it",
#     device="cuda",
#     torch_dtype=torch.bfloat16,
# )
# pipe = pipeline(
#     "image-text-to-text",
#     # model="google/gemma-3-4b-it",
#     model="microsoft/phi-3-mini-4k-instruct",
#     # device="mps", #mac gpu - metal
#     device=-1,   # CPU
#     dtype=torch.float32,
# )
# pipe = pipeline(
#     "text-generation",
#     model="microsoft/phi-3-mini-4k-instruct",
#     device=-1,  # CPU
#     dtype=torch.float32,
# )

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="api_key",
)

# ---------------- TOOL ---------------- #


def Run_command(cmd: str):
    result = os.system(cmd)
    return result


def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)

    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"

    return "Something went wrong while fetching weather."


available_tool = {
    "get_weather": get_weather,
    "run_command": Run_command,
}


# ---------------- SYSTEM PROMPT ---------------- #

SYSTEM_PROMPT = """
    You are a highly analytical and helpful AI assistant. Your goal is to resolve user queries by breaking them down into logical, verifiable steps.

    ### EXECUTION RULES:
    1. **Step-by-Step:** You must always follow the sequence: analyse -> think -> validate -> (optional TOOL) -> result.
    2. **Single Output:** Perform only ONE step at a time. Do not jump to the result immediately.
    3. **JSON Format:** Your entire response must be a single, valid JSON object.
    4. **Wait for Input:** After a "TOOL" call or a "think" step, wait for the next system/user observation.

    
    If the user asks to create a folder you MUST call:
    {
    "step": "TOOL",
    "tool": "run_command",
    "input": "mkdir <folder_name>"
    }

    Never invent new steps like create_folder.
    Only use the allowed steps.

    ### SCHEMA:
    {
      "step": "analyse" | "think" | "validate" | "TOOL" | "result",
      "content": "Your reasoning or final answer here",
      "tool": "name_of_tool_if_applicable",
      "input": "parameter_for_tool_if_applicable"
    }

    ### AVAILABLE TOOLS:
    - get_weather: Takes a 'city' string. Use this for ANY location-based weather queries.
    - run_command(cmd:str): takes a system linux command as a string and executes the command om user,s system and returns output from the command
    ### EXAMPLES:

    Example 1 (General Knowledge):
    User: Why is the sky blue?
    Output: { "step": "analyse", "content": "The user is asking for a scientific explanation regarding the color of the sky." }
    Output: { "step": "think", "content": "This involves Rayleigh scattering, where shorter blue wavelengths of sunlight are scattered more by the atmosphere." }
    Output: { "step": "validate", "content": "Rayleigh scattering is the correct physical principle here. I should explain it simply." }
    Output: { "step": "result", "content": "The sky appears blue because of Rayleigh scattering. As sunlight reaches Earth's atmosphere, it is scattered in all directions by the gases and particles in the air. Blue light travels in shorter, smaller waves and is scattered more than the other colors, which is why we see a blue sky." }

    Example 2 (Task Execution):
    User: What's the weather like in London?
    Output: { "step": "analyse", "content": "The user wants real-time data for London. I must use a tool." }
    Output: { "step": "TOOL", "tool": "get_weather", "input": "london" }
    [System provides Observation]
    Output: { "step": "result", "content": "The current weather in London is 12°C with light rain." }

    Example 3 (Logic/Math):
    User: If I have 3 apples and buy 2 more, how many do I have?
    Output: { "step": "analyse", "content": "Basic addition problem: 3 + 2." }
    Output: { "step": "think", "content": "Calculate 3 + 2 = 5." }
    Output: { "step": "validate", "content": "The math is correct. No complex variables involved." }
    Output: { "step": "result", "content": "You now have 5 apples." }
"""
print("\n/n/n/n/")

class MyOutputFormat(BaseModel):
    step: str = Field(..., description="the ID of the step example : PLAN,OUTPUT,TOOL,etc")
    content: Optional[str] = Field(None, description="the optional string content for the step")
    tool: Optional[str] = Field(None, description="the name of the tool to call if applicable")
    input: Optional[str] = Field(None, description="the input paramas for the step")        


messages_history = [{"role": "system", "content": SYSTEM_PROMPT}]
# messages = [
#     {"role": "system", "content": SYSTEM_PROMPT},
#     {"role": "user", "content": "What is 2+2"},
#     {
#         "role": "assistant",
#         "content": json.dumps(
#             {"step": "analyse", "content": "User asking a math question"}
#         ),
#     },
#     {
#         "role": "assistant",
#         "content": json.dumps({"step": "think", "content": "2+2 equals 4"}),
#     },
#     {
#         "role": "assistant",
#         "content": json.dumps({"step": "result", "content": "2+2 = 4"}),
#     },
# ]

print("\n🤖 Agent Ready (type 'exit' to quit)\n")

# ---------------- MAIN LOOP ---------------- #

while True:

    query = input("> ")

    if query.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    messages_history.append({"role": "user", "content": query})

    while True:

        response = client.chat.completions.create(
            model="qwen2.5:1.5b",
            response_format=MyOutputFormat,
            # response_format={"type": "json_object"},
            messages=messages_history,
        )

        content = response.choices[0].message.content

        # response = pipe(messages_history[-1]["content"], max_new_tokens=200, do_sample=False)
        # content = response[0]["generated_text"]

        try:
            parsed_response = json.loads(content)
        except json.JSONDecodeError:
            print("❌ Invalid JSON returned by model")
            break

        messages_history.append({"role": "assistant", "content": content})

        step = parsed_response.get("step")
        text = parsed_response.get("content")

        # ---------------- TOOL CALL ---------------- #

        if step == "TOOL":

            tool_name = parsed_response.get("tool")
            tool_input = parsed_response.get("input")

            print(f"🛠 Calling {tool_name}({tool_input})")

            if tool_name in available_tool:

                result = available_tool[tool_name](tool_input)

                print(f"🛠 Result: {result}")

                messages_history.append(
                    {
                        "role": "user",
                        "content": json.dumps(
                            {
                                "step": "observe",
                                "output": result,
                            }
                        ),
                    }
                )

                continue

            else:
                print("❌ Tool not found")
                break

        # ---------------- REASONING STEPS ---------------- #

        if step in ["analyse", "analyze", "think", "validate"]:
            print("🧠", text)
            continue
        if step is None:
            print("⚠ Model did not return step. Raw output:")
            print(content)
            break
        # ---------------- FINAL RESULT ---------------- #

        if step == "result":
            print("\n🤖", text, "\n")
            break

        print("⚠ Unknown step:", step)
        break
