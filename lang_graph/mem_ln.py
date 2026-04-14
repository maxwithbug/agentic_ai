# from dotenv import load_dotenv

# load_dotenv()
# from openai import OpenAI
# import os
# from mem0 import Memory
# from langchain_ollama import ChatOllama
# from langchain_core.messages import HumanMessage, SystemMessage

# config = {
#     "version": "v1.1",
#     "embedder": {
#         "provider": "ollama",
#         "config": {
#             "model": "qwen2.5:1.5b",
#             "ollama_base_url": "http://localhost:11434",
#         },
#     },
#     "llm": {
#         "provider": "ollama",
#         "config": {
#             "model": "qwen2.5:1.5b",
#             "ollama_base_url": "http://localhost:11434",
#         },
#     },
#     "vector_store": {
#         "provider": "qdrant",
#         "config": {
#             "host": "localhost",
#             "port": 6333,
#         },
#     },
# }

# localClient = Memory.from_config(config)
# # llm = ChatOllama(model="qwen2.5:1.5b", base_url="http://localhost:11434")


# llm = OpenAI(
#     base_url="https://integrate.api.nvidia.com/v1",
#     api_key=os.getenv("deep_api_key"),
# )


# query = input("> ")

# # ✅ STEP 1: Retrieve relevant memories BEFORE calling LLM
# past_memories = localClient.search(query, user_id="Suman")
# memory_text = (
#     "\n".join([m["memory"] for m in past_memories["results"]])
#     if past_memories["results"]
#     else "No memories yet."
# )

# print(f"🧠 Retrieved memories: {memory_text}")

# # ✅ STEP 2: Inject memories into system prompt
# system_prompt = f"""You are a helpful assistant.
# Here is what you remember about the user:
# {memory_text}

# Use this information to give a personalized response."""

# # response = llm.invoke(
# #     [
# #         SystemMessage(content=system_prompt),  # ← memories injected here
# #         HumanMessage(content=query),
# #     ]
# # )
# # print(f"AI said: {response.content}")

# response = llm.chat.completions.create(
#     model="deepseek-ai/deepseek-v3.2",
#     messages=[
#         {"role": "user", "content": query},
#         {"role": "system", "content": system_prompt},
#     ],
# )
# print(f"AI said: {response.choices[0].message.content}")


# # ✅ STEP 3: Save new interaction to memory
# messages = [
#     {"role": "user", "content": query},
#     {"role": "assistant", "content": response.choices[0].message.content},
# ]
# localClient.add(messages, user_id="Suman")
# print("✅ Saved to memory")


# from dotenv import load_dotenv

# load_dotenv()

# import os
# from openai import OpenAI
# from mem0 import Memory

# # ------------------ CONFIG ------------------
# config = {
#     "version": "v1.1",
#     "embedder": {
#         "provider": "ollama",
#         "config": {
#             "model": "nomic-embed-text",
#             "ollama_base_url": "http://localhost:11435",
#         },
#     },
#     "llm": {
#         "provider": "ollama",
#         "config": {
#             "model": "qwen2.5:1.5b",
#             "ollama_base_url": "http://localhost:11435",
#         },
#     },
#     "graph_store": {
#         "provider": "neo4j",
#         "config": {
#             "url": os.getenv("NEO4J_CONNECTION_URL"),
#             "username": "4c2af18f",
#             "password": os.getenv("NEO4J_PASSWORD"),
#         },
#     },
#     "vector_store": {
#         "provider": "qdrant",
#         "config": {
#             "host": "localhost",
#             "port": 6334,
#         },
#     },
# }

# # ------------------ INIT ------------------
# memory_client = Memory.from_config(config)

# client = OpenAI(
#     base_url="https://integrate.api.nvidia.com/v1",
#     api_key=os.getenv("DEEP_API_KEY"),
# )

# # ------------------ INPUT ------------------
# query = input("> ")

# # ------------------ MEMORY RETRIEVE ------------------
# try:
#     past_memories = memory_client.search(query, user_id="Suman")
#     results = past_memories.get("results", [])

#     memory_text = (
#         "\n".join([m["memory"] for m in results]) if results else "No memories yet."
#     )
# except Exception as e:
#     print(f"⚠️ Memory error: {e}")
#     memory_text = "Memory unavailable."

# print(f"\n🧠 Memories:\n{memory_text}")

# # ------------------ PROMPT ------------------
# system_prompt = f"""You are a helpful assistant.

# User memory:
# {memory_text}

# Instructions:
# - Use memory if relevant
# - Ignore if not relevant
# - Be natural and helpful
# """

# # ------------------ LLM CALL ------------------
# try:
#     response = client.chat.completions.create(
#         model="deepseek-ai/deepseek-v3.2",
#         messages=[
#             {"role": "system", "content": system_prompt},
#             {"role": "user", "content": query},
#         ],
#     )

#     answer = response.choices[0].message.content
#     print(f"\n🤖 AI: {answer}")

# except Exception as e:
#     print(f"❌ LLM error: {e}")
#     exit()

# # ------------------ SAVE MEMORY ------------------
# try:
#     messages = [
#         {"role": "user", "content": query},
#         {"role": "assistant", "content": answer},
#     ]

#     memory_client.add(messages, user_id="Suman")
#     print("✅ Saved to memory")

# except Exception as e:
#     print(f"⚠️ Save error: {e}")


from dotenv import load_dotenv

load_dotenv()
import os
from groq import Groq
from mem0 import Memory
from qdrant_client.models import Distance, VectorParamsfrom dotenv import load_dotenv
load_dotenv()
import os
from groq import Groq
from langchain_neo4j import Neo4jGraph, GraphCypherQAChain
from langchain_groq import ChatGroq

# ------------------ INIT ------------------
graph = Neo4jGraph(
    url=os.getenv("NEO4J_CONNECTION_URL"),
    username=os.getenv("NEO4J_USERNAME"),
    password=os.getenv("NEO4J_PASSWORD"),
)

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
)

chain = GraphCypherQAChain.from_llm(
    llm=llm,
    graph=graph,
    verbose=True,       # ← shows what Cypher the LLM generates
    allow_dangerous_requests=True,
)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

print("🚀 Assistant ready! Type 'exit' to quit.\n")

while True:
    query = input("You: ").strip()
    if not query:
        continue
    if query.lower() in ["exit", "quit"]:
        print("👋 Goodbye!")
        break

    # ------------------ MEMORY RETRIEVE ------------------
    try:
        memory_text = chain.invoke({"query": f"What do you know about user Suman related to: {query}"})["result"]
    except Exception as e:
        print(f"⚠️ Memory retrieval error: {e}")
        memory_text = "No memories yet."

    print(f"\n🧠 Memories:\n{memory_text}\n")

    # ------------------ PROMPT ------------------
    system_prompt = f"""You are a helpful and friendly personal assistant.

Here is what you remember about the user:
{memory_text}

Instructions:
- Use memory if relevant to the question
- Ignore memory if it's not relevant
- Be natural, concise, and helpful
"""

    # ------------------ LLM CALL ------------------
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query},
            ],
        )
        answer = response.choices[0].message.content
        print(f"\n🤖 AI: {answer}\n")
    except Exception as e:
        print(f"❌ LLM error: {e}")
        continue

    # ------------------ SAVE MEMORY ------------------
    try:
        chain.invoke({"query": f"Save this fact about user Suman: User said '{query}' and AI replied '{answer}'"})
        print("✅ Saved to memory")
    except Exception as e:
        print(f"⚠️ Save error: {e}")