from pydantic import BaseModel

class Note(BaseModel):
    note: str
