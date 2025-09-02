from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

# Allow requests from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Or specify ["http://127.0.0.1:5500"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


memory = {}

@app.get("/")
def home():
    return {"message": "AI Agent is running 🚀"}

@app.get("/chat/")
def chat(user_input: str):
    user_input = user_input.lower()

    if "hello" in user_input:
        return {"response": f"Hello {memory.get('name', 'friend')}"}
    elif "my name is" in user_input:
        name = user_input.split("my name is")[-1].strip().capitalize()
        memory["name"] = name
        return {"response": f"Nice to meet you, {name}!"}
    elif "study" in user_input:
        tips = ["Use flashcards", "Do practice problems", "Teach someone else"]
        return {"response": random.choice(tips)}
    elif "bye" in user_input:
        return {"response": f"Goodbye {memory.get('name', 'friend')}"}
    else:
        return {"response": "I’m still learning"}
