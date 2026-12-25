from datetime import UTC, datetime
from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers import UlidValueObject

from object_mother_pattern.mothers.identifiers import UlidMother


@mark.unit_testing
def test_ulid_mother_create_method_happy_path() -> None:
    for _ in range(100):
        value = UlidMother.create()

        assert type(value) is str
        assert UlidValueObject(value=value).value == value


@mark.unit_testing
def test_ulid_mother_create_method_format() -> None:
    value = UlidMother.create()

    assert len(value) == 26
    assert value[0] in '01234567'
    assert set(value) <= set('0123456789ABCDEFGHJKMNPQRSTVWXYZ')


@mark.unit_testing
def test_ulid_mother_create_method_timestamp_is_not_in_the_future() -> None:
    characters = '0123456789ABCDEFGHJKMNPQRSTVWXYZ'

    for _ in range(100):
        timestamp = 0
        for character in UlidMother.create()[:10]:
            timestamp = timestamp * 32 + characters.index(character)

        assert timestamp <= datetime.now(tz=UTC).timestamp() * 1000


@mark.unit_testing
def test_ulid_mother_create_method_value() -> None:
    value = UlidMother.create()

    assert UlidMother.create(value=value) == value


@mark.unit_testing
def test_ulid_mother_create_method_invalid_value_type() -> None:
    value = UlidMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UlidMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UlidMother.create(value=value)


@mark.unit_testing
def test_ulid_mother_create_method_invalid_value_format() -> None:
    value = UlidMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UlidMother value <<<{value}>>> is not a valid ULID.'),
    ):
        UlidMother.create(value=value)


@mark.unit_testing
def test_ulid_mother_invalid_type_method() -> None:
    assert type(UlidMother.invalid_type()) is not str


@mark.unit_testing
def test_ulid_mother_invalid_value_method() -> None:
    value = UlidMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
