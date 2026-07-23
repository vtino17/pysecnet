import socket
import threading
from collections import OrderedDict as _OrderedDict


_SERVICE_MAP = {
    20: "FTP-data", 21: "FTP", 22: "SSH", 23: "Telnet",
    25: "SMTP", 53: "DNS", 80: "HTTP", 110: "POP3",
    143: "IMAP", 443: "HTTPS", 465: "SMTPS", 993: "IMAPS",
    995: "POP3S", 1433: "MSSQL", 1521: "Oracle DB",
    2049: "NFS", 3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL",
    5900: "VNC", 5901: "VNC-1", 5985: "WinRM-HTTP",
    5986: "WinRM-HTTPS", 6379: "Redis", 8080: "HTTP-Alt",
    8443: "HTTPS-Alt", 9090: "HTTP-Alt2", 11211: "Memcached",
    27017: "MongoDB",
}

_THREADS = {}
_LOCK = threading.Lock()


def check_port(host, port, timeout=2.0):
    """Check if a single TCP port is open on a host.
    
    Args:
        host: Target hostname or IP.
        port: Port number 1-65535.
        timeout: Connection timeout in seconds.
    
    Returns:
        True if port is open, False otherwise.
    """
    if not (1 <= port <= 65535):
        raise ValueError("Port must be between 1 and 65535")
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((host, port))
        return result == 0
    finally:
        sock.close()


def service_name(port):
    """Look up common service name for a port number.
    
    Args:
        port: Port number.
    
    Returns:
        Service name string, or 'Unknown' if not found.
    """
    return _SERVICE_MAP.get(port, "Unknown")


def _scan_worker(host, port, timeout, results_list):
    """Thread worker for scan_range."""
    open_port = check_port(host, port, timeout)
    if open_port:
        with _LOCK:
            results_list.append((port, service_name(port)))


def scan_range(host, start_port, end_port, timeout=1.0, max_threads=50):
    """Scan a range of TCP ports on a host using multithreading.
    
    Args:
        host: Target hostname or IP.
        start_port: First port (inclusive).
        end_port: Last port (inclusive).
        timeout: Per-port timeout.
        max_threads: Max concurrent threads.
    
    Returns:
        List of (port, service) tuples for open ports.
    """
    results = []
    threads = []
    port_range = range(start_port, end_port + 1)
    for port in port_range:
        t = threading.Thread(target=_scan_worker, args=(host, port, timeout, results))
        threads.append(t)
        t.start()
        if len(threads) >= max_threads:
            for t2 in threads:
                t2.join()
            threads = []
    for t in threads:
        t.join()
    return sorted(results, key=lambda x: x[0])


def common_ports(host, timeout=1.0):
    """Scan most common service ports on a host.
    
    Args:
        host: Target hostname or IP.
        timeout: Per-port timeout.
    
    Returns:
        List of (port, service) tuples for open ports.
    """
    ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 993, 995,
             1433, 1521, 2049, 3306, 3389, 5432, 5900, 5901,
             5985, 5986, 6379, 8080, 8443, 27017]
    return scan_range(host, min(ports), max(ports), timeout)

