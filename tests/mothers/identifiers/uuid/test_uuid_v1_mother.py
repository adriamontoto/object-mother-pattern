from uuid import UUID

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.identifiers import UuidMother, UuidV1Mother


@mark.unit_testing
def test_uuid1_mother_create_method_happy_path() -> None:
    value = UuidV1Mother.create()

    assert isinstance(value, UUID)
    assert value.version == 1


@mark.unit_testing
def test_uuid1_mother_create_method_value() -> None:
    value = UuidV1Mother.create()

    assert UuidV1Mother.create(value=value) == value


@mark.unit_testing
def test_uuid1_mother_invalid_type_method() -> None:
    assert type(UuidV1Mother.invalid_type()) is not UUID


@mark.unit_testing
def test_uuid1_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UuidV1Mother value must be a UUID.',
    ):
        UuidV1Mother.create(value=UuidV1Mother.invalid_type())


@mark.unit_testing
def test_uuid1_mother_create_method_invalid_uuid_version() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UuidV1Mother value must be a UUID1.',
    ):
        UuidV1Mother.create(value=UuidMother.create(exclude_versions={1}))
