import socket
import struct
import time


def traceroute(destination, max_hops=30, timeout=3):
    results = []
    try:
        dest_ip = socket.gethostbyname(destination)
    except socket.gaierror:
        return [{"error": f"Cannot resolve {destination}"}]

    dest_port = 33434
    for ttl in range(1, max_hops + 1):
        recv_sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
        recv_sock.settimeout(timeout)
        send_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
        send_sock.setsockopt(socket.IPPROTO_IP, socket.IP_TTL, struct.pack("I", ttl))

        recv_sock.bind(("", dest_port + ttl))
        send_sock.sendto(b"", (dest_ip, dest_port + ttl))

        start = time.time()
        try:
            data, addr = recv_sock.recvfrom(512)
            elapsed = (time.time() - start) * 1000
            hop_ip = addr[0]
            hop_name = hop_ip
            try:
                hop_name, _, _ = socket.gethostbyaddr(hop_ip)
            except socket.herror:
                pass
            results.append({"hop": ttl, "ip": hop_ip, "hostname": hop_name, "rtt_ms": round(elapsed, 1)})
            if hop_ip == dest_ip:
                send_sock.close()
                recv_sock.close()
                break
        except socket.timeout:
            results.append({"hop": ttl, "ip": "*", "hostname": "*", "rtt_ms": None})
        finally:
            send_sock.close()
            recv_sock.close()

    return results
