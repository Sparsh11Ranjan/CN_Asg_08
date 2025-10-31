from dataclasses import dataclass
from typing import List, Tuple
from ip_utils import ip_to_binary, get_network_prefix

@dataclass(frozen=True)
class RouteEntry:
    prefix_bits: str   # binary prefix
    length: int        # prefix length
    out_link: str

class Router:
    def __init__(self, routes: List[Tuple[str, str]]):
        """
        routes: list of (cidr, out_link)
        Example: [("223.1.0.0/24", "Link 0"), ...]
        """
        self._table: List[RouteEntry] = []
        self._build_forwarding_table(routes)

    def _build_forwarding_table(self, routes: List[Tuple[str, str]]) -> None:
        table: List[RouteEntry] = []
        for cidr, link in routes:
            # get binary prefix only, also grab its length
            prefix_bits = get_network_prefix(cidr)
            table.append(RouteEntry(prefix_bits, len(prefix_bits), link))
        # Sort by prefix length descending for simple LPM scan
        table.sort(key=lambda e: e.length, reverse=True)
        self._table = table

    def route_packet(self, dest_ip: str, default_gateway: str = "Default Gateway") -> str:
        """
        Return out_link for dest_ip using Longest Prefix Match.
        """
        dest_bits = ip_to_binary(dest_ip)
        for entry in self._table:
            if dest_bits.startswith(entry.prefix_bits):
                return entry.out_link
        return default_gateway

# Self-test (optional)
if __name__ == "__main__":
    routes = [
        ("223.1.1.0/24", "Link 0"),
        ("223.1.2.0/24", "Link 1"),
        ("223.1.3.0/24", "Link 2"),
        ("223.1.0.0/16", "Link 4 (ISP)"),
    ]
    r = Router(routes)
    assert r.route_packet("223.1.2.5") == "Link 1"
    assert r.route_packet("223.1.250.1") == "Link 4 (ISP)"
    assert r.route_packet("198.51.100.1") == "Default Gateway"
    print("Router tests passed.")
