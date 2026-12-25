from uuid import UUID

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.identifiers import UuidMother, UuidV8Mother


@mark.unit_testing
def test_uuid8_mother_create_method_happy_path() -> None:
    value = UuidV8Mother.create()

    assert isinstance(value, UUID)
    assert value.version == 8


@mark.unit_testing
def test_uuid8_mother_create_method_value() -> None:
    value = UuidV8Mother.create()

    assert UuidV8Mother.create(value=value) == value


@mark.unit_testing
def test_uuid8_mother_invalid_type_method() -> None:
    assert type(UuidV8Mother.invalid_type()) is not UUID


@mark.unit_testing
def test_uuid8_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UuidV8Mother value must be a UUID.',
    ):
        UuidV8Mother.create(value=UuidV8Mother.invalid_type())


@mark.unit_testing
def test_uuid8_mother_create_method_invalid_uuid_version() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UuidV8Mother value must be a UUID8.',
    ):
        UuidV8Mother.create(value=UuidMother.create(exclude_versions={8}))
