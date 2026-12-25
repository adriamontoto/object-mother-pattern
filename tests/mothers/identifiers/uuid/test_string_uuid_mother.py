from random import choices, sample
from re import escape
from uuid import UUID

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother
from object_mother_pattern.mothers.identifiers import StringUuidMother


@mark.unit_testing
def test_string_uuid_mother_create_method_happy_path() -> None:
    value = StringUuidMother.create()

    assert type(value) is str
    assert UUID(value).version in {1, 3, 4, 5, 6, 7, 8}


@mark.unit_testing
def test_string_uuid_mother_create_method_value() -> None:
    value = StringUuidMother.create()

    assert StringUuidMother.create(value=value) == value


@mark.unit_testing
def test_string_uuid_mother_invalid_type_method() -> None:
    assert type(StringUuidMother.invalid_type()) is not str


@mark.unit_testing
def test_string_uuid_mother_invalid_value_method() -> None:
    value = StringUuidMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_string_uuid_mother_create_method_invalid_value_type() -> None:
    value = StringUuidMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringUuidMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringUuidMother.create(value=value)


@mark.unit_testing
def test_string_uuid_mother_create_method_invalid_value_format() -> None:
    value = StringUuidMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringUuidMother value <<<{value}>>> is not a valid UUID.'),
    ):
        StringUuidMother.create(value=value)


@mark.unit_testing
def test_string_uuid_mother_create_method_exclude_versions() -> None:
    all_versions = {1, 3, 4, 5, 6, 7, 8}
    excluded_versions = set(sample(population=tuple(all_versions), k=IntegerMother.create(min=1, max=6)))  # noqa: S311
    allowed_versions = all_versions - excluded_versions
    value = StringUuidMother.create(exclude_versions=excluded_versions)
    version = UUID(value).version

    assert type(value) is str
    assert version in allowed_versions
    assert version not in excluded_versions


@mark.unit_testing
def test_string_uuid_mother_create_method_invalid_exclude_versions_type() -> None:
    exclude_versions = [1, 2, 3]

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UuidMother exclude_versions <<<{exclude_versions}>>> must be a set. Got <<<{type(exclude_versions).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringUuidMother.create(exclude_versions=exclude_versions)  # type: ignore[ty:invalid-argument-type]


@mark.unit_testing
def test_string_uuid_mother_create_method_invalid_exclude_versions_value() -> None:
    versions = choices(population=(10, 14, 7653, 13456), k=IntegerMother.positive())  # noqa: S311

    exclude_versions = set(versions)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UuidMother exclude_versions <<<{exclude_versions}>>> must be a subset of <<<{{1, 3, 4, 5, 6, 7, 8}}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringUuidMother.create(exclude_versions=exclude_versions)
