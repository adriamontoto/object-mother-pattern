from re import Pattern, compile as re_compile

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother, StringMother
from object_mother_pattern.mothers.internet import SlugMother

_SLUG_REGEX: Pattern[str] = re_compile(pattern=r'^[a-z0-9]+(?:-[a-z0-9]+)*$')


@mark.unit_testing
def test_slug_mother_create_method_happy_path() -> None:
    value = SlugMother.create()

    assert type(value) is str
    assert 3 <= len(value) <= 64
    assert _SLUG_REGEX.match(string=value) is not None


@mark.unit_testing
def test_slug_mother_create_method_value() -> None:
    value = SlugMother.create()

    assert SlugMother.create(value=value) == value


@mark.unit_testing
def test_slug_mother_create_method_invalid_value_type() -> None:
    with assert_raises(TypeError, match='SlugMother value must be a string.'):
        SlugMother.create(value=SlugMother.invalid_type())


@mark.unit_testing
def test_slug_mother_create_method_invalid_min_length_type() -> None:
    with assert_raises(TypeError, match='SlugMother min_length must be an integer.'):
        SlugMother.create(min_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_slug_mother_create_method_invalid_max_length_type() -> None:
    with assert_raises(TypeError, match='SlugMother max_length must be an integer.'):
        SlugMother.create(max_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_slug_mother_create_method_min_length_less_than_one() -> None:
    with assert_raises(ValueError, match='SlugMother min_length must be greater than or equal to 1.'):
        SlugMother.create(min_length=IntegerMother.negative())


@mark.unit_testing
def test_slug_mother_create_method_max_length_less_than_one() -> None:
    with assert_raises(ValueError, match='SlugMother max_length must be greater than or equal to 1.'):
        SlugMother.create(max_length=IntegerMother.negative())


@mark.unit_testing
def test_slug_mother_create_method_min_length_greater_than_max_length() -> None:
    min_value = IntegerMother.create(min=1, max=31)
    max_value = IntegerMother.create(min=32, max=64)

    with assert_raises(ValueError, match='SlugMother min_length must be less than or equal to max_length.'):
        SlugMother.create(min_length=max_value, max_length=min_value)


@mark.unit_testing
def test_slug_mother_invalid_type_method() -> None:
    assert type(SlugMother.invalid_type()) is not str


@mark.unit_testing
def test_slug_mother_of_length_method() -> None:
    slug_length = IntegerMother.create(min=1, max=64)
    value = SlugMother.of_length(length=slug_length)

    assert type(value) is str
    assert len(value) == slug_length
    assert _SLUG_REGEX.match(string=value) is not None


@mark.unit_testing
def test_slug_mother_of_length_method_with_single_character() -> None:
    value = SlugMother.of_length(length=1)

    assert len(value) == 1
    assert _SLUG_REGEX.match(string=value) is not None


@mark.unit_testing
def test_slug_mother_invalid_value_method() -> None:
    value = SlugMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_slug_mother_of_length_method_invalid_length_type() -> None:
    with assert_raises(TypeError, match='SlugMother min_length must be an integer.'):
        SlugMother.of_length(length=StringMother.invalid_type(remove_types=(int,)))
