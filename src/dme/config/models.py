from pydantic import BaseModel
from typing import List, Optional


class MappingMetadata(BaseModel):
    name: str
    description: str


class FieldMapping(BaseModel):
    source: str
    target: str
    constant: Optional[str]
    default: Optional[str]
    transformations: Optional[List[str]]


class MappingConfig(BaseModel):
    metadata: MappingMetadata
    fields: List[FieldMapping]
