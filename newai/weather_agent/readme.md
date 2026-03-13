

-- wearther api---
https://wttr.in/{city}?format=%C+%t




<!-- how code fixed  -->
Now let’s fix **your agent problem**.

## Why you see `⚠ Unknown step`

Your code only recognizes these steps:

```python
if step in ["analyse", "think", "validate"]:
```

But the model sometimes returns things like:

* `"analysis"`
* `"thinking"`
* `"observation"`
* `"final"`

So your program reaches this part:

```python
print("⚠ Unknown step")
```

because the step name **does not exactly match**.

---

# Proper Fix (Best Solution)

Normalize the step before checking it.

### Replace this line

```python
step = parsed.get("step")
```

### With this

```python
step = parsed.get("step", "").lower().strip()
```

---

# Also Update Your Step Check

Replace this:

```python
elif step in ["analyse", "think", "validate"]:
```

with this more flexible version:

```python
elif step in ["analyse", "analysis", "think", "thinking", "validate"]:
```

---

# Also Add Observation Handling

After tool calls your system sends:

```json
{"step":"observe","output":"..."}
```

But your code doesn't handle `"observe"`.

Add this:

```python
elif step in ["observe", "observation"]:
    print(f"👀 OBSERVE: {parsed.get('content')}")
    continue
```

---

# Final Correct Logic Block

Replace your step handling section with this:

```python
step = parsed.get("step", "").lower().strip()

# TOOL
if step == "tool":

    tool_name = parsed.get("tool")
    tool_input = parsed.get("input")

    print(f"🛠 Calling {tool_name}({tool_input})")

    if tool_name in available_tool:

        result = available_tool[tool_name](tool_input)

        print(f"🛠 Result: {result}")

        messages.append({
            "role": "user",
            "content": json.dumps({
                "step": "observe",
                "output": result
            })
        })

        continue

# THINKING STEPS
elif step in ["analyse", "analysis", "think", "thinking", "validate"]:

    print(f"🧠 {step.upper()}: {parsed.get('content')}")
    continue

# FINAL ANSWER
elif step == "result":

    print(f"\n🤖 {parsed.get('content')}\n")
    break

else:
    print(f"⚠ Unknown step: {step}")
    break
```

---

# After Fix Your Agent Will Print Like This

Example:

```
> what is the weather of kolkata

🧠 ANALYSE: The user is asking for weather in Kolkata.
🧠 THINK: I need to call the weather tool.
🛠 Calling get_weather(kolkata)
🛠 Result: The weather in kolkata is Sunny +30°C

🤖 The weather in Kolkata is Sunny with a temperature of 30°C.
```

---

💡 **Pro tip:**
If you want your agent to behave like **ChatGPT reasoning agents**, I can also show you how to build a **proper ReAct loop agent (much cleaner and smarter)** with Ollama.








Your **code is actually working**, but the reason you **don’t see the reasoning steps** like:

```
🧠 analyse
🧠 think
🛠 tool
🤖 result
```

is **NOT your Python code**.
It is because of the **model you are using**:

```
gemma3:270m
```

That model is **extremely small**, so it often:

* skips reasoning steps
* jumps directly to result
* ignores the system prompt structure

---

# Why Your Code Prints Nothing

Your code only prints when the model returns:

```json
{ "step": "analyse" }
{ "step": "think" }
{ "step": "validate" }
```

But the small model usually returns something like:

```json
{ "step": "result", "content": "The weather in Kolkata is ..." }
```

So the loop **skips the reasoning prints**.

---

# Fix 1 (Best) — Use a Better Model

Run:

```bash
ollama pull qwen2.5
```

Then change your code:

```python
model="qwen2.5"
```

or

```python
model="llama3.2"
```

These models **follow system prompts much better**.

---

# Fix 2 — Force Reasoning with Examples

Add **one example conversation** in `messages` before the loop.

Example:

```python
messages = [
    {"role": "system", "content": SYSTEM_PROMPT},

    {"role": "user", "content": "What is 2+2"},
    {"role": "assistant", "content": json.dumps({"step":"analyse","content":"User asking a math question"})},
    {"role": "assistant", "content": json.dumps({"step":"think","content":"2+2 equals 4"})},
    {"role": "assistant", "content": json.dumps({"step":"result","content":"2+2 = 4"})},
]
```

This **teaches the model how to respond**.

---

# Fix 3 — Print Raw Model Output (Debug)

Add this line before parsing:

```python
print("MODEL:", content)
```

Example:

```python
content = response.choices[0].message.content
print("MODEL:", content)
parsed_response = json.loads(content)
```

Then you can see what the model **actually returns**.

---

# The Real Reason (Important)

Your **agent code is correct**.

The real issue is:

| Problem            | Reason                     |
| ------------------ | -------------------------- |
| No reasoning steps | model too small            |
| Skips tool calls   | model not capable          |
| Direct answer      | weak instruction following |

---

# Recommended Models for Agents

Best for your code:

```
qwen2.5
llama3.2
deepseek-r1
mistral
```

Example change:

```python
response = client.chat.completions.create(
    model="qwen2.5",
    response_format={"type": "json_object"},
    messages=messages,
)
```

---

✅ If you want, I can also show you how to build a **proper ReAct Agent like LangChain / AutoGPT** using Ollama with:

* automatic reasoning loops
* multiple tools
* planning
* much smarter behaviour.
