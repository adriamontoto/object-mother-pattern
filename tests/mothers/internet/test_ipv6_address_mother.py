from ipaddress import IPv6Address
from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.internet import Ipv6AddressMother


@mark.unit_testing
def test_ipv6_address_mother_create_method_happy_path() -> None:
    value = Ipv6AddressMother.create()

    IPv6Address(address=value)


@mark.unit_testing
def test_ipv6_address_mother_create_method_value() -> None:
    value = Ipv6AddressMother.create()

    assert Ipv6AddressMother.create(value=value) == value


@mark.unit_testing
def test_ipv6_address_mother_create_method_invalid_value_type() -> None:
    value = Ipv6AddressMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'Ipv6AddressMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        Ipv6AddressMother.create(value=value)


@mark.unit_testing
def test_ipv6_address_mother_create_method_invalid_value_format() -> None:
    value = Ipv6AddressMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=rf'(?:{escape(pattern=f"At least 3 parts expected in {value!r}")}|{escape(pattern=f"Ipv6AddressMother value <<<{value}>>> is not a valid IPv6 address.")})',  # noqa: E501
    ):
        Ipv6AddressMother.create(value=value)


@mark.unit_testing
def test_ipv6_address_mother_invalid_type_method() -> None:
    assert type(Ipv6AddressMother.invalid_type()) is not str


@mark.unit_testing
def test_ipv6_address_mother_invalid_value_method() -> None:
    value = Ipv6AddressMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_ipv6_address_mother_unspecified_method() -> None:
    value = Ipv6AddressMother.unspecified()

    assert value == '::'


@mark.unit_testing
def test_ipv6_address_mother_loopback_method() -> None:
    value = Ipv6AddressMother.loopback()

    assert value == '::1'
