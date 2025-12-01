from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class Message(BaseModel):
    message: str


class Response(BaseModel):
    response: str


app = FastAPI(title="Hello World Service")


@app.post("/chat", response_model=Response)
async def chat(payload: Message) -> Response:
    """Return `world` when the incoming message equals `hello`."""
    if payload.message.lower() == "hello":
        return Response(response="world")
    raise HTTPException(status_code=400, detail="Unsupported message")
