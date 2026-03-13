# # from dotenv import load_dotenv
# from openai import OpenAI


# # load_dotenv()

# client = OpenAI(
#     api_key="",
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
# )


# SYSTEM_PROMPT = f"""
#     You are an helpfull AI Assistant who is specialized in resolving user query.
#     You work on start, plan, action, observe mode.

#     For the given user query and available tools, plan the step by step execution, based on the planning,
#     select the relevant tool from the available tool. and based on the tool selection you perform an action to call the tool.

#     Wait for the observation and based on the observation from the tool call resolve the user query.

#     Rules:
#     - Follow the Output JSON Format.
#     - Always perform one step at a time and wait for next input
#     - Carefully analyse the user query

#     Output JSON Format:
#     {{
#         "step": "string",
#         "content": "string",
#         "function": "The name of function if the step is action",
#         "input": "The input parameter for the function",
#     }}

#     Available Tools:
#     - "get_weather": Takes a city name as an input and returns the current weather for the city
#     - "run_command": Takes linux command as a string and executes the command and returns the output after executing it.

#     Example:
#     User Query: What is the weather of new york?
#     Output: {{ "step": "plan", "content": "The user is interseted in weather data of new york" }}
#     Output: {{ "step": "plan", "content": "From the available tools I should call get_weather" }}
#     Output: {{ "step": "action", "function": "get_weather", "input": "new york" }}
#     Output: {{ "step": "observe", "output": "12 Degree Cel" }}
#     Output: {{ "step": "output", "content": "The weather for new york seems to be 12 degrees." }}

# """

# #### approch one ####
# try:
#     response = client.chat.completions.create(
#         model="gemini-2.5-flash-lite",
#         # model="gpt-4o-mini",
#         messages=[
#             {"role": "system", "content": SYSTEM_PROMPT},
#             {"role": "user", "content": "hey there !"},
#         ],
#     )
#     print(response.choices[0].message.content)
# except Exception as e:
#     print(e)


# #### approch two ####
# try:
#     response = client.responses.create(
#         # model="gemini-2.5-flash",
#         model="gpt-5.2",
#         input="Write a short bedtime story about a unicorn.",
#     )

#     print(response.output_text)
# except Exception as e:
#     print(e)


from openai import OpenAI

# 1. Initialize Client for Gemini via OpenAI Bridge
# NOTE: Replace the key below with a fresh one if yours is expired.
client = OpenAI(
    api_key=API_KEY,
    # base_url="https://api.x.ai/v1",  # grok
    # base_url="https://openrouter.ai/api/v1/chat/completions",  # open router
    base_url="https://openrouter.ai",  # open router
    # base_url="https://generativelanguage.googleapis.com/v1beta/openai/", # gemini#
)

SYSTEM_PROMPT = """
    You are a helpful AI Assistant who is specialized in resolving user query.
    You work on start, plan, action, observe mode.
    ... (rest of your prompt) ...
"""

#### Approach One: Chat Completions ####
print("--- Running Approach One ---")
try:
    response = client.chat.completions.create(
        model="gemini-1.5-flash",  # Corrected stable model name
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": "hey there !"},
        ],
    )
    print(f"AI Response: {response.choices[0].message.content}")
except Exception as e:
    print(f"Approach One Error: {e}")


#### Approach Two: Standard Text Generation ####
# Note: 'client.responses.create' is for Realtime API.
# For standard models like Gemini/GPT, always use chat.completions.
print("\n--- Running Approach Two ---")
try:
    response = client.chat.completions.create(
        model="gemini-1.5-flash",
        messages=[
            {"role": "user", "content": "Write a short bedtime story about a unicorn."}
        ],
    )
    print(f"AI Story: {response.choices[0].message.content}")
except Exception as e:
    print(f"Approach Two Error: {e}")


# grok
print("\n--- grok part running ---")
try:
    response = client.chat.completions.create(
        model="grok-4",
        messages=[
            {"role": "user", "content": "Write a short bedtime story about a unicorn."}
        ],
    )
    print(f"AI Story: {response.choices[0].message.content}")
except Exception as e:
    print(f"Approach Two Error: {e}")


# open router
print("\n--- oopen router  part running ---")
try:
    response = client.chat.completions.create(
        model="google/gemini-2.0-flash-exp:free",
        messages=[
            {"role": "user", "content": "Write a short bedtime story about a unicorn."}
        ],
    )
    content = response.choices[0].message.content
    print(f"AI Story: {content}")
except Exception as e:
    print(f"Approach Two Error: {e}")
