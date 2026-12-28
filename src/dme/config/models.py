from pydantic import BaseModel
from typing import List, Optional


class MappingMetadata(BaseModel):
    name: str
    description: str


class FieldMapping(BaseModel):
    source: str
    target: str
    constant: Optional[str] = None
    default: Optional[str] = None
    transformations: Optional[List[str]] = None


class MappingConfig(BaseModel):
    metadata: MappingMetadata
    fields: List[FieldMapping]
