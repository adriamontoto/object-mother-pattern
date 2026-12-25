from re import escape
from uuid import UUID

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import StringMother
from object_mother_pattern.mothers.identifiers import StringUuidV6Mother, UuidMother


@mark.unit_testing
def test_string_uuid6_mother_create_method_happy_path() -> None:
    value = StringUuidV6Mother.create()

    assert type(value) is str
    assert UUID(value).version == 6


@mark.unit_testing
def test_string_uuid6_mother_create_method_value() -> None:
    value = StringUuidV6Mother.create()

    assert StringUuidV6Mother.create(value=value) == value


@mark.unit_testing
def test_string_uuid6_mother_invalid_type_method() -> None:
    assert type(StringUuidV6Mother.invalid_type()) is not str


@mark.unit_testing
def test_string_uuid6_mother_invalid_value_method() -> None:
    value = StringUuidV6Mother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_string_uuid6_mother_create_method_invalid_value_type() -> None:
    value = StringUuidV6Mother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringUuidV6Mother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringUuidV6Mother.create(value=value)


@mark.unit_testing
def test_string_uuid6_mother_create_method_not_uuid_value() -> None:
    value = StringMother.create()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringUuidV6Mother value <<<{value}>>> is not a valid UUID.'),
    ):
        StringUuidV6Mother.create(value=value)


@mark.unit_testing
def test_string_uuid6_mother_create_method_invalid_uuid_version() -> None:
    value = str(UuidMother.create(exclude_versions={6}))

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringUuidV6Mother value <<<{value}>>> must be a UUID version 6. Got version <<<{UUID(value).version}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringUuidV6Mother.create(value=value)
