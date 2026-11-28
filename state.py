from typing import TypedDict


class ChatState(TypedDict):
    question: str
    category: str
    response: str