from random import choice
from re import escape
from uuid import NAMESPACE_DNS, NAMESPACE_OID, NAMESPACE_URL, NAMESPACE_X500, UUID

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import StringMother
from object_mother_pattern.mothers.identifiers import UuidMother, UuidV3Mother


@mark.unit_testing
def test_uuid3_mother_create_method_happy_path() -> None:
    value = UuidV3Mother.create()

    assert isinstance(value, UUID)
    assert value.version == 3


@mark.unit_testing
def test_uuid3_mother_create_method_value() -> None:
    value = UuidV3Mother.create()

    assert UuidV3Mother.create(value=value) == value


@mark.unit_testing
def test_uuid3_mother_invalid_type_method() -> None:
    assert type(UuidV3Mother.invalid_type()) is not UUID


@mark.unit_testing
def test_uuid3_mother_create_method_invalid_value_type() -> None:
    value = UuidV3Mother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UuidV3Mother value <<<{value}>>> must be a UUID. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UuidV3Mother.create(value=value)


@mark.unit_testing
def test_uuid3_mother_create_method_namespace() -> None:
    namespace = choice(seq=(NAMESPACE_DNS, NAMESPACE_OID, NAMESPACE_URL, NAMESPACE_X500))  # noqa: S311
    value = UuidV3Mother.create(namespace=namespace)

    assert isinstance(value, UUID)
    assert value.version == 3


@mark.unit_testing
def test_uuid3_mother_create_method_name() -> None:
    name = StringMother.create()
    value = UuidV3Mother.create(name=name)

    assert isinstance(value, UUID)
    assert value.version == 3


@mark.unit_testing
def test_uuid3_mother_create_method_namespace_and_name() -> None:
    namespace = choice(seq=(NAMESPACE_DNS, NAMESPACE_OID, NAMESPACE_URL, NAMESPACE_X500))  # noqa: S311
    name = StringMother.create()
    value = UuidV3Mother.create(namespace=namespace, name=name)

    assert isinstance(value, UUID)
    assert value.version == 3


@mark.unit_testing
def test_uuid3_mother_create_method_invalid_namespace_type() -> None:
    namespace = UuidV3Mother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UuidV3Mother namespace <<<{namespace}>>> must be a UUID. Got <<<{type(namespace).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UuidV3Mother.create(namespace=namespace)


@mark.unit_testing
def test_uuid3_mother_create_method_invalid_name_type() -> None:
    name = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UuidV3Mother name <<<{name}>>> must be a string. Got <<<{type(name).__name__}>>> type.'),
    ):
        UuidV3Mother.create(name=name)


@mark.unit_testing
def test_uuid3_mother_create_method_invalid_uuid_version() -> None:
    value = UuidMother.create(exclude_versions={3})

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UuidV3Mother value <<<{value}>>> must be a UUID version 3. Got version <<<{value.version}>>>.'),  # noqa: E501
    ):  # fmt: skip
        UuidV3Mother.create(value=value)
