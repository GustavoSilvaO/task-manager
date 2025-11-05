from pydantic import BaseModel, Field, validator
from typing import Optional
import datetime

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: Optional[str] = ''
    due_date: Optional[str] = None

    @validator('due_date')
    def validate_due_date(cls, v):
        if v is None or v == '':
            return None
        try:
            datetime.date.fromisoformat(v)
        except Exception:
            raise ValueError('due_date must be in YYYY-MM-DD format')
        return v
