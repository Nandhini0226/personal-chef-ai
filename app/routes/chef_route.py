from fastapi import APIRouter
from pydantic import BaseModel
from app.agents.chef_agent import ask_chef
import traceback

router = APIRouter()

class ChefRequest(BaseModel):
    query: str

@router.post("/chef")
def chef(request: ChefRequest):
    try:
        answer = ask_chef(request.query)
        return {"response": answer}
    except Exception as e:
        traceback.print_exc()
        return {"error": str(e)}