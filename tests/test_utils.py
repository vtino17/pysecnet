import pytest
from pysecnet.utils import (
    validate_ip,
    validate_ipv4,
    validate_ipv6,
    validate_hostname,
    parse_cidr,
    is_private_ip,
    is_loopback,
    ip_to_int,
    int_to_ip,
)


class TestValidateIP:
    def test_valid_ipv4(self):
        assert validate_ip("192.168.1.1") is True

    def test_valid_ipv6(self):
        assert validate_ip("2001:db8::1") is True

    def test_invalid_ip(self):
        assert validate_ip("not.an.ip") is False

    def test_empty(self):
        assert validate_ip("") is False


class TestValidateIPv4:
    def test_valid(self):
        assert validate_ipv4("10.0.0.1") is True

    def test_invalid(self):
        assert validate_ipv4("10.0.0.256") is False

    def test_ipv6_as_v4(self):
        assert validate_ipv4("2001:db8::1") is False


class TestValidateIPv6:
    def test_valid(self):
        assert validate_ipv6("2001:db8::1") is True

    def test_invalid(self):
        assert validate_ipv6("not:an:ip") is False

    def test_ipv4_as_v6(self):
        assert validate_ipv6("10.0.0.1") is False


class TestValidateHostname:
    def test_valid(self):
        assert validate_hostname("example.com") is True

    def test_valid_subdomain(self):
        assert validate_hostname("api.staging.example.com") is True

    def test_too_long(self):
        assert validate_hostname("a" * 254) is False

    def test_empty(self):
        assert validate_hostname("") is False


class TestParseCidr:
    def test_parse_24(self):
        ip, prefix = parse_cidr("10.0.0.0/24")
        assert ip == "10.0.0.0"
        assert prefix == 24

    def test_invalid_no_slash(self):
        with pytest.raises(ValueError):
            parse_cidr("10.0.0.0")

    def test_invalid_prefix(self):
        with pytest.raises(ValueError):
            parse_cidr("10.0.0.0/33")


class TestIsPrivateIP:
    def test_private_10(self):
        assert is_private_ip("10.0.0.1") is True

    def test_private_192(self):
        assert is_private_ip("192.168.1.1") is True

    def test_public(self):
        assert is_private_ip("8.8.8.8") is False


class TestIsLoopback:
    def test_loopback(self):
        assert is_loopback("127.0.0.1") is True

    def test_non_loopback(self):
        assert is_loopback("192.168.1.1") is False


class TestIpIntConversion:
    def test_ip_to_int(self):
        assert ip_to_int("192.168.1.1") == 3232235777

    def test_int_to_ip(self):
        assert int_to_ip(3232235777) == "192.168.1.1"

    def test_zero(self):
        assert ip_to_int("0.0.0.0") == 0
        assert int_to_ip(0) == "0.0.0.0"

    def test_max(self):
        assert ip_to_int("255.255.255.255") == 4294967295
        assert int_to_ip(4294967295) == "255.255.255.255"

