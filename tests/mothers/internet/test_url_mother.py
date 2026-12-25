from ipaddress import ip_address
from re import escape
from urllib.parse import urlsplit

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet.uri import UrlValueObject

from object_mother_pattern.mothers.internet import UrlMother


@mark.unit_testing
def test_url_mother_create_method_happy_path() -> None:
    value = UrlMother.create()
    parts = urlsplit(url=value)

    assert type(value) is str
    assert UrlValueObject(value=value).scheme
    assert parts.path.count('/') == 2
    assert '&' in parts.query
    assert len(parts.fragment) >= 3


@mark.unit_testing
def test_url_mother_create_method_value() -> None:
    value = UrlMother.create()

    assert UrlMother.create(value=value) == value


@mark.unit_testing
def test_url_mother_create_method_invalid_value_type() -> None:
    value = UrlMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UrlMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),
    ):
        UrlMother.create(value=value)


@mark.unit_testing
def test_url_mother_create_method_invalid_value_format() -> None:
    value = UrlMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UrlMother value <<<{value}>>> is not a valid url.'),
    ):
        UrlMother.create(value=value)


@mark.unit_testing
def test_url_mother_create_method_with_domain_host_type() -> None:
    value = UrlMother.create(host_type='domain')
    host = urlsplit(url=value).netloc

    assert UrlValueObject(value=value).scheme
    assert '.' in host
    assert ':' not in host


@mark.unit_testing
def test_url_mother_create_method_with_ip_host_type() -> None:
    value = UrlMother.create(host_type='ip')
    host = urlsplit(url=value).hostname

    assert UrlValueObject(value=value).scheme
    assert host is not None
    assert ip_address(address=host).version in (4, 6)


@mark.unit_testing
def test_url_mother_create_method_with_ipv4_host_type() -> None:
    value = UrlMother.create(host_type='ipv4')
    host = urlsplit(url=value).netloc

    assert UrlValueObject(value=value).scheme
    assert ip_address(address=host).version == 4


@mark.unit_testing
def test_url_mother_create_method_with_ipv6_host_type() -> None:
    value = UrlMother.create(host_type='ipv6')
    parts = urlsplit(url=value)

    assert UrlValueObject(value=value).scheme
    assert parts.hostname is not None
    assert ip_address(address=parts.hostname).version == 6
    assert parts.netloc == f'[{parts.hostname}]'


@mark.unit_testing
def test_url_mother_create_method_invalid_host_type_type() -> None:
    host_type = UrlMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UrlMother host_type <<<{host_type}>>> must be a string. Got <<<{type(host_type).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UrlMother.create(host_type=host_type)


@mark.unit_testing
def test_url_mother_create_method_invalid_host_type_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern="UrlMother host_type <<<hostname>>> must be one of <<<['domain', 'ip', 'ipv4', 'ipv6']>>>."),  # noqa: E501
    ):  # fmt: skip
        UrlMother.create(host_type='hostname')


@mark.unit_testing
def test_url_mother_with_scheme_method() -> None:
    value = UrlMother.with_scheme(scheme='git+ssh')
    parts = urlsplit(url=value)

    assert parts.scheme == 'git+ssh'
    assert UrlValueObject(value=value).scheme == 'git+ssh'
    assert parts.query
    assert parts.fragment


@mark.unit_testing
def test_url_mother_with_scheme_method_invalid_type() -> None:
    scheme = UrlMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UrlMother scheme <<<{scheme}>>> must be a string. Got <<<{type(scheme).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UrlMother.with_scheme(scheme=scheme)


@mark.unit_testing
def test_url_mother_with_scheme_method_invalid_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='UrlMother scheme <<<1http>>> must start with a letter and contain only letters, digits, +, -, or .'),  # noqa: E501
    ):  # fmt: skip
        UrlMother.with_scheme(scheme='1http')


@mark.unit_testing
def test_url_mother_with_domain_method() -> None:
    value = UrlMother.with_domain()
    host = urlsplit(url=value).netloc

    assert UrlValueObject(value=value).scheme
    assert '.' in host
    assert ':' not in host


@mark.unit_testing
def test_url_mother_with_ipv4_address_method() -> None:
    value = UrlMother.with_ipv4_address()
    host = urlsplit(url=value).netloc

    assert UrlValueObject(value=value).scheme
    assert host.count('.') == 3
    assert ':' not in host


@mark.unit_testing
def test_url_mother_with_ipv6_address_method() -> None:
    value = UrlMother.with_ipv6_address()
    host = urlsplit(url=value).netloc

    assert UrlValueObject(value=value).scheme
    assert ':' in host


@mark.unit_testing
def test_url_mother_with_query_method() -> None:
    value = UrlMother.with_query()
    url = UrlValueObject(value=value)

    assert url.query is not None
    assert '&' in url.query


@mark.unit_testing
def test_url_mother_with_fragment_method() -> None:
    value = UrlMother.with_fragment()
    url = UrlValueObject(value=value)

    assert url.fragment is not None
    assert len(url.fragment) >= 3


@mark.unit_testing
def test_url_mother_with_query_and_fragment_method() -> None:
    value = UrlMother.with_query_and_fragment()
    url = UrlValueObject(value=value)

    assert url.query is not None
    assert url.fragment is not None


@mark.unit_testing
def test_url_mother_invalid_type_method() -> None:
    assert type(UrlMother.invalid_type()) is not str


@mark.unit_testing
def test_url_mother_invalid_value_method() -> None:
    value = UrlMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
