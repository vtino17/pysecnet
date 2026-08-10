from pysecnet.http import _parse_url


def test_parse_url_preserves_query_in_request_target():
    parsed = _parse_url("https://example.com/search?q=network")
    assert parsed["path"] == "/search?q=network"
    assert parsed["port"] == 443


def test_parse_url_supports_bracketed_ipv6_authority():
    parsed = _parse_url("http://[2001:db8::1]:8080/status")
    assert parsed["host"] == "2001:db8::1"
    assert parsed["authority"] == "[2001:db8::1]:8080"
    assert parsed["port"] == 8080


def test_parse_url_rejects_invalid_port_without_raising():
    parsed = _parse_url("https://example.com:not-a-port/")
    assert "error" in parsed


def test_parse_url_rejects_credentials_and_request_injection():
    assert "error" in _parse_url("https://user:secret@example.com/")
    assert "error" in _parse_url("https://example.com/ok\r\nX-Injected: yes")
