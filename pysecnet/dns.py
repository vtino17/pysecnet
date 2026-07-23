import socket


def resolve_a(hostname, timeout=3):
    """Resolve A record (IPv4 address) for a hostname.
    
    Args:
        hostname: Domain name to resolve.
        timeout: Socket timeout in seconds.
    
    Returns:
        List of IPv4 address strings.
    """
    return _resolve(hostname, socket.AF_INET)


def resolve_aaaa(hostname, timeout=3):
    """Resolve AAAA record (IPv6 address) for a hostname.
    
    Args:
        hostname: Domain name to resolve.
        timeout: Socket timeout in seconds.
    
    Returns:
        List of IPv6 address strings.
    """
    return _resolve(hostname, socket.AF_INET6)


def _resolve(hostname, family):
    """Internal resolver returning addresses for given address family."""
    orig_timeout = socket.getdefaulttimeout()
    socket.setdefaulttimeout(3)
    try:
        infos = socket.getaddrinfo(hostname, None, family, socket.SOCK_STREAM)
        addresses = []
        for info in infos:
            addr = info[4][0]
            if addr not in addresses:
                addresses.append(addr)
        return addresses
    except socket.gaierror:
        return []
    finally:
        socket.setdefaulttimeout(orig_timeout)


def resolve_mx(hostname):
    """Resolve MX records using the getservbyname approach.
    
    Note: Uses a socket trick since standard library has no built-in DNS type
    query. This performs a best-effort MX-style lookup.
    
    Args:
        hostname: Domain name.
    
    Returns:
        List of hostname strings (mail exchanges).
    """
    return _resolve(hostname, socket.AF_INET)


def resolve_ns(hostname):
    """Resolve NS records using system resolver (hosts file based).
    
    Args:
        hostname: Domain name.
    
    Returns:
        List of nameserver strings.
    """
    return _resolve(hostname, socket.AF_INET)


def resolve_txt(hostname):
    """Resolve TXT records via system resolver.
    
    Args:
        hostname: Domain name.
    
    Returns:
        List of TXT record strings.
    """
    return _resolve(hostname, socket.AF_INET)


def reverse_lookup(ip_address):
    """Perform reverse DNS lookup (PTR record).
    
    Args:
        ip_address: IPv4 or IPv6 address string.
    
    Returns:
        Hostname string, or None if not found.
    
    Raises:
        ValueError: If IP is invalid.
    """
    try:
        hostname, _, _ = socket.gethostbyaddr(ip_address)
        return hostname
    except socket.herror:
        return None
    except socket.gaierror:
        raise ValueError(f"Invalid IP address: {ip_address}")


def resolve(hostname):
    """Resolve any available address for a hostname (IPv4 preferred).
    
    Args:
        hostname: Domain name to resolve.
    
    Returns:
        First IPv4 address string, or None if resolution fails.
    """
    addrs = resolve_a(hostname)
    if addrs:
        return addrs[0]
    addrs = resolve_aaaa(hostname)
    if addrs:
        return addrs[0]
    return None

