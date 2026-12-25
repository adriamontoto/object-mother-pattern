from random import choice
from uuid import NAMESPACE_DNS, NAMESPACE_OID, NAMESPACE_URL, NAMESPACE_X500, UUID

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import StringMother
from object_mother_pattern.mothers.identifiers import StringUuidV3Mother, UuidMother, UuidV3Mother


@mark.unit_testing
def test_string_uuid3_mother_create_method_happy_path() -> None:
    value = StringUuidV3Mother.create()

    assert type(value) is str
    assert UUID(value).version == 3


@mark.unit_testing
def test_string_uuid3_mother_create_method_value() -> None:
    value = StringUuidV3Mother.create()

    assert StringUuidV3Mother.create(value=value) == value


@mark.unit_testing
def test_string_uuid3_mother_invalid_type_method() -> None:
    assert type(StringUuidV3Mother.invalid_type()) is not str


@mark.unit_testing
def test_string_uuid3_mother_invalid_value_method() -> None:
    value = StringUuidV3Mother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_string_uuid3_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='StringUuidV3Mother value must be a string.',
    ):
        StringUuidV3Mother.create(value=StringUuidV3Mother.invalid_type())


@mark.unit_testing
def test_string_uuid3_mother_create_method_namespace() -> None:
    namespace = choice(seq=(NAMESPACE_DNS, NAMESPACE_OID, NAMESPACE_URL, NAMESPACE_X500))  # noqa: S311
    value = StringUuidV3Mother.create(namespace=namespace)

    assert type(value) is str
    assert UUID(value).version == 3


@mark.unit_testing
def test_string_uuid3_mother_create_method_name() -> None:
    name = StringMother.create()
    value = StringUuidV3Mother.create(name=name)

    assert type(value) is str
    assert UUID(value).version == 3


@mark.unit_testing
def test_string_uuid3_mother_create_method_namespace_and_name() -> None:
    namespace = choice(seq=(NAMESPACE_DNS, NAMESPACE_OID, NAMESPACE_URL, NAMESPACE_X500))  # noqa: S311
    name = StringMother.create()
    value = StringUuidV3Mother.create(namespace=namespace, name=name)

    assert type(value) is str
    assert UUID(value).version == 3


@mark.unit_testing
def test_string_uuid3_mother_create_method_invalid_namespace_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UuidV3Mother namespace must be a UUID.',
    ):
        StringUuidV3Mother.create(namespace=UuidV3Mother.invalid_type())


@mark.unit_testing
def test_string_uuid3_mother_create_method_invalid_name_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UuidV3Mother name must be a string.',
    ):
        StringUuidV3Mother.create(name=StringMother.invalid_type())


@mark.unit_testing
def test_string_uuid3_mother_create_method_not_uuid_value() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='StringUuidV3Mother value must be a UUID.',
    ):
        StringUuidV3Mother.create(value=StringMother.create())


@mark.unit_testing
def test_string_uuid3_mother_create_method_invalid_uuid_version() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UuidV3Mother value must be a UUID3.',
    ):
        StringUuidV3Mother.create(value=str(UuidMother.create(exclude_versions={3})))
