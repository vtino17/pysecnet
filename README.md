# pysecnet

[![PyPI](https://img.shields.io/pypi/v/pysecnet?style=flat-square&logo=pypi)](https://pypi.org/project/pysecnet/)
[![Python](https://img.shields.io/pypi/pyversions/pysecnet?style=flat-square)](https://pypi.org/project/pysecnet/)
[![License](https://img.shields.io/pypi/l/pysecnet?style=flat-square)](LICENSE)
[![Downloads](https://img.shields.io/pypi/dm/pysecnet?style=flat-square)](https://pypi.org/project/pysecnet/)
[![CI](https://img.shields.io/github/actions/workflow/status/vtino17/pysecnet/ci.yml?style=flat-square&label=CI)](https://github.com/vtino17/pysecnet/actions)

## Install

```bash
pip install pysecnet
```

Lightweight Python networking toolkit. Zero dependencies. Standard library only.

## Installation

```bash
pip install pysecnet
```

## Modules

### subnet - Subnet Calculations
```python
from pysecnet.subnet import cidr_to_mask, mask_to_cidr, subnet_info

cidr_to_mask(24)          # '255.255.255.0'
mask_to_cidr("255.255.255.0")  # 24
subnet_info("192.168.1.100", 24)
# {'network': '192.168.1.0', 'broadcast': '192.168.1.255',
#  'mask': '255.255.255.0', 'prefix': 24, 'usable_count': 254, ...}
```

### port - Port Scanning
```python
from pysecnet.port import check_port, service_name, scan_range

check_port("example.com", 80)       # True if open
service_name(443)                   # 'HTTPS'
scan_range("192.168.1.1", 1, 1024)  # [(port, service), ...]
```

### dns - DNS Lookups
```python
from pysecnet.dns import resolve_a, reverse_lookup, resolve

resolve_a("example.com")        # ['93.184.216.34']
reverse_lookup("8.8.8.8")       # 'dns.google'
resolve("example.com")          # '93.184.216.34'
```

### ping - ICMP Ping
```python
from pysecnet.ping import ping, ping_ok

result = ping("8.8.8.8")
# {'alive': True, 'avg_rtt': 12.5, 'packet_loss': 0.0, ...}

ping_ok("8.8.8.8")  # True
```

### mac - MAC Address Utilities
```python
from pysecnet.mac import validate, vendor, is_multicast

validate("00:11:22:aa:bb:cc")       # '00:11:22:aa:bb:cc'
vendor("00:0C:29:AA:BB:CC")         # 'VMware'
is_multicast("01:00:5E:00:00:01")   # True
```

### http - HTTP/SSL Utilities
```python
from pysecnet.http import get_headers, status_code, ssl_info

get_headers("https://example.com")  # {'status_code': 200, 'server': '...', ...}
status_code("https://example.com")  # 200
ssl_info("example.com")             # {'subject': '...', 'issuer': '...', ...}
```

### utils - Validation Utilities
```python
from pysecnet.utils import validate_ip, parse_cidr, is_private_ip

validate_ip("192.168.1.1")       # True
parse_cidr("10.0.0.0/24")        # ('10.0.0.0', 24)
is_private_ip("10.0.0.1")        # True
```

## License

MIT

