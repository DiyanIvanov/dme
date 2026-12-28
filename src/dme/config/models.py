from pydantic import BaseModel, Field
from typing import Optional, Any


class MappingMetadata(BaseModel):
    name: str
    description: str


class FieldMapping(BaseModel):
    source: Optional[str] = None
    target: str
    constant: Optional[str] = None
    default: Optional[Any] = None
    transformations: list[str] = Field(default_factory=list)


class MappingConfig(BaseModel):
    metadata: MappingMetadata
    fields: list[FieldMapping]
