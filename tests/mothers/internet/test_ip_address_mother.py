from ipaddress import ip_address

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
    with assert_raises(
        expected_exception=TypeError,
        match='IpAddressMother value must be a string.',
    ):
        IpAddressMother.create(value=IpAddressMother.invalid_type())


@mark.unit_testing
def test_ip_address_mother_invalid_type_method() -> None:
    assert type(IpAddressMother.invalid_type()) is not str


@mark.unit_testing
def test_ip_address_mother_invalid_value_method() -> None:
    value = IpAddressMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
