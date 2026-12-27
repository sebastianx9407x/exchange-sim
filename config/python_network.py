from config.config import (
    PYTHON3,
    REPO_PATH,
    NetworkBridgeConfig,
    NetworkConfig,
    NetworkNamespaceConfig,
)

assert PYTHON3 is not None

_NETWORK_DIR = REPO_PATH / "python_network"

_BRIDGE = NetworkBridgeConfig(name="network-vbr")

_SERVER_PROCESS = str(_NETWORK_DIR / "server.py")
_SERVER = NetworkNamespaceConfig(
    name="py-server",
    veth="py-server-veth",
    peer="py-server-peer",
    ip="10.0.0.1/24",
    isolated=False,
    cmds=[PYTHON3, _SERVER_PROCESS],
)

_CLIENT_PROCESS = str(_NETWORK_DIR / "client.py")
_CLIENTS_N = 3
_CLIENTS = [
    NetworkNamespaceConfig(
        name=f"py-client{i}",
        veth=f"py-client-veth{i}",
        peer="py-client-peer",
        ip=f"10.0.0.{i}/24",
        isolated=True,
        cmds=[PYTHON3, _CLIENT_PROCESS, _SERVER.get_stripped_ip()],
    )
    for i in range(2, _CLIENTS_N + 2)
]

_NAMESPACES = [_SERVER] + _CLIENTS

PYTHON_CONFIG = NetworkConfig(_BRIDGE, _NAMESPACES)
