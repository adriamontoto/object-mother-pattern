from random import choice
from re import escape
from uuid import NAMESPACE_DNS, NAMESPACE_OID, NAMESPACE_URL, NAMESPACE_X500, UUID

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import StringMother
from object_mother_pattern.mothers.identifiers import UuidMother, UuidV5Mother


@mark.unit_testing
def test_uuid5_mother_create_method_happy_path() -> None:
    value = UuidV5Mother.create()

    assert isinstance(value, UUID)
    assert value.version == 5


@mark.unit_testing
def test_uuid5_mother_create_method_value() -> None:
    value = UuidV5Mother.create()

    assert UuidV5Mother.create(value=value) == value


@mark.unit_testing
def test_uuid5_mother_invalid_type_method() -> None:
    assert type(UuidV5Mother.invalid_type()) is not UUID


@mark.unit_testing
def test_uuid5_mother_create_method_invalid_value_type() -> None:
    value = UuidV5Mother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UuidV5Mother value <<<{value}>>> must be a UUID. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UuidV5Mother.create(value=value)


@mark.unit_testing
def test_uuid5_mother_create_method_namespace() -> None:
    namespace = choice(seq=(NAMESPACE_DNS, NAMESPACE_OID, NAMESPACE_URL, NAMESPACE_X500))  # noqa: S311
    value = UuidV5Mother.create(namespace=namespace)

    assert isinstance(value, UUID)
    assert value.version == 5


@mark.unit_testing
def test_uuid5_mother_create_method_name() -> None:
    name = StringMother.create()
    value = UuidV5Mother.create(name=name)

    assert isinstance(value, UUID)
    assert value.version == 5


@mark.unit_testing
def test_uuid5_mother_create_method_namespace_and_name() -> None:
    namespace = choice(seq=(NAMESPACE_DNS, NAMESPACE_OID, NAMESPACE_URL, NAMESPACE_X500))  # noqa: S311
    name = StringMother.create()
    value = UuidV5Mother.create(namespace=namespace, name=name)

    assert isinstance(value, UUID)
    assert value.version == 5


@mark.unit_testing
def test_uuid5_mother_create_method_invalid_namespace_type() -> None:
    namespace = UuidV5Mother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UuidV5Mother namespace <<<{namespace}>>> must be a UUID. Got <<<{type(namespace).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UuidV5Mother.create(namespace=namespace)


@mark.unit_testing
def test_uuid5_mother_create_method_invalid_name_type() -> None:
    name = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UuidV5Mother name <<<{name}>>> must be a string. Got <<<{type(name).__name__}>>> type.'),
    ):
        UuidV5Mother.create(name=name)


@mark.unit_testing
def test_uuid5_mother_create_method_invalid_uuid_version() -> None:
    value = UuidMother.create(exclude_versions={5})

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UuidV5Mother value <<<{value}>>> must be a UUID version 5. Got version <<<{value.version}>>>.'),  # noqa: E501
    ):  # fmt: skip
        UuidV5Mother.create(value=value)
