from pydantic import BaseModel, Field, model_validator
from typing import Optional, Any, Self


class MappingMetadata(BaseModel):
    name: str
    description: str


class FieldMapping(BaseModel):
    source: Optional[str] = None
    target: str
    constant: Optional[Any] = None
    default: Optional[Any] = None
    transformations: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_mapping_fields(self) -> Self:
        fields = self.model_fields_set
        if "constant" in fields and "source" in fields:
            raise ValueError("Cannot set both constant and source.")

        if not "constant" in fields and not "source" in fields:
            raise ValueError("Either constant or source is required.")

        if "source" in fields and self.source is None:
            raise ValueError("Cannot set source to `None`.")

        if "default" in fields and not "source" in fields:
            raise ValueError("Source is required when default value is provided.")

        return self

class MappingConfig(BaseModel):
    metadata: MappingMetadata
    fields: list[FieldMapping]
