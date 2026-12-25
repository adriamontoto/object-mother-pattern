from base64 import b16decode, b32decode, b64decode
from re import escape, fullmatch

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother, StringMother


@mark.unit_testing
def test_string_mother_create_method_happy_path() -> None:
    value = StringMother.create()

    assert type(value) is str
    assert 1 <= len(value) <= 128


@mark.unit_testing
def test_string_mother_create_method_value() -> None:
    value = StringMother.create()

    assert StringMother.create(value=value) == value


@mark.unit_testing
def test_string_mother_create_method_invalid_value_type() -> None:
    value = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.create(value=value)


@mark.unit_testing
def test_string_mother_create_method_min_length_value() -> None:
    StringMother.create(min_length=0)


@mark.unit_testing
def test_string_mother_create_method_min_length_random_value() -> None:
    min_length = IntegerMother.positive()

    StringMother.create(min_length=min_length)


@mark.unit_testing
def test_string_mother_create_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.create(min_length=min_length)


@mark.unit_testing
def test_string_mother_create_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.create(max_length=max_length)


@mark.unit_testing
def test_string_mother_create_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.create(min_length=-1)


@mark.unit_testing
def test_string_mother_create_method_invalid_min_length_random_negative_value() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.create(min_length=min_length)


@mark.unit_testing
def test_string_mother_create_method_max_length_value() -> None:
    StringMother.create(min_length=0, max_length=0)


@mark.unit_testing
def test_string_mother_create_method_min_length_max_length_value() -> None:
    StringMother.create(min_length=0, max_length=1)


@mark.unit_testing
def test_string_mother_create_method_max_length_random_value() -> None:
    max_length = IntegerMother.positive()

    StringMother.create(max_length=max_length)


@mark.unit_testing
def test_string_mother_create_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.create(max_length=-1)


@mark.unit_testing
def test_string_mother_create_method_max_random_length_value() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.create(max_length=max_length)


@mark.unit_testing
def test_string_mother_create_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=0, max=15)
    max_length = IntegerMother.create(min=16, max=32)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{max_length}>>> must be lower than or equal to max_length <<<{min_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.create(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_string_mother_create_method_invalid_characters_type() -> None:
    characters = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother characters <<<{characters}>>> must be a string. Got <<<{type(characters).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.create(characters=characters)


@mark.unit_testing
def test_string_mother_create_method_invalid_characters_value() -> None:
    characters = StringMother.empty()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother characters <<<{characters}>>> is an empty string. Only non-empty strings are allowed.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.create(characters=characters)


@mark.unit_testing
def test_string_mother_empty_method_happy_path() -> None:
    value = StringMother.empty()

    assert type(value) is str
    assert value == ''


@mark.unit_testing
def test_string_mother_of_length_method_happy_path() -> None:
    length = IntegerMother.positive()
    value = StringMother.of_length(length=length)

    assert type(value) is str
    assert len(value) == length


@mark.unit_testing
def test_string_mother_of_length_method_invalid_length_type() -> None:
    length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{length}>>> must be an integer. Got <<<{type(length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.of_length(length=length)


@mark.unit_testing
def test_string_mother_of_length_method_minimum_length_value() -> None:
    StringMother.of_length(length=0)


@mark.unit_testing
def test_string_mother_of_length_method_length_random_positive_value() -> None:
    length = IntegerMother.positive()
    StringMother.of_length(length=length)


@mark.unit_testing
def test_string_mother_of_length_method_invalid_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.of_length(length=-1)


@mark.unit_testing
def test_string_mother_of_length_method_invalid_length_random_negative_value() -> None:
    length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{length}>>> must be a positive or zero integer.'),
    ):
        StringMother.of_length(length=length)


@mark.unit_testing
def test_string_mother_lowercase_method_happy_path() -> None:
    value = StringMother.lowercase()

    assert type(value) is str
    assert value.islower()
    assert 1 <= len(value) <= 128


@mark.unit_testing
def test_string_mother_lowercase_method_min_length_value() -> None:
    StringMother.lowercase(min_length=0)


@mark.unit_testing
def test_string_mother_lowercase_method_min_length_random_value() -> None:
    min_length = IntegerMother.positive()

    StringMother.lowercase(min_length=min_length)


@mark.unit_testing
def test_string_mother_lowercase_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.lowercase(min_length=min_length)


@mark.unit_testing
def test_string_mother_lowercase_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.lowercase(max_length=max_length)


@mark.unit_testing
def test_string_mother_lowercase_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.lowercase(min_length=-1)


@mark.unit_testing
def test_string_mother_lowercase_method_invalid_min_length_value() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.lowercase(min_length=min_length)


@mark.unit_testing
def test_string_mother_lowercase_method_max_length_value() -> None:
    StringMother.lowercase(min_length=0, max_length=0)


@mark.unit_testing
def test_string_mother_lowercase_method_min_length_max_length_value() -> None:
    StringMother.lowercase(min_length=0, max_length=1)


@mark.unit_testing
def test_string_mother_lowercase_method_max_length_random_value() -> None:
    max_length = IntegerMother.positive()

    StringMother.lowercase(max_length=max_length)


@mark.unit_testing
def test_string_mother_lowercase_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.lowercase(max_length=-1)


@mark.unit_testing
def test_string_mother_lowercase_method_invalid_max_length_value() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.lowercase(max_length=max_length)


@mark.unit_testing
def test_string_mother_lowercase_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=0, max=15)
    max_length = IntegerMother.create(min=16, max=32)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{max_length}>>> must be lower than or equal to max_length <<<{min_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.lowercase(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_string_mother_uppercase_method_happy_path() -> None:
    value = StringMother.uppercase()

    assert type(value) is str
    assert value.isupper()
    assert 1 <= len(value) <= 128


@mark.unit_testing
def test_string_mother_uppercase_method_min_length_value() -> None:
    StringMother.uppercase(min_length=0)


@mark.unit_testing
def test_string_mother_uppercase_method_min_length_random_value() -> None:
    min_length = IntegerMother.positive()

    StringMother.uppercase(min_length=min_length)


@mark.unit_testing
def test_string_mother_uppercase_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.uppercase(min_length=min_length)


@mark.unit_testing
def test_string_mother_uppercase_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.uppercase(max_length=max_length)


@mark.unit_testing
def test_string_mother_uppercase_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.uppercase(min_length=-1)


@mark.unit_testing
def test_string_mother_uppercase_method_invalid_min_length_value() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.uppercase(min_length=min_length)


@mark.unit_testing
def test_string_mother_uppercase_method_max_length_value() -> None:
    StringMother.uppercase(min_length=0, max_length=0)


@mark.unit_testing
def test_string_mother_uppercase_method_min_length_max_length_value() -> None:
    StringMother.uppercase(min_length=0, max_length=1)


@mark.unit_testing
def test_string_mother_uppercase_method_max_length_random_value() -> None:
    max_length = IntegerMother.positive()

    StringMother.uppercase(max_length=max_length)


@mark.unit_testing
def test_string_mother_uppercase_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.uppercase(max_length=-1)


@mark.unit_testing
def test_string_mother_uppercase_method_invalid_max_length_value() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.uppercase(max_length=max_length)


@mark.unit_testing
def test_string_mother_uppercase_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=0, max=15)
    max_length = IntegerMother.create(min=16, max=32)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{max_length}>>> must be lower than or equal to max_length <<<{min_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.uppercase(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_string_mother_titlecase_method_happy_path() -> None:
    value = StringMother.titlecase()

    assert type(value) is str
    assert 1 <= len(value) <= 128
    assert value[0].isupper() and (value[1:].islower() or value[1:].isnumeric() or value[1:] == '')


@mark.unit_testing
def test_string_mother_titlecase_method_min_length_value() -> None:
    StringMother.titlecase(min_length=0)


@mark.unit_testing
def test_string_mother_titlecase_method_min_length_random_value() -> None:
    min_length = IntegerMother.positive()

    StringMother.titlecase(min_length=min_length)


@mark.unit_testing
def test_string_mother_titlecase_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.titlecase(min_length=min_length)


@mark.unit_testing
def test_string_mother_titlecase_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.titlecase(max_length=max_length)


@mark.unit_testing
def test_string_mother_titlecase_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.titlecase(min_length=-1)


@mark.unit_testing
def test_string_mother_titlecase_method_invalid_min_length_value() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.titlecase(min_length=min_length)


@mark.unit_testing
def test_string_mother_titlecase_method_max_length_value() -> None:
    StringMother.titlecase(min_length=0, max_length=0)


@mark.unit_testing
def test_string_mother_titlecase_method_min_length_max_length_value() -> None:
    StringMother.titlecase(min_length=0, max_length=1)


@mark.unit_testing
def test_string_mother_titlecase_method_max_length_random_value() -> None:
    max_length = IntegerMother.positive()

    StringMother.titlecase(max_length=max_length)


@mark.unit_testing
def test_string_mother_titlecase_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.titlecase(max_length=-1)


@mark.unit_testing
def test_string_mother_titlecase_method_invalid_max_length_value() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.titlecase(max_length=max_length)


@mark.unit_testing
def test_string_mother_titlecase_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=0, max=15)
    max_length = IntegerMother.create(min=16, max=32)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{max_length}>>> must be lower than or equal to max_length <<<{min_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.titlecase(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_string_mother_mixedcase_method_happy_path() -> None:
    value = StringMother.mixedcase()

    assert type(value) is str
    assert 1 <= len(value) <= 128
    assert all(char.islower() or char.isupper() or char.isdigit() for char in value)


@mark.unit_testing
def test_string_mother_mixedcase_method_min_length_value() -> None:
    StringMother.mixedcase(min_length=0)


@mark.unit_testing
def test_string_mother_mixedcase_method_min_length_random_value() -> None:
    min_length = IntegerMother.positive()

    StringMother.mixedcase(min_length=min_length)


@mark.unit_testing
def test_string_mother_mixedcase_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.mixedcase(min_length=min_length)


@mark.unit_testing
def test_string_mother_mixedcase_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.mixedcase(max_length=max_length)


@mark.unit_testing
def test_string_mother_mixedcase_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.mixedcase(min_length=-1)


@mark.unit_testing
def test_string_mother_mixedcase_method_invalid_min_length_value() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.mixedcase(min_length=min_length)


@mark.unit_testing
def test_string_mother_mixedcase_method_max_length_value() -> None:
    StringMother.mixedcase(min_length=0, max_length=0)


@mark.unit_testing
def test_string_mother_mixedcase_method_min_length_max_length_value() -> None:
    StringMother.mixedcase(min_length=0, max_length=1)


@mark.unit_testing
def test_string_mother_mixedcase_method_max_length_random_value() -> None:
    max_length = IntegerMother.positive()

    StringMother.mixedcase(max_length=max_length)


@mark.unit_testing
def test_string_mother_mixedcase_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.mixedcase(max_length=-1)


@mark.unit_testing
def test_string_mother_mixedcase_method_invalid_max_length_value() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.mixedcase(max_length=max_length)


@mark.unit_testing
def test_string_mother_mixedcase_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=0, max=15)
    max_length = IntegerMother.create(min=16, max=32)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{max_length}>>> must be lower than or equal to max_length <<<{min_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.mixedcase(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_string_mother_alpha_method_happy_path() -> None:
    value = StringMother.alpha()

    assert type(value) is str
    assert value.isalpha()
    assert 1 <= len(value) <= 128


@mark.unit_testing
def test_string_mother_alpha_method_min_length_value() -> None:
    StringMother.alpha(min_length=0)


@mark.unit_testing
def test_string_mother_alpha_method_min_length_random_value() -> None:
    min_length = IntegerMother.positive()

    StringMother.alpha(min_length=min_length)


@mark.unit_testing
def test_string_mother_alpha_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.alpha(min_length=min_length)


@mark.unit_testing
def test_string_mother_alpha_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.alpha(max_length=max_length)


@mark.unit_testing
def test_string_mother_alpha_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.alpha(min_length=-1)


@mark.unit_testing
def test_string_mother_alpha_method_invalid_min_length_value() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.alpha(min_length=min_length)


@mark.unit_testing
def test_string_mother_alpha_method_max_length_value() -> None:
    StringMother.alpha(min_length=0, max_length=0)


@mark.unit_testing
def test_string_mother_alpha_method_min_length_max_length_value() -> None:
    StringMother.alpha(min_length=0, max_length=1)


@mark.unit_testing
def test_string_mother_alpha_method_max_length_random_value() -> None:
    max_length = IntegerMother.positive()

    StringMother.alpha(max_length=max_length)


@mark.unit_testing
def test_string_mother_alpha_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.alpha(max_length=-1)


@mark.unit_testing
def test_string_mother_alpha_method_invalid_max_length_value() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.alpha(max_length=max_length)


@mark.unit_testing
def test_string_mother_alpha_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=0, max=15)
    max_length = IntegerMother.create(min=16, max=32)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{max_length}>>> must be lower than or equal to max_length <<<{min_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.alpha(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_string_mother_alphanumeric_method_happy_path() -> None:
    value = StringMother.alphanumeric()

    assert type(value) is str
    assert value.isalnum()
    assert 1 <= len(value) <= 128


@mark.unit_testing
def test_string_mother_alphanumeric_method_min_length_value() -> None:
    StringMother.alphanumeric(min_length=0)


@mark.unit_testing
def test_string_mother_alphanumeric_method_min_length_random_value() -> None:
    min_length = IntegerMother.positive()

    StringMother.alphanumeric(min_length=min_length)


@mark.unit_testing
def test_string_mother_alphanumeric_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.alphanumeric(min_length=min_length)


@mark.unit_testing
def test_string_mother_alphanumeric_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.alphanumeric(max_length=max_length)


@mark.unit_testing
def test_string_mother_alphanumeric_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.alphanumeric(min_length=-1)


@mark.unit_testing
def test_string_mother_alphanumeric_method_invalid_min_length_value() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.alphanumeric(min_length=min_length)


@mark.unit_testing
def test_string_mother_alphanumeric_method_max_length_value() -> None:
    StringMother.alphanumeric(min_length=0, max_length=0)


@mark.unit_testing
def test_string_mother_alphanumeric_method_min_length_max_length_value() -> None:
    StringMother.alphanumeric(min_length=0, max_length=1)


@mark.unit_testing
def test_string_mother_alphanumeric_method_max_length_random_value() -> None:
    max_length = IntegerMother.positive()

    StringMother.alphanumeric(max_length=max_length)


@mark.unit_testing
def test_string_mother_alphanumeric_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.alphanumeric(max_length=-1)


@mark.unit_testing
def test_string_mother_alphanumeric_method_invalid_max_length_value() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.alphanumeric(max_length=max_length)


@mark.unit_testing
def test_string_mother_alphanumeric_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=0, max=15)
    max_length = IntegerMother.create(min=16, max=32)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{max_length}>>> must be lower than or equal to max_length <<<{min_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.alphanumeric(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_string_mother_hexadecimal_method_happy_path() -> None:
    value = StringMother.hexadecimal()

    assert 2 <= len(value) <= 128
    assert len(value) % 2 == 0
    assert fullmatch(pattern=r'[0-9A-F]+', string=value)
    assert type(b16decode(s=value)) is bytes


@mark.unit_testing
def test_string_mother_hexadecimal_method_empty_value() -> None:
    assert StringMother.hexadecimal(min_length=0, max_length=0) == ''


@mark.unit_testing
def test_string_mother_hexadecimal_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.hexadecimal(min_length=min_length)


@mark.unit_testing
def test_string_mother_hexadecimal_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.hexadecimal(max_length=max_length)


@mark.unit_testing
def test_string_mother_hexadecimal_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.hexadecimal(min_length=-1)


@mark.unit_testing
def test_string_mother_hexadecimal_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.hexadecimal(min_length=0, max_length=-1)


@mark.unit_testing
def test_string_mother_hexadecimal_method_min_length_greater_than_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<8>>> must be lower than or equal to max_length <<<4>>>.'),
    ):
        StringMother.hexadecimal(min_length=8, max_length=4)


@mark.unit_testing
def test_string_mother_hexadecimal_method_range_without_valid_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='StringMother Base16 length range <<<1-1>>> must include a multiple of 2.',
    ):
        StringMother.hexadecimal(min_length=1, max_length=1)


@mark.unit_testing
def test_string_mother_base16_method_alias() -> None:
    assert StringMother.__dict__['base16'] is StringMother.__dict__['hexadecimal']


@mark.unit_testing
def test_string_mother_base32_method_happy_path() -> None:
    value = StringMother.base32()

    assert 8 <= len(value) <= 128
    assert len(value) % 8 == 0
    assert fullmatch(pattern=r'[A-Z2-7]+=*', string=value)
    assert type(b32decode(s=value)) is bytes


@mark.unit_testing
def test_string_mother_base32_method_empty_value() -> None:
    assert StringMother.base32(min_length=0, max_length=0) == ''


@mark.unit_testing
def test_string_mother_base32_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.base32(min_length=min_length)


@mark.unit_testing
def test_string_mother_base32_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.base32(max_length=max_length)


@mark.unit_testing
def test_string_mother_base32_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.base32(min_length=-1)


@mark.unit_testing
def test_string_mother_base32_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.base32(min_length=0, max_length=-1)


@mark.unit_testing
def test_string_mother_base32_method_min_length_greater_than_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<8>>> must be lower than or equal to max_length <<<4>>>.'),
    ):
        StringMother.base32(min_length=8, max_length=4)


@mark.unit_testing
def test_string_mother_base32_method_range_without_valid_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='StringMother Base32 length range <<<1-7>>> must include a multiple of 8.',
    ):
        StringMother.base32(min_length=1, max_length=7)


@mark.unit_testing
def test_string_mother_base36_method_happy_path() -> None:
    value = StringMother.base36(min_length=128, max_length=128)

    assert len(value) == 128
    assert set(value) <= set('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ')


@mark.unit_testing
def test_string_mother_base56_method_happy_path() -> None:
    value = StringMother.base56(min_length=128, max_length=128)
    alphabet = 'abcdefghijkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789'

    assert len(value) == 128
    assert set(value) <= set(alphabet)


@mark.unit_testing
def test_string_mother_base58_method_happy_path() -> None:
    value = StringMother.base58(min_length=128, max_length=128)
    alphabet = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'

    assert len(value) == 128
    assert set(value) <= set(alphabet)


@mark.unit_testing
def test_string_mother_base64_method_happy_path() -> None:
    value = StringMother.base64()

    assert type(value) is str
    assert 4 <= len(value) <= 128
    assert len(value) % 4 == 0
    assert type(b64decode(s=value, validate=True)) is bytes


@mark.unit_testing
def test_string_mother_base64_method_exact_length() -> None:
    value = StringMother.base64(min_length=8, max_length=8)

    assert len(value) == 8
    assert type(b64decode(s=value, validate=True)) is bytes


@mark.unit_testing
def test_string_mother_base64_method_empty_value() -> None:
    assert StringMother.base64(min_length=0, max_length=0) == ''


@mark.unit_testing
def test_string_mother_base64_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.base64(min_length=min_length)


@mark.unit_testing
def test_string_mother_base64_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.base64(max_length=max_length)


@mark.unit_testing
def test_string_mother_base64_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.base64(min_length=-1)


@mark.unit_testing
def test_string_mother_base64_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.base64(min_length=0, max_length=-1)


@mark.unit_testing
def test_string_mother_base64_method_min_length_greater_than_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<8>>> must be lower than or equal to max_length <<<4>>>.'),
    ):
        StringMother.base64(min_length=8, max_length=4)


@mark.unit_testing
def test_string_mother_base64_method_range_without_valid_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='StringMother Base64 length range <<<1-3>>> must include a multiple of 4.',
    ):
        StringMother.base64(min_length=1, max_length=3)


@mark.unit_testing
def test_string_mother_numeric_method_happy_path() -> None:
    value = StringMother.numeric()

    assert type(value) is str
    assert value.isdigit()
    assert 1 <= len(value) <= 128


@mark.unit_testing
def test_string_mother_numeric_method_min_length_value() -> None:
    StringMother.numeric(min_length=0)


@mark.unit_testing
def test_string_mother_numeric_method_min_length_random_value() -> None:
    min_length = IntegerMother.positive()

    StringMother.numeric(min_length=min_length)


@mark.unit_testing
def test_string_mother_numeric_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.numeric(min_length=min_length)


@mark.unit_testing
def test_string_mother_numeric_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.numeric(max_length=max_length)


@mark.unit_testing
def test_string_mother_numeric_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.numeric(min_length=-1)


@mark.unit_testing
def test_string_mother_numeric_method_invalid_min_length_value() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.numeric(min_length=min_length)


@mark.unit_testing
def test_string_mother_numeric_method_max_length_value() -> None:
    StringMother.numeric(min_length=0, max_length=0)


@mark.unit_testing
def test_string_mother_numeric_method_min_length_max_length_value() -> None:
    StringMother.numeric(min_length=0, max_length=1)


@mark.unit_testing
def test_string_mother_numeric_method_max_length_random_value() -> None:
    max_length = IntegerMother.positive()

    StringMother.numeric(max_length=max_length)


@mark.unit_testing
def test_string_mother_numeric_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.numeric(max_length=-1)


@mark.unit_testing
def test_string_mother_numeric_method_invalid_max_length_value() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be a positive or zero integer.'),
    ):
        StringMother.numeric(max_length=max_length)


@mark.unit_testing
def test_string_mother_numeric_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=0, max=15)
    max_length = IntegerMother.create(min=16, max=32)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{max_length}>>> must be lower than or equal to max_length <<<{min_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.numeric(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_string_mother_not_trimmed_method_happy_path() -> None:
    value = StringMother.not_trimmed()

    assert type(value) is str
    assert len(value.strip()) != len(value)
    assert 2 <= len(value) <= 128


@mark.unit_testing
def test_string_mother_not_trimmed_method_min_length_value() -> None:
    StringMother.not_trimmed(min_length=2)


@mark.unit_testing
def test_string_mother_not_trimmed_method_min_length_random_value() -> None:
    min_length = IntegerMother.create(min=2, max=128)

    StringMother.not_trimmed(min_length=min_length)


@mark.unit_testing
def test_string_mother_not_trimmed_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.not_trimmed(min_length=min_length)


@mark.unit_testing
def test_string_mother_not_trimmed_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.not_trimmed(max_length=max_length)


@mark.unit_testing
def test_string_mother_not_trimmed_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<1>>> must be greater than or equal to <<<2>>>.'),
    ):
        StringMother.not_trimmed(min_length=1)


@mark.unit_testing
def test_string_mother_not_trimmed_method_invalid_min_length_value() -> None:
    min_length = IntegerMother.create(max=1)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be greater than or equal to <<<2>>>.'),
    ):
        StringMother.not_trimmed(min_length=min_length)


@mark.unit_testing
def test_string_mother_not_trimmed_method_max_length_random_value() -> None:
    max_length = IntegerMother.create(min=2)

    StringMother.not_trimmed(max_length=max_length)


@mark.unit_testing
def test_string_mother_not_trimmed_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<1>>> must be greater than or equal to <<<2>>>.'),
    ):
        StringMother.not_trimmed(max_length=1)


@mark.unit_testing
def test_string_mother_not_trimmed_method_invalid_max_length_value() -> None:
    max_length = IntegerMother.create(max=1)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother max_length <<<{max_length}>>> must be greater than or equal to <<<2>>>.'),
    ):
        StringMother.not_trimmed(max_length=max_length)


@mark.unit_testing
def test_string_mother_not_trimmed_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=2, max=15)
    max_length = IntegerMother.create(min=16, max=32)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother min_length <<<{max_length}>>> must be lower than or equal to max_length <<<{min_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.not_trimmed(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_string_mother_invalid_type_method_happy_path() -> None:
    assert type(StringMother.invalid_type()) is not str


@mark.unit_testing
def test_string_mother_invalid_value_method_happy_path() -> None:
    value = StringMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_string_mother_invalid_value_method_length_value() -> None:
    StringMother.invalid_value(length=1)


@mark.unit_testing
def test_string_mother_invalid_value_method_length_value_random() -> None:
    length = IntegerMother.create(min=IntegerMother.positive())

    StringMother.invalid_value(length=length)


@mark.unit_testing
def test_string_mother_invalid_value_method_length_value_negative() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.invalid_value(length=-1)


@mark.unit_testing
def test_string_mother_invalid_value_method_length_value_negative_random() -> None:
    length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringMother length <<<{length}>>> must be a positive or zero integer.'),
    ):
        StringMother.invalid_value(length=length)


@mark.unit_testing
def test_string_mother_invalid_value_method_invalid_length_type() -> None:
    length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother length <<<{length}>>> must be an integer. Got <<<{type(length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.invalid_value(length=length)


@mark.unit_testing
def test_string_mother_invalid_value_method_no_spaces() -> None:
    value = StringMother.invalid_value()

    assert value.strip() == value


@mark.unit_testing
def test_string_mother_kebab_case_method_happy_path() -> None:
    value = StringMother.kebab_case()

    assert type(value) is str
    assert 1 <= len(value) <= 128
    assert fullmatch(pattern=r'^[a-z0-9]+(?:-[a-z0-9]+)*$', string=value)


@mark.unit_testing
def test_string_mother_kebab_case_method_zero_length() -> None:
    assert StringMother.kebab_case(min_length=0, max_length=0) == ''


@mark.unit_testing
def test_string_mother_kebab_case_method_minimum_length() -> None:
    value = StringMother.kebab_case(min_length=1, max_length=1)

    assert type(value) is str
    assert len(value) == 1


@mark.unit_testing
def test_string_mother_kebab_case_method_exact_length() -> None:
    length = IntegerMother.positive()
    value = StringMother.kebab_case(min_length=length, max_length=length)

    assert type(value) is str
    assert len(value) == length


@mark.unit_testing
def test_string_mother_kebab_case_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.kebab_case(min_length=min_length)


@mark.unit_testing
def test_string_mother_kebab_case_method_invalid_min_length_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.kebab_case(min_length=-1)


@mark.unit_testing
def test_string_mother_kebab_case_method_invalid_max_length_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.kebab_case(max_length=-1)


@mark.unit_testing
def test_string_mother_kebab_case_method_min_length_greater_than_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<2>>> must be lower than or equal to max_length <<<1>>>.'),
    ):
        StringMother.kebab_case(min_length=2, max_length=1)


@mark.unit_testing
def test_string_mother_camel_case_method_happy_path() -> None:
    value = StringMother.camel_case()

    assert type(value) is str
    assert 1 <= len(value) <= 128
    assert fullmatch(pattern=r'^[a-z][a-z0-9]*(?:[A-Z][a-z0-9]*)*$', string=value)


@mark.unit_testing
def test_string_mother_camel_case_method_zero_length() -> None:
    assert StringMother.camel_case(min_length=0, max_length=0) == ''


@mark.unit_testing
def test_string_mother_camel_case_method_minimum_length() -> None:
    value = StringMother.camel_case(min_length=1, max_length=1)

    assert type(value) is str
    assert len(value) == 1


@mark.unit_testing
def test_string_mother_camel_case_method_exact_length() -> None:
    length = IntegerMother.positive()
    value = StringMother.camel_case(min_length=length, max_length=length)

    assert type(value) is str
    assert len(value) == length


@mark.unit_testing
def test_string_mother_camel_case_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.camel_case(min_length=min_length)


@mark.unit_testing
def test_string_mother_camel_case_method_invalid_min_length_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.camel_case(min_length=-1)


@mark.unit_testing
def test_string_mother_camel_case_method_invalid_max_length_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.camel_case(max_length=-1)


@mark.unit_testing
def test_string_mother_camel_case_method_min_length_greater_than_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<2>>> must be lower than or equal to max_length <<<1>>>.'),
    ):
        StringMother.camel_case(min_length=2, max_length=1)


@mark.unit_testing
def test_string_mother_pascal_case_method_happy_path() -> None:
    value = StringMother.pascal_case()

    assert type(value) is str
    assert 1 <= len(value) <= 128
    assert fullmatch(pattern=r'^[A-Z][a-z0-9]*(?:[A-Z][a-z0-9]*)*$', string=value)


@mark.unit_testing
def test_string_mother_pascal_case_method_zero_length() -> None:
    assert StringMother.pascal_case(min_length=0, max_length=0) == ''


@mark.unit_testing
def test_string_mother_pascal_case_method_minimum_length() -> None:
    value = StringMother.pascal_case(min_length=1, max_length=1)

    assert len(value) == 1
    assert value.isupper()


@mark.unit_testing
def test_string_mother_pascal_case_method_exact_length() -> None:
    length = IntegerMother.positive()
    value = StringMother.pascal_case(min_length=length, max_length=length)

    assert len(value) == length
    assert fullmatch(pattern=r'^[A-Z][a-z0-9]*(?:[A-Z][a-z0-9]*)*$', string=value)


@mark.unit_testing
def test_string_mother_snake_case_method_happy_path() -> None:
    value = StringMother.snake_case()

    assert type(value) is str
    assert 1 <= len(value) <= 128
    assert fullmatch(pattern=r'^[a-z0-9]+(?:_[a-z0-9]+)*$', string=value)


@mark.unit_testing
def test_string_mother_snake_case_method_zero_length() -> None:
    assert StringMother.snake_case(min_length=0, max_length=0) == ''


@mark.unit_testing
def test_string_mother_snake_case_method_minimum_length() -> None:
    value = StringMother.snake_case(min_length=1, max_length=1)

    assert type(value) is str
    assert len(value) == 1


@mark.unit_testing
def test_string_mother_snake_case_method_exact_length() -> None:
    length = IntegerMother.positive()
    value = StringMother.snake_case(min_length=length, max_length=length)

    assert type(value) is str
    assert len(value) == length


@mark.unit_testing
def test_string_mother_snake_case_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.snake_case(min_length=min_length)


@mark.unit_testing
def test_string_mother_snake_case_method_invalid_min_length_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.snake_case(min_length=-1)


@mark.unit_testing
def test_string_mother_snake_case_method_invalid_max_length_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.snake_case(max_length=-1)


@mark.unit_testing
def test_string_mother_snake_case_method_min_length_greater_than_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<2>>> must be lower than or equal to max_length <<<1>>>.'),
    ):
        StringMother.snake_case(min_length=2, max_length=1)


@mark.unit_testing
def test_string_mother_screaming_snake_case_method_happy_path() -> None:
    value = StringMother.screaming_snake_case()

    assert type(value) is str
    assert 1 <= len(value) <= 128
    assert fullmatch(pattern=r'^[A-Z0-9]+(?:_[A-Z0-9]+)*$', string=value)


@mark.unit_testing
def test_string_mother_screaming_snake_case_method_zero_length() -> None:
    assert StringMother.screaming_snake_case(min_length=0, max_length=0) == ''


@mark.unit_testing
def test_string_mother_screaming_snake_case_method_minimum_length() -> None:
    value = StringMother.screaming_snake_case(min_length=1, max_length=1)

    assert type(value) is str
    assert len(value) == 1


@mark.unit_testing
def test_string_mother_screaming_snake_case_method_exact_length() -> None:
    length = IntegerMother.positive()
    value = StringMother.screaming_snake_case(min_length=length, max_length=length)

    assert type(value) is str
    assert len(value) == length


@mark.unit_testing
def test_string_mother_screaming_snake_case_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringMother.screaming_snake_case(min_length=min_length)


@mark.unit_testing
def test_string_mother_screaming_snake_case_method_invalid_min_length_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.screaming_snake_case(min_length=-1)


@mark.unit_testing
def test_string_mother_screaming_snake_case_method_invalid_max_length_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        StringMother.screaming_snake_case(max_length=-1)


@mark.unit_testing
def test_string_mother_screaming_snake_case_method_min_length_greater_than_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='StringMother min_length <<<2>>> must be lower than or equal to max_length <<<1>>>.'),
    ):
        StringMother.screaming_snake_case(min_length=2, max_length=1)
