from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother, StringMother
from object_mother_pattern.mothers.people import UsernameMother


@mark.unit_testing
def test_username_mother_create_method_happy_path() -> None:
    value = UsernameMother.create()

    assert type(value) is str
    assert 3 <= len(value) <= 32


@mark.unit_testing
def test_username_mother_create_method_name_has_trailing_spaces() -> None:
    value = UsernameMother.create()

    assert value.strip() == value


@mark.unit_testing
def test_username_mother_create_method_ends_with_alphabetic_or_numeric() -> None:
    value = UsernameMother.create()

    assert value[-1].isalnum()


@mark.unit_testing
def test_username_mother_create_method_value() -> None:
    value = UsernameMother.create()

    assert UsernameMother.create(value=value) == value


@mark.unit_testing
def test_username_mother_create_method_invalid_value_type() -> None:
    with assert_raises(TypeError, match='UsernameMother value must be a string.'):
        UsernameMother.create(value=UsernameMother.invalid_type())


@mark.unit_testing
def test_username_mother_create_method_invalid_min_length_type() -> None:
    with assert_raises(TypeError, match='UsernameMother min_length must be an integer.'):
        UsernameMother.create(min_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_username_mother_create_method_invalid_max_length_type() -> None:
    with assert_raises(TypeError, match='UsernameMother max_length must be an integer.'):
        UsernameMother.create(max_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_username_mother_create_method_invalid_separator_type() -> None:
    with assert_raises(TypeError, match='UsernameMother separator must be a string.'):
        UsernameMother.create(separators=StringMother.invalid_type())


@mark.unit_testing
def test_username_mother_create_method_min_length_less_than_one() -> None:
    with assert_raises(ValueError, match='UsernameMother min_length must be greater than or equal to 1.'):
        UsernameMother.create(min_length=IntegerMother.negative())


@mark.unit_testing
def test_username_mother_create_method_max_length_less_than_one() -> None:
    with assert_raises(ValueError, match='UsernameMother max_length must be greater than or equal to 1.'):
        UsernameMother.create(max_length=IntegerMother.negative())


@mark.unit_testing
def test_username_mother_create_method_min_length_greater_than_max_length() -> None:
    min_value = IntegerMother.create(min=1, max=16)
    max_value = IntegerMother.create(min=17, max=32)

    with assert_raises(ValueError, match='UsernameMother min_length must be less than or equal to max_length.'):
        UsernameMother.create(min_length=max_value, max_length=min_value)


@mark.unit_testing
def test_username_mother_invalid_type_method() -> None:
    assert type(UsernameMother.invalid_type()) is not str


@mark.unit_testing
def test_username_mother_of_length_method() -> None:
    text_length = IntegerMother.create(min=1, max=32)
    value = UsernameMother.of_length(length=text_length)

    assert type(value) is str
    assert len(value) == text_length


@mark.unit_testing
def test_username_mother_invalid_value_method() -> None:
    value = UsernameMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
