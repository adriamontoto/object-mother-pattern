from uuid import UUID

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import StringMother
from object_mother_pattern.mothers.identifiers import StringUuidV4Mother, UuidMother


@mark.unit_testing
def test_string_uuid4_mother_create_method_happy_path() -> None:
    value = StringUuidV4Mother.create()

    assert type(value) is str
    assert UUID(value).version == 4


@mark.unit_testing
def test_string_uuid4_mother_create_method_value() -> None:
    value = StringUuidV4Mother.create()

    assert StringUuidV4Mother.create(value=value) == value


@mark.unit_testing
def test_string_uuid4_mother_invalid_type_method() -> None:
    assert type(StringUuidV4Mother.invalid_type()) is not str


@mark.unit_testing
def test_string_uuid4_mother_invalid_value_method() -> None:
    value = StringUuidV4Mother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_string_uuid4_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='StringUuidV4Mother value must be a string.',
    ):
        StringUuidV4Mother.create(value=StringUuidV4Mother.invalid_type())


@mark.unit_testing
def test_string_uuid4_mother_create_method_not_uuid_value() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='StringUuidV4Mother value must be a UUID.',
    ):
        StringUuidV4Mother.create(value=StringMother.create())


@mark.unit_testing
def test_string_uuid4_mother_create_method_invalid_uuid_version() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UuidV4Mother value must be a UUID4.',
    ):
        StringUuidV4Mother.create(value=str(UuidMother.create(exclude_versions={4})))
