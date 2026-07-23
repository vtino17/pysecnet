import pytest
from pysecnet.mac import validate, vendor, is_multicast


class TestValidate:
    def test_colon_format(self):
        assert validate("00:11:22:AA:BB:CC") == "00:11:22:aa:bb:cc"

    def test_dash_format(self):
        assert validate("00-11-22-AA-BB-CC") == "00:11:22:aa:bb:cc"

    def test_dot_format(self):
        assert validate("0011.2233.4455") == "00:11:22:33:44:55"

    def test_plain_hex(self):
        assert validate("001122AABBCC") == "00:11:22:aa:bb:cc"

    def test_invalid_length(self):
        with pytest.raises(ValueError):
            validate("00:11:22:AA:BB")

    def test_invalid_chars(self):
        with pytest.raises(ValueError):
            validate("GG:11:22:AA:BB:CC")


class TestVendor:
    def test_cisco(self):
        assert vendor("00:00:0C:11:22:33") == "Cisco"

    def test_vmware(self):
        assert vendor("00:0C:29:AA:BB:CC") == "VMware"

    def test_apple(self):
        assert vendor("00:10:DB:AA:BB:CC") == "Apple"

    def test_unknown(self):
        assert vendor("12:34:56:78:9A:BC") == "Unknown"


class TestIsMulticast:
    def test_unicast(self):
        assert is_multicast("00:11:22:33:44:55") is False

    def test_multicast(self):
        assert is_multicast("01:00:5E:00:00:01") is True

    def test_broadcast(self):
        assert is_multicast("FF:FF:FF:FF:FF:FF") is True

