from ipaddress import ip_address
from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.internet import IpAddressMother


@mark.unit_testing
def test_ip_address_mother_create_method_happy_path() -> None:
    value = IpAddressMother.create()

    ip_address(address=value)


@mark.unit_testing
def test_ip_address_mother_create_method_value() -> None:
    value = IpAddressMother.create()

    assert IpAddressMother.create(value=value) == value


@mark.unit_testing
def test_ip_address_mother_create_method_invalid_value_type() -> None:
    value = IpAddressMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IpAddressMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IpAddressMother.create(value=value)


@mark.unit_testing
def test_ip_address_mother_create_method_invalid_value_format() -> None:
    value = IpAddressMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'IpAddressMother value <<<{value}>>> must be an IPv4 or IPv6 address.'),
    ):
        IpAddressMother.create(value=value)


@mark.unit_testing
def test_ip_address_mother_invalid_type_method() -> None:
    assert type(IpAddressMother.invalid_type()) is not str


@mark.unit_testing
def test_ip_address_mother_invalid_value_method() -> None:
    value = IpAddressMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
