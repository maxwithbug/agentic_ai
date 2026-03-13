from openai import OpenAI
from dotenv import load_dotenv
import requests


# load_dotenv()
# client=OpenAI()


def get_weather(city:str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)
    if response.status_code == 200 :
        return f"thet werather in {city} is {response.text}"

    return "somthing went wrong "    


# def main():
#     user_quary = input(">")
#     response = client.chat.completions.create(
#         model="gpt-40",
#         messages=[
#             {"role":"user","content":user_quary},

#         ]
#     )

#     print(f"🤖:{response.choices[0].message.content}")


# main()
print(get_weather("goa"))

# ollama
# from fastapi import FastAPI, Body
# from ollama import Client

# app = FastAPI()
# client = Client(
#     host="http://localhost:11434/",
# )


# @app.get("/")
# def read_root():
#     return {"Hello": "World"}


# @app.get("/items/{item_id}")
# def read_item(item_id: int, q: str | None = None):
#     return {"item_id": item_id, "q": q}


# @app.post("/chat")
# def chat(message: str = Body(..., description="the message")):
#     response = client.chat(
#         model="gemma3:270m", messages=[{"role": "user", "content": message}]
#     )
#     return {"response": response.message.content}
