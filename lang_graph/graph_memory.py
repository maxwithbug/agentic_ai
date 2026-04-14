# from dotenv import load_dotenv

# load_dotenv()
# import os
# from groq import Groq
# from langchain_neo4j import Neo4jGraph

# # ------------------ INIT ------------------
# client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# graph = Neo4jGraph(
#     url=os.getenv("NEO4J_CONNECTION_URL"),
#     username=os.getenv("NEO4J_USERNAME"),
#     password=os.getenv("NEO4J_PASSWORD"),
# )


# # ------------------ HELPERS ------------------
# def save_memory(user_id: str, memory: str):
#     graph.query(
#         """
#         MERGE (u:User {id: $user_id})
#         CREATE (m:Memory {text: $memory, timestamp: timestamp()})
#         CREATE (u)-[:HAS_MEMORY]->(m)
#     """,
#         {"user_id": user_id, "memory": memory},
#     )


# def get_memories(user_id: str) -> str:
#     results = graph.query(
#         """
#         MATCH (u:User {id: $user_id})-[:HAS_MEMORY]->(m:Memory)
#         RETURN m.text AS memory
#         ORDER BY m.timestamp DESC
#         LIMIT 10
#     """,
#         {"user_id": user_id},
#     )
#     if not results:
#         return "No memories yet."
#     return "\n".join([f"- {r['memory']}" for r in results])


# def extract_memories(query: str, answer: str) -> list:
#     """Ask Groq to extract key facts from conversation."""
#     prompt = f"""Extract key facts about the user from this conversation as a JSON list of strings.
# Only extract personal facts (name, likes, dislikes, job, etc).
# If nothing important, return empty list [].
# Return ONLY a JSON array, nothing else.

# User: {query}
# Assistant: {answer}"""

#     response = client.chat.completions.create(
#         model="llama-3.3-70b-versatile",
#         messages=[{"role": "user", "content": prompt}],
#     )
#     import json

#     try:
#         facts = json.loads(response.choices[0].message.content)
#         return facts if isinstance(facts, list) else []
#     except:
#         return []


# # ------------------ LOOP ------------------
# USER_ID = "Suman"
# print("🚀 Assistant ready! Type 'exit' to quit.\n")

# while True:
#     query = input("You: ").strip()
#     if not query:
#         continue
#     if query.lower() in ["exit", "quit"]:
#         print("👋 Goodbye!")
#         break

#     # ------------------ RETRIEVE ------------------
#     memory_text = get_memories(USER_ID)
#     print(f"\n🧠 Memories:\n{memory_text}\n")

#     # ------------------ PROMPT ------------------
#     system_prompt = f"""You are a helpful and friendly personal assistant.

# Here is what you remember about the user:
# {memory_text}

# Instructions:
# - Use memory if relevant
# - Ignore if not relevant
# - Be natural and helpful
# """

#     # ------------------ LLM CALL ------------------
#     try:
#         response = client.chat.completions.create(
#             model="llama-3.3-70b-versatile",
#             messages=[
#                 {"role": "system", "content": system_prompt},
#                 {"role": "user", "content": query},
#             ],
#         )
#         answer = response.choices[0].message.content
#         print(f"🤖 AI: {answer}\n")
#     except Exception as e:
#         print(f"❌ LLM error: {e}")
#         continue

#     # ------------------ SAVE ------------------
#     facts = extract_memories(query, answer)
#     for fact in facts:
#         save_memory(USER_ID, fact)
#         print(f"✅ Saved: {fact}")

from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()
import os
import json
from groq import Groq
from langchain_neo4j import Neo4jGraph

# debugging script
url = os.getenv("NEO4J_CONNECTION_URL")
username = os.getenv("NEO4J_USERNAME")
password = os.getenv("NEO4J_PASSWORD")

print(f"URL: {url}")
print(f"Username: {username}")
print(f"Password: {'set' if password else 'NOT SET'}")

driver = GraphDatabase.driver(url, auth=(username, password))
try:
    driver.verify_connectivity()
    print("✅ Connected!")
    # List all databases
    with driver.session(database="system") as session:
        result = session.run("SHOW DATABASES")
        print("📦 Available databases:")
        for record in result:
            print(f"  - {record['name']}")
except Exception as e:
    print(f"❌ Failed: {e}")
finally:
    driver.close()


# ------------------ CONFIG ------------------
graph = Neo4jGraph(
    url=os.getenv("NEO4J_CONNECTION_URL"),
    username=os.getenv("NEO4J_USERNAME"),
    password=os.getenv("NEO4J_PASSWORD"),
    database="4c2af18f",
)

# ------------------ INIT ------------------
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
        results = graph.query(
            """
            MATCH (u:User {id: 'Suman'})-[:HAS_MEMORY]->(m:Memory)
            RETURN m.text AS memory
            ORDER BY m.timestamp DESC LIMIT 10
        """
        )
        memory_text = (
            "\n".join([f"- {r['memory']}" for r in results])
            if results
            else "No memories yet."
        )
    except Exception as e:
        print(f"⚠️ Memory retrieval error: {e}")
        memory_text = "Memory unavailable."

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
        extract = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": f"""Extract key personal facts from this conversation as a JSON array of strings.
                    Only extract personal facts (name, likes, dislikes, job, etc). If nothing, return [].
                    Return ONLY a JSON array, nothing else.

                    User: {query}
                    Assistant: {answer}""",
                }
            ],
        )
        facts = json.loads(extract.choices[0].message.content)
        for fact in facts:
            graph.query(
                """
                MERGE (u:User {id: 'Suman'})
                CREATE (m:Memory {text: $fact, timestamp: timestamp()})
                CREATE (u)-[:HAS_MEMORY]->(m)
            """,
                {"fact": fact},
            )
        print(f"✅ Saved: {facts}")
    except Exception as e:
        print(f"⚠️ Save error: {e}")
