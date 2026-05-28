from pydantic import BaseModel,Field
from typing import Optional
from datetime import datetime


class TaskBaseSchema(BaseModel):
    title: str = Field(...,max_length=100)
    description:  Optional[str] = Field(None,max_length=300)
    is_done: bool = Field(...,default=False)

class TaskCreateSchema(TaskBaseSchema):
    pass

class TaskUpdateSchema(TaskBaseSchema):
    pass

class TaskResponseSchema(TaskBaseSchema):
    id :int = Field(...)

    created_at :datetime = Field(...)
    updated_at :datetime = Field(...)


