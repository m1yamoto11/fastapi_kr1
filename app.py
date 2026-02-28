from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/")
def get_html():
    return FileResponse("index.html")

@app.post("/calculate")
def calculate(num1: int, num2: int):
    return {"result": num1 + num2}

from models import User

user = User(name="ТВОЁ ИМЯ", id=1)

@app.get("/users")
def get_user():
    return user 

from pydantic import BaseModel

class UserAge(BaseModel):
    name: str
    age: int

@app.post("/user")
def check_user(user: UserAge):
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": user.age >= 18
    }

from pydantic import BaseModel, Field, field_validator

class Feedback(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    message: str = Field(min_length=10, max_length=500)

    @field_validator("message")
    def check_bad_words(cls, value):
        bad_words = ["кринж", "рофл", "вайб"]
        for word in bad_words:
            if word in value.lower():
                raise ValueError("Использование недопустимых слов")
        return value

feedbacks = []

@app.post("/feedback")
def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {"message": f"Feedback received. Thank you, {feedback.name}."}