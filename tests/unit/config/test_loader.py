import pytest
from pydantic import ValidationError
from dme.config.loader import load_config
from dme.config.models import MappingConfig

valid_data = """
metadata:
    name: test
    description: test
    
fields:
    - source: data.id
      target: id
"""

invalid_data = """
metadata:
    name: test
    description: test

fields:
    - target: id
"""

invalid_yaml = """
metadata:
name: test
    description: test
fields:
    - source: data.id
      target: id
"""


class TestConfigLoader:

    def test_load_config_with_valid_data(self, tmp_path):
        path = tmp_path / "config.yml"
        path.write_text(valid_data, encoding="utf-8")

        config = load_config(path)
        assert isinstance(config, MappingConfig)

    def test_load_config_with_invalid_data(self, tmp_path):
        path = tmp_path / "config.yml"
        path.write_text(invalid_data, encoding="utf-8")

        with pytest.raises(ValidationError):
            load_config(path)

    def test_load_config_with_empty_yaml(self, tmp_path):
        path = tmp_path / "config.yml"
        path.write_text("", encoding="utf-8")

        with pytest.raises(ValueError):
            load_config(path)

    def test_load_config_with_invalid_yaml(self, tmp_path):
        path = tmp_path / "config.yml"
        path.write_text(invalid_yaml, encoding="utf-8")
        with pytest.raises(ValueError):
            load_config(path)

    def test_non_existent_config(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            load_config(tmp_path / "config.yml")
