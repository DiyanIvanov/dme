from pathlib import Path
from yaml import safe_load, YAMLError
from dme.config.models import MappingConfig


def load_config(path: Path) -> MappingConfig:
    try:
        with open(path, "rb") as f:
            config = safe_load(f)
    except FileNotFoundError:
        raise FileNotFoundError(f"YAML configuration file not found at {path}")
    except YAMLError as exc:
        raise ValueError(f"Invalid YAML configuration file at {path}: {exc}")

    if config is None:
        raise ValueError("YAML configuration file is empty")

    return MappingConfig.model_validate(config)
