from uuid import UUID

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.identifiers import UuidMother, UuidV7Mother


@mark.unit_testing
def test_uuid7_mother_create_method_happy_path() -> None:
    value = UuidV7Mother.create()

    assert isinstance(value, UUID)
    assert value.version == 7


@mark.unit_testing
def test_uuid7_mother_create_method_value() -> None:
    value = UuidV7Mother.create()

    assert UuidV7Mother.create(value=value) == value


@mark.unit_testing
def test_uuid7_mother_invalid_type_method() -> None:
    assert type(UuidV7Mother.invalid_type()) is not UUID


@mark.unit_testing
def test_uuid7_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UuidV7Mother value must be a UUID.',
    ):
        UuidV7Mother.create(value=UuidV7Mother.invalid_type())


@mark.unit_testing
def test_uuid7_mother_create_method_invalid_uuid_version() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UuidV7Mother value must be a UUID7.',
    ):
        UuidV7Mother.create(value=UuidMother.create(exclude_versions={7}))
