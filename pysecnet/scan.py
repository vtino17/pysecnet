import socket
import concurrent.futures
import ipaddress


def scan_port(host, port, timeout=2):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        sock.connect((host, port))
        sock.close()
        return (port, True)
    except (socket.timeout, ConnectionRefusedError, OSError):
        return (port, False)
    finally:
        sock.close()


def scan_ports(host, ports, timeout=2, max_workers=100):
    results = {"host": host, "open": [], "closed": [], "filtered": []}
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(scan_port, host, p, timeout): p for p in ports}
        for future in concurrent.futures.as_completed(futures):
            port, is_open = future.result()
            if is_open:
                results["open"].append(port)
            else:
                results["closed"].append(port)
    results["open"] = sorted(results["open"])
    return results


def scan_common(host, timeout=2):
    common = [21, 22, 23, 25, 53, 80, 110, 111, 135, 139, 143, 443, 445,
              993, 995, 1433, 1521, 2049, 3306, 3389, 5432, 5900, 6379, 8080, 8443, 27017]
    return scan_ports(host, common, timeout)


def scan_range(host, start, end, timeout=2, workers=200):
    return scan_ports(host, range(start, end + 1), timeout, workers)
