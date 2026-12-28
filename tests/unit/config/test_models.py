import pytest
from pydantic import ValidationError
from dme.config.models import MappingConfig, MappingMetadata, FieldMapping


class TestMappingMetadata:

    @pytest.mark.parametrize(
        "data",
        [
            {"name": "mapping", "description": "Example"},
        ]
    )
    def test_valid_metadata(self, data):
        result = MappingMetadata.model_validate(data)

        assert isinstance(result, MappingMetadata)
        assert result.name == data["name"]
        assert result.description == data["description"]

    @pytest.mark.parametrize(
        "data",
        [
            {"name": None, "description": "Example"},
            {"description": "Example"},
            {"name": "mapping", "description": None},
            {"name": "mapping", "description": []},
        ],
        ids=[
            "null name",
            "missing_name",
            "null description",
            "invaid_description_type",
        ]
    )
    def test_missing_name(self, data):
        with pytest.raises(ValidationError):
            MappingMetadata.model_validate(data)


class TestFieldMapping:

    @pytest.mark.parametrize(
        "data",
        [
            {"source": "test_data.id", "target": "id"},
        ]
    )
    def test_valid_source_mapping(self, data):
        result = FieldMapping.model_validate(data)
        assert isinstance(result, FieldMapping)
        assert result.source == data["source"]
        assert result.target == data["target"]

    @pytest.mark.parametrize(
        "data",
        [
            {"target": "id", "constant": 2},
        ]
    )
    def test_valid_constant_mapping(self, data):
        result = FieldMapping.model_validate(data)

        assert result.constant == data["constant"]
        assert result.target == data["target"]

    @pytest.mark.parametrize(
        "data",
        [
            {"source": "test_data.id", "target": "id", "constant": 2},
        ]
    )
    def test_source_and_constant(self, data):
        with pytest.raises(ValidationError):
            FieldMapping.model_validate(data)

    @pytest.mark.parametrize(
        "data",
        [
            {"target": "id"}
        ]
    )
    def test_missing_source_and_constant(self, data):
        with pytest.raises(ValidationError):
            FieldMapping.model_validate(data)

    @pytest.mark.parametrize(
        "data",
        [
            {"target": "id", "default": 2},
        ]
    )
    def test_default_without_source(self, data):
        with pytest.raises(ValidationError):
            FieldMapping.model_validate(data)


class TestMappingConfig:
    @pytest.mark.parametrize(
        "data",
        [
            {
                "metadata": {
                    "name": "mapping",
                    "description": "Example",
                },
                "fields": [{
                    "source": "test_data.id",
                    "target": "id",
                }]
            },
        ]
    )
    def test_valid_config(self, data):
        result = MappingConfig.model_validate(data)

        assert result.metadata.name == "mapping"
        assert result.metadata.description == "Example"
        assert result.fields[0].source == "test_data.id"
        assert result.fields[0].target == "id"

    @pytest.mark.parametrize(
        "data",
        [
            {
                "fields": [{
                    "source": "test_data.id",
                    "target": "id",
                }]
            },
        ]
    )
    def test_missing_metadata(self, data):
        with pytest.raises(ValidationError):
            MappingConfig.model_validate(data)

    @pytest.mark.parametrize(
        "data",
        [
            {
                "metadata": {
                    "name": "mapping",
                    "description": "Example",
                },
            },
        ]
    )
    def test_missing_fields(self, data):
        with pytest.raises(ValidationError):
            MappingConfig.model_validate(data)
