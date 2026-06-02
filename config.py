import json
import logging
import pathlib
from models import Server

logger = logging.getLogger(__name__)


class ConfigError(ValueError):
    pass


class ConfigLoader:
    def __init__(self, path: str):
        self.path = pathlib.Path(path)

    def load(self) -> list[Server]:
        try:
            raw = json.loads(self.path.read_text())
        except FileNotFoundError:
            raise ConfigError("File not found")
        except json.JSONDecodeError:
            raise ConfigError("Invalid JSON")

        servers = []
        for i, entry in enumerate(raw, start=1):
            servers.append(Server(
                id=i,
                name=entry["name"],
                host=entry["host"],
                port=entry["port"],
            ))
        return servers
