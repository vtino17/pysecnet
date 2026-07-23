import socket
import ssl
import re


def get_headers(url, timeout=5):
    """Fetch HTTP response headers for a URL.
    
    Args:
        url: Full URL (http:// or https://).
        timeout: Socket timeout in seconds.
    
    Returns:
        Dict of response headers, or dict with 'error' key on failure.
    """
    parsed = _parse_url(url)
    if "error" in parsed:
        return parsed

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)

    try:
        if parsed["scheme"] == "https":
            context = ssl.create_default_context()
            sock = context.wrap_socket(sock, server_hostname=parsed["host"])

        sock.connect((parsed["host"], parsed["port"]))
        path = parsed["path"] if parsed["path"] else "/"
        request = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {parsed['host']}\r\n"
            f"Connection: close\r\n"
            f"User-Agent: pysecnet/1.0\r\n"
            f"\r\n"
        )
        sock.sendall(request.encode())

        response = b""
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            response += chunk
            if b"\r\n\r\n" in response:
                break

        header_part = response.split(b"\r\n\r\n")[0].decode("utf-8", errors="replace")
        lines = header_part.split("\r\n")
        headers = {}
        status_line = lines[0] if lines else ""
        if status_line:
            m = re.match(r"HTTP/[\d.]+ (\d+)", status_line)
            if m:
                headers["status_code"] = int(m.group(1))

        for line in lines[1:]:
            if ":" in line:
                key, val = line.split(":", 1)
                headers[key.strip().lower()] = val.strip()

        return headers

    except Exception as e:
        return {"error": str(e)}
    finally:
        sock.close()


def status_code(url, timeout=5):
    """Get HTTP status code for a URL.
    
    Args:
        url: Full URL.
        timeout: Socket timeout.
    
    Returns:
        Integer status code, or None on failure.
    """
    headers = get_headers(url, timeout)
    return headers.get("status_code")


def ssl_info(hostname, port=443, timeout=5):
    """Retrieve SSL/TLS certificate information for a host.
    
    Args:
        hostname: Server hostname.
        port: Port number (default 443).
        timeout: Socket timeout.
    
    Returns:
        Dict with cert subject, issuer, expiry, or dict with 'error' key.
    """
    context = ssl.create_default_context()
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        wrapped = context.wrap_socket(sock, server_hostname=hostname)
        wrapped.connect((hostname, port))
        cert = wrapped.getpeercert()
        if not cert:
            return {"error": "No certificate returned"}

        subject = dict(x[0] for x in cert.get("subject", []))
        issuer = dict(x[0] for x in cert.get("issuer", []))
        not_before = cert.get("notBefore", "")
        not_after = cert.get("notAfter", "")
        sans = []
        for ext in cert.get("subjectAltName", ()):
            sans.append(ext[1])

        return {
            "subject": subject.get("commonName", ""),
            "organization": subject.get("organizationName", ""),
            "issuer": issuer.get("commonName", ""),
            "not_before": not_before,
            "not_after": not_after,
            "sans": sans,
            "serial": hex(cert.get("serialNumber", 0)),
            "version": cert.get("version", 0),
        }
    except Exception as e:
        return {"error": str(e)}
    finally:
        sock.close()


def _parse_url(url):
    """Parse a URL into components."""
    if not url.startswith(("http://", "https://")):
        return {"error": "URL must start with http:// or https://"}

    if url.startswith("https://"):
        scheme = "https"
        default_port = 443
    else:
        scheme = "http"
        default_port = 80

    rest = url.split("://", 1)[1]

    path = ""
    if "/" in rest:
        host_part, path = rest.split("/", 1)
        path = "/" + path
    else:
        host_part = rest

    port = default_port
    if ":" in host_part:
        host, port_str = host_part.split(":", 1)
        port = int(port_str)
    else:
        host = host_part

    return {"scheme": scheme, "host": host, "port": port, "path": path}

