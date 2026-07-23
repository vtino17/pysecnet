import socket
import time
import struct


def _tcp_speed_test(host, port, duration=5):
    start = time.time()
    total = 0
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(10)
    try:
        sock.connect((host, port))
        while time.time() - start < duration:
            try:
                data = sock.recv(65536)
                if not data:
                    break
                total += len(data)
            except socket.timeout:
                break
    except (socket.timeout, ConnectionRefusedError, OSError):
        return {"error": "connection failed", "host": host, "port": port}
    finally:
        sock.close()

    elapsed = time.time() - start
    bits = total * 8
    bps = bits / elapsed if elapsed > 0 else 0
    return {"host": host, "port": port, "bytes": total, "duration": round(elapsed, 2), "bps": round(bps, 2), "mbps": round(bps / 1000000, 2), "kbps": round(bps / 1000, 2)}


def ping(host, count=4, timeout=3):
    import subprocess, platform, re
    param = "-n" if platform.system().lower() == "windows" else "-c"
    try:
        output = subprocess.run(["ping", param, str(count), host], capture_output=True, text=True, timeout=timeout * count).stdout
    except subprocess.TimeoutExpired:
        return {"host": host, "alive": False, "error": "timeout"}

    loss_match = re.search(r"(\d+)% loss", output) or re.search(r"Lost = (\d+)", output)
    time_match = re.search(r"Average = (\d+)ms", output) or re.search(r"avg[=/](\d+\.?\d*)", output)

    loss = int(loss_match.group(1)) if loss_match else None
    avg_rtt = float(time_match.group(1)) if time_match else None
    return {"host": host, "alive": loss is not None and loss < 100, "packet_loss": loss, "avg_rtt_ms": avg_rtt}
