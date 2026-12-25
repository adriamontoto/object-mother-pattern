from ipaddress import IPv4Address
from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.internet import Ipv4AddressMother


@mark.unit_testing
def test_ipv4_address_mother_create_method_happy_path() -> None:
    value = Ipv4AddressMother.create()

    IPv4Address(address=value)


@mark.unit_testing
def test_ipv4_address_mother_create_method_value() -> None:
    value = Ipv4AddressMother.create()

    assert Ipv4AddressMother.create(value=value) == value


@mark.unit_testing
def test_ipv4_address_mother_create_method_invalid_value_type() -> None:
    value = Ipv4AddressMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'Ipv4AddressMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        Ipv4AddressMother.create(value=value)


@mark.unit_testing
def test_ipv4_address_mother_create_method_invalid_value_format() -> None:
    value = Ipv4AddressMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=rf'(?:{escape(pattern=f"Expected 4 octets in {value!r}")}|{escape(pattern=f"Ipv4AddressMother value <<<{value}>>> is not a valid IPv4 address.")})',  # noqa: E501
    ):
        Ipv4AddressMother.create(value=value)


@mark.unit_testing
def test_ipv4_address_mother_invalid_type_method() -> None:
    assert type(Ipv4AddressMother.invalid_type()) is not str


@mark.unit_testing
def test_ipv4_address_mother_invalid_value_method() -> None:
    value = Ipv4AddressMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_ipv4_address_mother_public_method() -> None:
    value = Ipv4AddressMother.public()

    ip = IPv4Address(address=value)
    assert not ip.is_loopback
    assert not ip.is_multicast
    assert not ip.is_unspecified
    assert not ip.is_private


@mark.unit_testing
def test_ipv4_address_mother_private_method() -> None:
    value = Ipv4AddressMother.private()

    assert IPv4Address(address=value).is_private


@mark.unit_testing
def test_ipv4_address_mother_unspecified_method() -> None:
    value = Ipv4AddressMother.unspecified()

    assert value == '0.0.0.0'  # noqa: S104


@mark.unit_testing
def test_ipv4_address_mother_loopback_method() -> None:
    value = Ipv4AddressMother.loopback()

    assert value == '127.0.0.1'


@mark.unit_testing
def test_ipv4_address_mother_broadcast_method() -> None:
    value = Ipv4AddressMother.broadcast()

    assert value == '255.255.255.255'
