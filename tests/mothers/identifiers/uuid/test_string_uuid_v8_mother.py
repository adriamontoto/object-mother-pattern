from re import escape
from uuid import UUID

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import StringMother
from object_mother_pattern.mothers.identifiers import StringUuidV8Mother, UuidMother


@mark.unit_testing
def test_string_uuid8_mother_create_method_happy_path() -> None:
    value = StringUuidV8Mother.create()

    assert type(value) is str
    assert UUID(value).version == 8


@mark.unit_testing
def test_string_uuid8_mother_create_method_value() -> None:
    value = StringUuidV8Mother.create()

    assert StringUuidV8Mother.create(value=value) == value


@mark.unit_testing
def test_string_uuid8_mother_invalid_type_method() -> None:
    assert type(StringUuidV8Mother.invalid_type()) is not str


@mark.unit_testing
def test_string_uuid8_mother_invalid_value_method() -> None:
    value = StringUuidV8Mother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_string_uuid8_mother_create_method_invalid_value_type() -> None:
    value = StringUuidV8Mother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringUuidV8Mother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringUuidV8Mother.create(value=value)


@mark.unit_testing
def test_string_uuid8_mother_create_method_not_uuid_value() -> None:
    value = StringMother.create()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringUuidV8Mother value <<<{value}>>> is not a valid UUID.'),
    ):
        StringUuidV8Mother.create(value=value)


@mark.unit_testing
def test_string_uuid8_mother_create_method_invalid_uuid_version() -> None:
    value = str(UuidMother.create(exclude_versions={8}))

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringUuidV8Mother value <<<{value}>>> must be a UUID version 8. Got version <<<{UUID(value).version}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringUuidV8Mother.create(value=value)
