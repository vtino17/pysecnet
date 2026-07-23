import pytest
from pysecnet.port import check_port, service_name, scan_range, common_ports


class TestServiceName:
    def test_http(self):
        assert service_name(80) == "HTTP"

    def test_https(self):
        assert service_name(443) == "HTTPS"

    def test_ssh(self):
        assert service_name(22) == "SSH"

    def test_unknown(self):
        assert service_name(99999) == "Unknown"


class TestCheckPort:
    def test_invalid_port_low(self):
        with pytest.raises(ValueError):
            check_port("localhost", 0)

    def test_invalid_port_high(self):
        with pytest.raises(ValueError):
            check_port("localhost", 65536)

    def test_valid_port_range(self):
        result = check_port("127.0.0.1", 1)
        assert isinstance(result, bool)

