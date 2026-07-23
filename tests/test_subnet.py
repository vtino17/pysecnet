import pytest
from pysecnet.subnet import (
    cidr_to_mask,
    mask_to_cidr,
    network_address,
    broadcast_address,
    usable_hosts,
    subnet_info,
)


class TestCidrToMask:
    def test_class_c_prefix(self):
        assert cidr_to_mask(24) == "255.255.255.0"

    def test_class_b_prefix(self):
        assert cidr_to_mask(16) == "255.255.0.0"

    def test_class_a_prefix(self):
        assert cidr_to_mask(8) == "255.0.0.0"

    def test_slash_32(self):
        assert cidr_to_mask(32) == "255.255.255.255"

    def test_slash_0(self):
        assert cidr_to_mask(0) == "0.0.0.0"

    def test_custom_prefix(self):
        assert cidr_to_mask(28) == "255.255.255.240"

    def test_invalid_negative(self):
        with pytest.raises(ValueError):
            cidr_to_mask(-1)

    def test_invalid_too_high(self):
        with pytest.raises(ValueError):
            cidr_to_mask(33)

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            cidr_to_mask("24")


class TestMaskToCidr:
    def test_slash_24(self):
        assert mask_to_cidr("255.255.255.0") == 24

    def test_slash_8(self):
        assert mask_to_cidr("255.0.0.0") == 8

    def test_slash_28(self):
        assert mask_to_cidr("255.255.255.240") == 28

    def test_slash_32(self):
        assert mask_to_cidr("255.255.255.255") == 32

    def test_invalid_format(self):
        with pytest.raises(ValueError):
            mask_to_cidr("invalid")


class TestNetworkAddress:
    def test_network_24(self):
        assert network_address("192.168.1.100", 24) == "192.168.1.0"

    def test_network_28(self):
        assert network_address("192.168.1.100", 28) == "192.168.1.96"


class TestBroadcastAddress:
    def test_broadcast_24(self):
        assert broadcast_address("192.168.1.100", 24) == "192.168.1.255"

    def test_broadcast_28(self):
        assert broadcast_address("192.168.1.100", 28) == "192.168.1.111"


class TestUsableHosts:
    def test_usable_hosts_count_24(self):
        hosts = usable_hosts("192.168.1.0", 24)
        assert len(hosts) == 254

    def test_usable_hosts_first_last(self):
        hosts = usable_hosts("192.168.1.0", 24)
        assert hosts[0] == "192.168.1.1"
        assert hosts[-1] == "192.168.1.254"

    def test_usable_hosts_30(self):
        hosts = usable_hosts("10.0.0.0", 30)
        assert len(hosts) == 2

    def test_usable_hosts_31(self):
        hosts = usable_hosts("10.0.0.0", 31)
        assert len(hosts) == 2

    def test_usable_hosts_32(self):
        hosts = usable_hosts("10.0.0.1", 32)
        assert hosts == ["10.0.0.1"]


class TestSubnetInfo:
    def test_full_info(self):
        info = subnet_info("192.168.1.100", 24)
        assert info["network"] == "192.168.1.0"
        assert info["broadcast"] == "192.168.1.255"
        assert info["mask"] == "255.255.255.0"
        assert info["prefix"] == 24
        assert info["usable_count"] == 254

