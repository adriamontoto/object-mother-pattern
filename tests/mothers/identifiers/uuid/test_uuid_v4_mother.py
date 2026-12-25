from re import escape
from uuid import UUID

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.identifiers import UuidMother, UuidV4Mother


@mark.unit_testing
def test_uuid4_mother_create_method_happy_path() -> None:
    value = UuidV4Mother.create()

    assert isinstance(value, UUID)
    assert value.version == 4


@mark.unit_testing
def test_uuid4_mother_create_method_value() -> None:
    value = UuidV4Mother.create()

    assert UuidV4Mother.create(value=value) == value


@mark.unit_testing
def test_uuid4_mother_invalid_type_method() -> None:
    assert type(UuidV4Mother.invalid_type()) is not UUID


@mark.unit_testing
def test_uuid4_mother_create_method_invalid_value_type() -> None:
    value = UuidV4Mother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UuidV4Mother value <<<{value}>>> must be a UUID. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UuidV4Mother.create(value=value)


@mark.unit_testing
def test_uuid4_mother_create_method_invalid_uuid_version() -> None:
    value = UuidMother.create(exclude_versions={4})

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UuidV4Mother value <<<{value}>>> must be a UUID version 4. Got version <<<{value.version}>>>.'),  # noqa: E501
    ):  # fmt: skip
        UuidV4Mother.create(value=value)
