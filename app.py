
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from QASystem.retrivalandgenration import get_result

app = FastAPI(title="RAG Question Answering API")

# Allow requests from our frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Define the incoming request structure
class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "RAG API is running!"}


@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        return {"answer": "Please enter a question."}

    try:
        answer = get_result(question)

        return {
            "question": question,
            "answer": answer
        }

    except Exception as e:
        return {
            "error": str(e)
        }
