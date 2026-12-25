from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother, StringCase, StringMother
from object_mother_pattern.mothers.extra import TextMother


@mark.unit_testing
def test_text_mother_create_method_happy_path() -> None:
    value = TextMother.create()

    assert type(value) is str
    assert 1 <= len(value) <= 1024


@mark.unit_testing
def test_text_mother_create_method_value() -> None:
    value = TextMother.create()

    assert TextMother.create(value=value) == value


@mark.unit_testing
def test_text_mother_create_method_invalid_value_type() -> None:
    value = TextMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TextMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TextMother.create(value=value)


@mark.unit_testing
def test_text_mother_create_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TextMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TextMother.create(min_length=min_length)


@mark.unit_testing
def test_text_mother_create_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TextMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TextMother.create(max_length=max_length)


@mark.unit_testing
def test_text_mother_create_method_min_length_zero() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='TextMother min_length <<<0>>> must be a positive integer.'),
    ):
        TextMother.create(min_length=0)


@mark.unit_testing
def test_text_mother_create_method_min_length_random_negative_value() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'TextMother min_length <<<{min_length}>>> must be a positive integer.'),
    ):
        TextMother.create(min_length=min_length)


@mark.unit_testing
def test_text_mother_create_method_max_length_zero() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='TextMother max_length <<<0>>> must be a positive integer.'),
    ):
        TextMother.create(max_length=0)


@mark.unit_testing
def test_text_mother_create_method_max_length_random_negative_value() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'TextMother max_length <<<{max_length}>>> must be a positive integer.'),
    ):
        TextMother.create(max_length=max_length)


@mark.unit_testing
def test_text_mother_create_method_min_length_greater_than_max_length() -> None:
    min_value = IntegerMother.create(min=1, max=1024)
    max_value = IntegerMother.create(min=1025, max=2048)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'TextMother min_length <<<{max_value}>>> must be lower than or equal to max_length <<<{min_value}>>>.'),  # noqa: E501
    ):  # fmt: skip
        TextMother.create(min_length=max_value, max_length=min_value)


@mark.unit_testing
def test_text_mother_create_method_truncate_length() -> None:
    length = IntegerMother.positive()
    value = TextMother.create(min_length=length, max_length=length)

    assert type(value) is str
    assert len(value) == length


@mark.unit_testing
def test_text_mother_create_method_ends_with_period() -> None:
    value = TextMother.create()

    assert type(value) is str
    assert value[-1] == '.'


@mark.unit_testing
def test_text_mother_of_length_method_happy_path() -> None:
    length = IntegerMother.positive()
    value = TextMother.of_length(length=length)

    assert type(value) is str
    assert len(value) == length
    assert value[-1] == '.'


@mark.unit_testing
def test_text_mother_create_method_lowercase_case() -> None:
    value = TextMother.create(min_length=2, string_case=StringCase.LOWERCASE)

    assert value.islower()


@mark.unit_testing
def test_text_mother_create_method_uppercase_case() -> None:
    value = TextMother.create(min_length=2, string_case=StringCase.UPPERCASE)

    assert value.isupper()


@mark.unit_testing
def test_text_mother_create_method_mixed_case() -> None:
    value = TextMother.create(string_case=StringCase.MIXEDCASE)

    assert all(char.islower() or char.isupper() or char.isdigit() or char.isspace() or char == '.' for char in value)


@mark.unit_testing
def test_text_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TextMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TextMother.create(string_case=string_case)


@mark.unit_testing
def test_text_mother_create_method_string_case_string_value() -> None:
    value = TextMother.create(string_case='uppercase')

    assert value == value.upper()


@mark.unit_testing
def test_text_mother_empty_method_happy_path() -> None:
    value = TextMother.empty()

    assert type(value) is str
    assert value == ''


@mark.unit_testing
def test_text_mother_of_length_method_invalid_length_type() -> None:
    length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TextMother min_length <<<{length}>>> must be an integer. Got <<<{type(length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TextMother.of_length(length=length)


@mark.unit_testing
def test_text_mother_of_length_method_minimum_length_value() -> None:
    TextMother.of_length(length=1)


@mark.unit_testing
def test_text_mother_of_length_method_length_random_positive_value() -> None:
    length = IntegerMother.positive()
    TextMother.of_length(length=length)


@mark.unit_testing
def test_text_mother_of_length_method_invalid_length_zero() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='TextMother min_length <<<0>>> must be a positive integer.'),
    ):
        TextMother.of_length(length=0)


@mark.unit_testing
def test_text_mother_of_length_method_invalid_length_random_negative_value() -> None:
    length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'TextMother min_length <<<{length}>>> must be a positive integer.'),
    ):
        TextMother.of_length(length=length)


@mark.unit_testing
def test_text_mother_of_length_method_length_equal_to_one() -> None:
    value = TextMother.of_length(length=1)

    assert value == '.'


@mark.unit_testing
def test_text_mother_invalid_type_method_happy_path() -> None:
    assert type(TextMother.invalid_type()) is not str


@mark.unit_testing
def test_text_mother_invalid_value_method_happy_path() -> None:
    value = TextMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_text_mother_create_method_ends_with_letter_and_period() -> None:
    value = TextMother.create(min_length=2)

    assert value[-2].isalpha()
    assert value[-1] == '.'
