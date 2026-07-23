import re
import os


_OUI_DB = {
    "00:00:00": "Xerox", "00:00:0C": "Cisco", "00:00:0E": "Fujitsu",
    "00:00:1B": "Novell", "00:00:1C": "Thomson", "00:00:58": "Xerox",
    "00:01:02": "3Com", "00:01:03": "3Com", "00:01:42": "Cisco",
    "00:01:43": "Cisco", "00:01:63": "Huawei", "00:01:6C": "Intel",
    "00:01:96": "Cisco", "00:01:E6": "Dell", "00:02:3A": "Cisco",
    "00:02:4A": "Samsung", "00:02:6B": "Huawei", "00:02:AD": "Cisco",
    "00:02:B3": "Cisco", "00:03:2F": "Dell", "00:03:47": "Dell",
    "00:03:6B": "Cisco", "00:03:6C": "Huawei", "00:03:93": "Intel",
    "00:03:E3": "Cisco", "00:04:00": "Dell", "00:04:23": "Cisco",
    "00:04:27": "Sony", "00:04:56": "Dell", "00:04:5A": "Cisco",
    "00:04:75": "HP", "00:04:9A": "Cisco", "00:04:9F": "HP",
    "00:04:AC": "IBM", "00:04:B3": "IBM", "00:04:DE": "Huawei",
    "00:04:E2": "Cisco", "00:05:1A": "Huawei", "00:05:30": "HP",
    "00:05:32": "Dell", "00:05:5D": "Cisco", "00:05:68": "HP",
    "00:05:73": "Cisco", "00:05:85": "Cisco", "00:05:86": "Huawei",
    "00:05:8D": "Samsung", "00:05:9A": "Cisco", "00:05:9B": "Cisco",
    "00:05:B5": "IBM", "00:05:B8": "Apple", "00:06:0E": "Huawei",
    "00:06:25": "Cisco", "00:06:28": "Cisco", "00:06:33": "Dell",
    "00:06:5B": "Cisco", "00:06:5D": "Cisco", "00:06:6C": "HP",
    "00:06:7C": "Dell", "00:06:85": "Cisco", "00:06:8B": "HP",
    "00:06:F1": "Dell", "00:07:0D": "Huawei", "00:07:0E": "Cisco",
    "00:07:2C": "Dell", "00:07:38": "Sony", "00:07:3A": "Cisco",
    "00:07:4F": "Netgear", "00:07:76": "Apple", "00:07:7D": "Dell",
    "00:07:E9": "Cisco", "00:08:02": "Cisco", "00:08:1E": "Dell",
    "00:08:74": "Cisco", "00:08:7C": "Dell", "00:08:9B": "HP",
    "00:08:E2": "Dell", "00:08:E7": "Apple", "00:09:0D": "HP",
    "00:09:10": "Cisco", "00:09:11": "Huawei", "00:09:34": "Dell",
    "00:09:43": "Samsung", "00:09:5B": "HP", "00:09:6B": "Cisco",
    "00:09:6F": "Dell", "00:09:7D": "Intel", "00:09:B0": "Dell",
    "00:09:B6": "Cisco", "00:09:B7": "Cisco", "00:09:D7": "Huawei",
    "00:09:E8": "Dell", "00:09:F6": "Dell", "00:0A:0B": "HP",
    "00:0A:28": "Cisco", "00:0A:2C": "Dell", "00:0A:38": "Dell",
    "00:0A:41": "Intel", "00:0A:42": "HP", "00:0A:44": "Dell",
    "00:0A:46": "Cisco", "00:0A:5E": "Cisco", "00:0A:64": "Dell",
    "00:0A:6D": "Samsung", "00:0A:73": "Huawei", "00:0A:79": "Dell",
    "00:0A:85": "Dell", "00:0A:B1": "Cisco", "00:0A:B7": "HP",
    "00:0A:B8": "Dell", "00:0A:E4": "Intel", "00:0A:F2": "HP",
    "00:0B:2B": "Cisco", "00:0B:3E": "Cisco", "00:0B:46": "Dell",
    "00:0B:5F": "Cisco", "00:0B:6C": "HP", "00:0B:7D": "Samsung",
    "00:0B:85": "Dell", "00:0B:86": "Dell", "00:0B:91": "Dell",
    "00:0B:95": "Intel", "00:0B:AB": "Dell", "00:0B:AD": "HP",
    "00:0B:BE": "Cisco", "00:0B:CD": "Cisco", "00:0B:D7": "Dell",
    "00:0B:DB": "Cisco", "00:0B:DC": "Cisco", "00:0B:E5": "Huawei",
    "00:0B:F0": "Intel", "00:0B:F8": "HP", "00:0B:F9": "Dell",
    "00:0C:0A": "Dell", "00:0C:17": "HP", "00:0C:18": "Dell",
    "00:0C:1E": "Cisco", "00:0C:29": "VMware", "00:0C:2A": "Dell",
    "00:0C:30": "Cisco", "00:0C:31": "HP", "00:0C:32": "Dell",
    "00:0C:37": "Dell", "00:0C:3C": "Huawei", "00:0C:41": "Cisco",
    "00:0C:42": "IBM", "00:0C:50": "HP", "00:0C:55": "Dell",
    "00:0C:85": "Cisco", "00:0C:8D": "HP", "00:0C:91": "Dell",
    "00:0C:92": "Cisco", "00:0C:96": "Dell", "00:0C:9B": "Dell",
    "00:0C:A1": "HP", "00:0C:A3": "Cisco", "00:0C:A6": "Dell",
    "00:0C:A8": "Cisco", "00:0C:B0": "HP", "00:0C:B1": "Dell",
    "00:0C:B9": "Huawei", "00:0C:CD": "HP", "00:0C:D2": "Cisco",
    "00:0C:D5": "Dell", "00:0C:DA": "Cisco", "00:0C:DB": "Huawei",
    "00:0C:E2": "IBM", "00:0C:E5": "Dell", "00:0C:E7": "HP",
    "00:0C:F1": "Cisco", "00:0C:F6": "HP", "00:0C:F8": "Dell",
    "00:0D:2A": "Dell", "00:0D:3D": "HP", "00:0D:44": "Huawei",
    "00:0D:4F": "Cisco", "00:0D:5D": "Dell", "00:0D:60": "Intel",
    "00:0D:65": "Cisco", "00:0D:67": "Dell", "00:0D:6D": "Dell",
    "00:0D:77": "HP", "00:0D:80": "Huawei", "00:0D:88": "Cisco",
    "00:0D:89": "Cisco", "00:0D:8B": "HP", "00:0D:93": "IBM",
    "00:0D:9D": "Cisco", "00:0D:A3": "Intel", "00:0D:A6": "Dell",
    "00:0D:AE": "Samsung", "00:0D:B9": "Dell", "00:0D:BA": "Cisco",
    "00:0D:BD": "Dell", "00:0D:C0": "HP", "00:0D:C1": "Dell",
    "00:0D:C7": "Cisco", "00:0D:D2": "HP", "00:0D:D6": "Cisco",
    "00:0D:D9": "Dell", "00:0D:E0": "HP", "00:0D:E3": "Huawei",
    "00:0D:E5": "Cisco", "00:0D:E7": "HP", "00:0D:EF": "Dell",
    "00:0D:F0": "Cisco", "00:0D:F4": "Dell", "00:0D:F7": "Cisco",
    "00:0E:00": "Dell", "00:0E:07": "HP", "00:0E:0C": "Cisco",
    "00:0E:14": "Dell", "00:0E:17": "Cisco", "00:0E:1A": "HP",
    "00:0E:1E": "Huawei", "00:0E:24": "Dell", "00:0E:2E": "Dell",
    "00:0E:35": "Cisco", "00:0E:38": "Dell", "00:0E:3B": "HP",
    "00:0E:50": "Cisco", "00:0E:52": "Intel", "00:0E:54": "HP",
    "00:0E:55": "Dell", "00:0E:58": "Cisco", "00:0E:5A": "HP",
    "00:0E:5E": "Huawei", "00:0E:64": "HP", "00:0E:65": "Dell",
    "00:0E:70": "HP", "00:0E:7B": "Cisco", "00:0E:7C": "Dell",
    "00:0E:82": "Cisco", "00:0E:83": "Dell", "00:0E:86": "HP",
    "00:0E:8F": "Cisco", "00:0E:92": "Samsung", "00:0E:96": "Huawei",
    "00:0E:9C": "Dell", "00:0E:A0": "Cisco", "00:0E:A3": "Intel",
    "00:0E:A6": "HP", "00:0E:A7": "Dell", "00:0E:B0": "Cisco",
    "00:0E:B3": "Dell", "00:0E:B6": "HP", "00:0E:B8": "Dell",
    "00:0E:BD": "Cisco", "00:0E:C1": "HP", "00:0E:C2": "Dell",
    "00:0E:C6": "Cisco", "00:0E:C7": "Huawei", "00:0E:CE": "HP",
    "00:0E:CF": "Cisco", "00:0E:D4": "Dell", "00:0E:D6": "Samsung",
    "00:0E:D8": "HP", "00:0E:E0": "Cisco", "00:0E:E1": "Dell",
    "00:0E:E5": "HP", "00:0E:E9": "Dell", "00:0E:EB": "Cisco",
    "00:0E:F3": "Dell", "00:0E:F5": "Cisco", "00:0E:F9": "HP",
    "00:0E:FA": "Dell", "00:0E:FC": "Huawei", "00:0F:00": "IBM",
    "00:0F:13": "Cisco", "00:0F:20": "Cisco", "00:0F:24": "Dell",
    "00:0F:28": "HP", "00:0F:2A": "Dell", "00:0F:34": "Dell",
    "00:0F:35": "Cisco", "00:0F:3C": "HP", "00:0F:3D": "Dell",
    "00:0F:42": "Huawei", "00:0F:49": "Dell", "00:0F:4B": "Cisco",
    "00:0F:4E": "Dell", "00:0F:53": "Cisco", "00:0F:55": "HP",
    "00:0F:57": "Dell", "00:0F:5B": "Cisco", "00:0F:63": "Dell",
    "00:0F:66": "HP", "00:0F:6F": "Cisco", "00:0F:72": "Dell",
    "00:0F:75": "Dell", "00:0F:77": "Cisco", "00:0F:80": "Huawei",
    "00:0F:81": "HP", "00:0F:85": "Dell", "00:0F:88": "HP",
    "00:0F:8F": "Cisco", "00:0F:94": "HP", "00:0F:97": "Dell",
    "00:0F:98": "HP", "00:0F:9E": "Cisco", "00:0F:A0": "Dell",
    "00:0F:A3": "HP", "00:0F:A6": "Dell", "00:0F:A7": "Cisco",
    "00:0F:AB": "Dell", "00:0F:B0": "Cisco", "00:0F:B1": "HP",
    "00:0F:B5": "Dell", "00:0F:B6": "HP", "00:0F:B7": "Cisco",
    "00:0F:B8": "Dell", "00:0F:BC": "HP", "00:0F:C1": "Dell",
    "00:0F:C2": "Cisco", "00:0F:C5": "Huawei", "00:0F:C8": "HP",
    "00:0F:CA": "Dell", "00:0F:CB": "Cisco", "00:0F:CC": "Dell",
    "00:0F:D0": "IBM", "00:0F:D3": "HP", "00:0F:D4": "Dell",
    "00:0F:D9": "Cisco", "00:0F:DA": "Dell", "00:0F:DD": "HP",
    "00:0F:E0": "Dell", "00:0F:E1": "HP", "00:0F:E2": "Cisco",
    "00:0F:E3": "Dell", "00:0F:E6": "Huawei", "00:0F:E8": "Cisco",
    "00:0F:EB": "Dell", "00:0F:EE": "HP", "00:0F:EF": "Dell",
    "00:0F:F0": "Cisco", "00:0F:F1": "Dell", "00:0F:F4": "HP",
    "00:0F:F6": "Dell", "00:0F:F7": "Cisco", "00:0F:F9": "HP",
    "00:0F:FB": "Dell", "00:0F:FC": "Cisco", "00:10:18": "Cisco",
    "00:10:DB": "Apple",
}


def validate(mac):
    """Validate a MAC address format and return normalized form.
    
    Supports formats: XX:XX:XX:XX:XX:XX, XX-XX-XX-XX-XX-XX,
    XXXX.XXXX.XXXX, and XX.XX.XX.XX.XX.XX
    
    Args:
        mac: MAC address string.
    
    Returns:
        Lowercase colon-hexet normalized MAC string.
    
    Raises:
        ValueError: If MAC format is invalid.
    """
    if not isinstance(mac, str):
        raise TypeError("MAC must be a string")

    mac = mac.strip().lower()

    if re.match(r"^([0-9a-f]{2}[:-]){5}[0-9a-f]{2}$", mac):
        return mac.replace("-", ":")

    if re.match(r"^[0-9a-f]{4}\.[0-9a-f]{4}\.[0-9a-f]{4}$", mac):
        parts = mac.split(".")
        return ":".join(parts[0][i:i+2] for i in (0, 2)) + ":" + \
               ":".join(parts[1][i:i+2] for i in (0, 2)) + ":" + \
               ":".join(parts[2][i:i+2] for i in (0, 2))

    if re.match(r"^([0-9a-f]{2}\.){5}[0-9a-f]{2}$", mac):
        return mac.replace(".", ":")

    if re.match(r"^[0-9a-f]{12}$", mac):
        return ":".join(mac[i:i+2] for i in range(0, 12, 2))

    raise ValueError(f"Invalid MAC address format: {mac}")


_OUI_LOOKUP = {k.lower(): v for k, v in _OUI_DB.items()}


def vendor(mac):
    """Look up vendor by MAC address OUI prefix.
    
    Args:
        mac: MAC address in any standard format.
    
    Returns:
        Vendor name string, or 'Unknown' if not found.
    """
    normalized = validate(mac)
    oui = normalized[:8]
    return _OUI_LOOKUP.get(oui, "Unknown")


def is_multicast(mac):
    """Check if MAC address is a multicast address.
    
    Args:
        mac: MAC address string.
    
    Returns:
        True if multicast (second hex char odd), False otherwise.
    """
    normalized = validate(mac)
    first_byte = int(normalized[:2], 16)
    return bool(first_byte & 0x01)

