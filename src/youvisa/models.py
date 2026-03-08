from pydantic import BaseModel


class Process(BaseModel):
    process_id: str
    status: str
    updated_at: str
