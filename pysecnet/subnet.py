import ipaddress


def cidr_to_mask(prefix):
    """Convert CIDR prefix length to subnet mask string.
    
    Args:
        prefix: Integer between 0 and 32.
    
    Returns:
        Subnet mask as dotted string e.g. '255.255.255.0'.
    
    Raises:
        ValueError: If prefix is out of range.
    """
    if not isinstance(prefix, int):
        raise TypeError("Prefix must be an integer")
    if prefix < 0 or prefix > 32:
        raise ValueError("Prefix must be between 0 and 32")
    mask_bits = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF
    return _int_to_ipv4(mask_bits)


def mask_to_cidr(mask):
    """Convert subnet mask string to CIDR prefix length.
    
    Args:
        mask: Dotted decimal mask like '255.255.255.0'.
    
    Returns:
        Integer CIDR prefix length.
    
    Raises:
        ValueError: If mask is invalid.
    """
    parts = mask.split(".")
    if len(parts) != 4:
        raise ValueError("Invalid mask format")
    binary = []
    for p in parts:
        n = int(p)
        if n < 0 or n > 255:
            raise ValueError("Invalid mask octet")
        binary.append(f"{n:08b}")
    binary_str = "".join(binary)
    ones = binary_str.find("0")
    if ones == -1:
        return 32
    if "1" in binary_str[ones:]:
        raise ValueError("Invalid subnet mask: ones followed by zeros pattern broken")
    return ones


def _int_to_ipv4(n):
    """Convert 32-bit integer to dotted IPv4 string."""
    return f"{(n >> 24) & 0xFF}.{(n >> 16) & 0xFF}.{(n >> 8) & 0xFF}.{n & 0xFF}"


def network_address(ip_str, prefix):
    """Calculate network address for given IP and CIDR prefix.
    
    Args:
        ip_str: IPv4 address string.
        prefix: CIDR prefix length.
    
    Returns:
        Network address as string.
    """
    ip_int = _ipv4_to_int(ip_str)
    mask_int = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF
    return _int_to_ipv4(ip_int & mask_int)


def broadcast_address(ip_str, prefix):
    """Calculate broadcast address for given IP and CIDR prefix.
    
    Args:
        ip_str: IPv4 address string.
        prefix: CIDR prefix length.
    
    Returns:
        Broadcast address as string.
    """
    ip_int = _ipv4_to_int(ip_str)
    mask_int = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF
    host_bits = (32 - prefix) if prefix < 32 else 0
    broadcast_int = (ip_int & mask_int) | ((1 << host_bits) - 1)
    return _int_to_ipv4(broadcast_int)


def _ipv4_to_int(ip_str):
    """Convert dotted IPv4 string to 32-bit integer."""
    parts = ip_str.split(".")
    if len(parts) != 4:
        raise ValueError("Invalid IP address")
    result = 0
    for i, p in enumerate(parts):
        n = int(p)
        if n < 0 or n > 255:
            raise ValueError("Invalid IP octet")
        result |= n << (24 - (i * 8))
    return result


def usable_hosts(ip_str, prefix):
    """Return list of usable host addresses in a subnet.
    
    Args:
        ip_str: Any IP in the subnet.
        prefix: CIDR prefix length.
    
    Returns:
        List of host address strings (excludes network/broadcast).
        For /31 returns both addresses, for /32 returns [ip].
    """
    if prefix == 32:
        return [ip_str]
    net_addr = network_address(ip_str, prefix)
    bcast_addr = broadcast_address(ip_str, prefix)
    net_int = _ipv4_to_int(net_addr)
    bcast_int = _ipv4_to_int(bcast_addr)
    if prefix == 31:
        return [_int_to_ipv4(net_int), _int_to_ipv4(bcast_int)]
    return [_int_to_ipv4(i) for i in range(net_int + 1, bcast_int)]


def subnet_info(ip_str, prefix):
    """Return dictionary with full subnet information.
    
    Args:
        ip_str: IPv4 address string.
        prefix: CIDR prefix length.
    
    Returns:
        Dict with network, broadcast, mask, prefix, usable count, hosts.
    """
    net = network_address(ip_str, prefix)
    bcast = broadcast_address(ip_str, prefix)
    mask = cidr_to_mask(prefix)
    hosts = usable_hosts(ip_str, prefix)
    return {
        "network": net,
        "broadcast": bcast,
        "mask": mask,
        "prefix": prefix,
        "usable_count": len(hosts),
        "usable_hosts": hosts,
    }

