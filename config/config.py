import shutil
from dataclasses import dataclass
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parent
REPO_PATH = CONFIG_PATH.parent

PYTHON3 = shutil.which("python3")


@dataclass
class NetworkNamespaceConfig:
    name: str
    veth: str
    peer: str
    ip: str
    isolated: bool
    cmds: list[str]

    def get_stripped_ip(self) -> str:
        return self.ip.split('/')[0]


@dataclass
class NetworkBridgeConfig:
    name: str


@dataclass
class NetworkConfig:
    bridge: NetworkBridgeConfig
    namespaces: list[NetworkNamespaceConfig]
