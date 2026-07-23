import ipaddress
import re
import socket


_HOSTNAME_RE = re.compile(
    r"^(?!-)[A-Z\d-]{1,63}(?<!-)$", re.IGNORECASE
)


def validate_ip(ip_str):
    """Validate an IPv4 or IPv6 address string.
    
    Args:
        ip_str: IP address string.
    
    Returns:
        True if valid, False otherwise.
    """
    try:
        ipaddress.ip_address(ip_str)
        return True
    except ValueError:
        return False


def validate_ipv4(ip_str):
    """Validate an IPv4 address string specifically.
    
    Args:
        ip_str: IPv4 address string.
    
    Returns:
        True if valid IPv4, False otherwise.
    """
    try:
        addr = ipaddress.ip_address(ip_str)
        return isinstance(addr, ipaddress.IPv4Address)
    except ValueError:
        return False


def validate_ipv6(ip_str):
    """Validate an IPv6 address string specifically.
    
    Args:
        ip_str: IPv6 address string.
    
    Returns:
        True if valid IPv6, False otherwise.
    """
    try:
        addr = ipaddress.ip_address(ip_str)
        return isinstance(addr, ipaddress.IPv6Address)
    except ValueError:
        return False


def validate_hostname(hostname):
    """Validate a hostname per RFC 1123.
    
    Args:
        hostname: Hostname string.
    
    Returns:
        True if valid, False otherwise.
    """
    if not hostname or len(hostname) > 253:
        return False
    if hostname.endswith("."):
        hostname = hostname[:-1]
    parts = hostname.split(".")
    for part in parts:
        if not _HOSTNAME_RE.match(part):
            return False
    return True


def parse_cidr(cidr_str):
    """Parse a CIDR notation string into IP and prefix.
    
    Args:
        cidr_str: CIDR string like '192.168.1.0/24'.
    
    Returns:
        Tuple of (ip_string, prefix_int).
    
    Raises:
        ValueError: If format is invalid.
    """
    if "/" not in cidr_str:
        raise ValueError("CIDR must contain /")
    ip_part, prefix_part = cidr_str.rsplit("/", 1)
    if not validate_ipv4(ip_part):
        raise ValueError(f"Invalid IP in CIDR: {ip_part}")
    try:
        prefix = int(prefix_part)
    except ValueError:
        raise ValueError(f"Invalid prefix in CIDR: {prefix_part}")
    if prefix < 0 or prefix > 32:
        raise ValueError(f"Prefix must be 0-32, got {prefix}")
    return ip_part, prefix


def is_private_ip(ip_str):
    """Check if an IP address is in a private range.
    
    Args:
        ip_str: IP address string.
    
    Returns:
        True if private, False otherwise.
    """
    try:
        addr = ipaddress.ip_address(ip_str)
        return addr.is_private
    except ValueError:
        return False


def is_loopback(ip_str):
    """Check if an IP address is a loopback address.
    
    Args:
        ip_str: IP address string.
    
    Returns:
        True if loopback, False otherwise.
    """
    try:
        addr = ipaddress.ip_address(ip_str)
        return addr.is_loopback
    except ValueError:
        return False


def ip_to_int(ip_str):
    """Convert IPv4 string to integer.
    
    Args:
        ip_str: IPv4 address.
    
    Returns:
        Integer representation.
    """
    parts = [int(x) for x in ip_str.split(".")]
    return (parts[0] << 24) + (parts[1] << 16) + (parts[2] << 8) + parts[3]


def int_to_ip(n):
    """Convert integer to IPv4 string.
    
    Args:
        n: 32-bit integer.
    
    Returns:
        IPv4 dotted string.
    """
    return f"{(n >> 24) & 0xFF}.{(n >> 16) & 0xFF}.{(n >> 8) & 0xFF}.{n & 0xFF}"

