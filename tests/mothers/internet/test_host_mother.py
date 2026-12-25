from ipaddress import ip_address

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet import HostValueObject

from object_mother_pattern.mothers.internet import HostMother


@mark.unit_testing
def test_host_mother_create_method_happy_path() -> None:
    value = HostMother.create()

    assert type(value) is str
    assert HostValueObject(value=value).value


@mark.unit_testing
def test_host_mother_create_method_value() -> None:
    value = HostMother.create()

    assert HostMother.create(value=value) == value


@mark.unit_testing
def test_host_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='HostMother value must be a string.',
    ):
        HostMother.create(value=HostMother.invalid_type())


@mark.unit_testing
def test_host_mother_domain_method() -> None:
    value = HostMother.domain()

    assert type(value) is str
    assert HostValueObject(value=value).value == value


@mark.unit_testing
def test_host_mother_ipv4_address_method() -> None:
    value = HostMother.ipv4_address()

    assert type(value) is str
    assert ip_address(address=value).version == 4
    assert HostValueObject(value=value).value == value


@mark.unit_testing
def test_host_mother_ipv6_address_method() -> None:
    value = HostMother.ipv6_address()

    assert type(value) is str
    assert ip_address(address=value).version == 6
    assert HostValueObject(value=value).value


@mark.unit_testing
def test_host_mother_invalid_type_method() -> None:
    assert type(HostMother.invalid_type()) is not str


@mark.unit_testing
def test_host_mother_invalid_value_method() -> None:
    value = HostMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
