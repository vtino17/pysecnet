import subprocess
import platform
import re
import os


def ping(host, count=4, timeout=3):
    """Ping a host and return result dictionary.
    
    Cross-platform: Windows uses ping -n, Linux/macOS uses ping -c.
    
    Args:
        host: Hostname or IP address.
        count: Number of ping packets.
        timeout: Timeout per attempt in seconds.
    
    Returns:
        Dict with keys: alive (bool), output (str), avg_rtt (float or None),
        packet_loss (float), packets_sent (int), packets_received (int).
    """
    system = platform.system().lower()
    if system == "windows":
        cmd = ["ping", "-n", str(count), "-w", str(timeout * 1000), host]
    else:
        cmd = ["ping", "-c", str(count), "-W", str(timeout), host]
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=count * timeout + 5,
            creationflags=subprocess.CREATE_NO_WINDOW if system == "windows" else 0
        )
    except subprocess.TimeoutExpired:
        return {
            "alive": False,
            "output": "Ping timed out",
            "avg_rtt": None,
            "packet_loss": 100.0,
            "packets_sent": count,
            "packets_received": 0,
        }

    output = result.stdout + result.stderr
    packet_loss = 100.0
    packets_sent = count
    packets_received = 0
    avg_rtt = None

    if system == "windows":
        m = re.search(r"(\d+)% loss", output)
        if m:
            packet_loss = float(m.group(1))
        m = re.search(r"Minimum = \d+ms, Maximum = \d+ms, Average = (\d+)ms", output)
        if m:
            avg_rtt = float(m.group(1))
        m = re.search(r"Packets: Sent = (\d+), Received = (\d+)", output)
        if m:
            packets_sent = int(m.group(1))
            packets_received = int(m.group(2))
    else:
        m = re.search(r"(\d+)% packet loss", output)
        if m:
            packet_loss = float(m.group(1))
        m = re.search(r"rtt min/avg/max.*? = [\d.]+/([\d.]+)/", output)
        if m:
            avg_rtt = float(m.group(1))
        m = re.search(r"(\d+) packets transmitted, (\d+) (received|packets received)", output)
        if m:
            packets_sent = int(m.group(1))
            packets_received = int(m.group(2))

    return {
        "alive": packet_loss < 100,
        "output": output.strip(),
        "avg_rtt": avg_rtt,
        "packet_loss": packet_loss,
        "packets_sent": packets_sent,
        "packets_received": packets_received,
    }


def ping_ok(host, count=2, timeout=2):
    """Quick check if a host responds to ping.
    
    Args:
        host: Hostname or IP.
        count: Number of pings.
        timeout: Timeout per attempt.
    
    Returns:
        True if host responds, False otherwise.
    """
    result = ping(host, count, timeout)
    return result["alive"]

