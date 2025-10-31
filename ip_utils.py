from typing import List

def ip_to_binary(ip_address: str) -> str:
    """
    Convert dotted IPv4 to a 32-bit binary string.
    Example: '192.168.1.1' -> '11000000101010000000000100000001'
    """
    octets: List[str] = ip_address.strip().split(".")
    if len(octets) != 4:
        raise ValueError(f"Invalid IPv4 address: {ip_address}")

    bits = []
    for o in octets:
        if not o.isdigit():
            raise ValueError(f"Invalid octet '{o}' in {ip_address}")
        v = int(o)
        if v < 0 or v > 255:
            raise ValueError(f"Octet out of range '{o}' in {ip_address}")
        bits.append(f"{v:08b}")  # 8-bit with leading zeros
    return "".join(bits)

def get_network_prefix(ip_cidr: str) -> str:
    """
    Return just the network prefix bits for a CIDR string.
    Example: '200.23.16.0/23' -> first 23 bits of the address in binary.
    """
    try:
        ip_part, mask_part = ip_cidr.strip().split("/")
        mask_len = int(mask_part)
    except Exception:
        raise ValueError(f"Invalid CIDR notation: {ip_cidr}")

    if mask_len < 0 or mask_len > 32:
        raise ValueError(f"Invalid prefix length /{mask_len}")

    ip_bits = ip_to_binary(ip_part)
    return ip_bits[:mask_len]
