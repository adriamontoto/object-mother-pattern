from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import BooleanMother, IntegerMother, StringMother
from object_mother_pattern.mothers.people import PasswordMother
from object_mother_pattern.mothers.primitives.utils.alphabets import (
    ALPHABET_LOWERCASE_BASIC,
    SUPER_SPECIAL_CHARS,
)


@mark.unit_testing
def test_password_mother_create_method_happy_path() -> None:
    value = PasswordMother.create()

    assert type(value) is str
    assert len(value) == 12


@mark.unit_testing
def test_password_mother_create_method_with_value() -> None:
    value = PasswordMother.create()

    assert PasswordMother.create(value=value) == value


@mark.unit_testing
def test_password_mother_create_method_invalid_value_type() -> None:
    value = PasswordMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(value=value)


@mark.unit_testing
def test_password_mother_create_method_with_custom_counts() -> None:
    lowercase_count = IntegerMother.positive()
    uppercase_count = IntegerMother.positive()
    digits_count = IntegerMother.positive()
    special_characters_count = IntegerMother.positive()
    super_special_characters_count = IntegerMother.positive()
    length = (
        lowercase_count + uppercase_count + digits_count + special_characters_count + super_special_characters_count
    )

    value = PasswordMother.create(
        lowercase_count=lowercase_count,
        uppercase_count=uppercase_count,
        digits_count=digits_count,
        special_characters_count=special_characters_count,
        super_special_characters_count=super_special_characters_count,
    )

    assert type(value) is str
    assert len(value) == length


@mark.unit_testing
def test_password_mother_create_method_sample_size_greater_than_sequence_length() -> None:
    lowercase_count = IntegerMother.create(min=len(ALPHABET_LOWERCASE_BASIC) + 1)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PasswordMother sample_size <<<{lowercase_count}>>> must be lower than or equal to the sequence length <<<{len(ALPHABET_LOWERCASE_BASIC)}>>>.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(
            lowercase_count=lowercase_count,
            lowercase_alphabet=ALPHABET_LOWERCASE_BASIC,
            uppercase_count=0,
            digits_count=0,
            special_characters_count=0,
            super_special_characters_count=0,
            exclude_duplicates=True,
        )


@mark.unit_testing
def test_password_mother_create_method_sample_size_greater_than_sequence_length_with_duplicates() -> None:
    lowercase_count = IntegerMother.create(min=len(ALPHABET_LOWERCASE_BASIC))

    value = PasswordMother.create(
        lowercase_count=lowercase_count,
        lowercase_alphabet=ALPHABET_LOWERCASE_BASIC,
        uppercase_count=0,
        digits_count=0,
        special_characters_count=0,
        super_special_characters_count=0,
        exclude_duplicates=False,
    )

    assert type(value) is str
    assert len(value) == lowercase_count


@mark.unit_testing
def test_password_mother_create_method_invalid_lowercase_count_type() -> None:
    lowercase_count = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother lowercase_count <<<{lowercase_count}>>> must be an integer. Got <<<{type(lowercase_count).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(lowercase_count=lowercase_count)


@mark.unit_testing
def test_password_mother_create_method_invalid_uppercase_count_type() -> None:
    uppercase_count = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother uppercase_count <<<{uppercase_count}>>> must be an integer. Got <<<{type(uppercase_count).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(uppercase_count=uppercase_count)


@mark.unit_testing
def test_password_mother_create_method_invalid_digits_count_type() -> None:
    digits_count = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother digits_count <<<{digits_count}>>> must be an integer. Got <<<{type(digits_count).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(digits_count=digits_count)


@mark.unit_testing
def test_password_mother_create_method_invalid_special_characters_count_type() -> None:
    special_characters_count = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother special_characters_count <<<{special_characters_count}>>> must be an integer. Got <<<{type(special_characters_count).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(special_characters_count=special_characters_count)


@mark.unit_testing
def test_password_mother_create_method_invalid_super_special_characters_count_type() -> None:
    super_special_characters_count = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother super_special_characters_count <<<{super_special_characters_count}>>> must be an integer. Got <<<{type(super_special_characters_count).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(super_special_characters_count=super_special_characters_count)


@mark.unit_testing
def test_password_mother_create_method_invalid_lowercase_alphabet_type() -> None:
    lowercase_alphabet = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother lowercase_alphabet <<<{lowercase_alphabet}>>> must be a string. Got <<<{type(lowercase_alphabet).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(lowercase_alphabet=lowercase_alphabet)


@mark.unit_testing
def test_password_mother_create_method_invalid_uppercase_alphabet_type() -> None:
    uppercase_alphabet = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother uppercase_alphabet <<<{uppercase_alphabet}>>> must be a string. Got <<<{type(uppercase_alphabet).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(uppercase_alphabet=uppercase_alphabet)


@mark.unit_testing
def test_password_mother_create_method_invalid_digits_alphabet_type() -> None:
    digits_alphabet = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother digits_alphabet <<<{digits_alphabet}>>> must be a string. Got <<<{type(digits_alphabet).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(digits_alphabet=digits_alphabet)


@mark.unit_testing
def test_password_mother_create_method_invalid_special_characters_alphabet_type() -> None:
    special_characters_alphabet = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother special_characters_alphabet <<<{special_characters_alphabet}>>> must be a string. Got <<<{type(special_characters_alphabet).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(special_characters_alphabet=special_characters_alphabet)


@mark.unit_testing
def test_password_mother_create_method_invalid_super_special_characters_alphabet_type() -> None:
    super_special_characters_alphabet = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother super_special_characters_alphabet <<<{super_special_characters_alphabet}>>> must be a string. Got <<<{type(super_special_characters_alphabet).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(super_special_characters_alphabet=super_special_characters_alphabet)


@mark.unit_testing
def test_password_mother_create_method_invalid_exclude_duplicates_type() -> None:
    exclude_duplicates = BooleanMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother exclude_duplicates <<<{exclude_duplicates}>>> must be a boolean. Got <<<{type(exclude_duplicates).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(exclude_duplicates=exclude_duplicates)


@mark.unit_testing
def test_password_mother_create_method_negative_lowercase_count() -> None:
    lowercase_count = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PasswordMother lowercase_count <<<{lowercase_count}>>> must be a positive or zero integer.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(lowercase_count=lowercase_count)


@mark.unit_testing
def test_password_mother_create_method_negative_uppercase_count() -> None:
    uppercase_count = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PasswordMother uppercase_count <<<{uppercase_count}>>> must be a positive or zero integer.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(uppercase_count=uppercase_count)


@mark.unit_testing
def test_password_mother_create_method_negative_digits_count() -> None:
    digits_count = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PasswordMother digits_count <<<{digits_count}>>> must be a positive or zero integer.'),
    ):
        PasswordMother.create(digits_count=digits_count)


@mark.unit_testing
def test_password_mother_create_method_negative_special_characters_count() -> None:
    special_characters_count = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PasswordMother special_characters_count <<<{special_characters_count}>>> must be a positive or zero integer.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(special_characters_count=special_characters_count)


@mark.unit_testing
def test_password_mother_create_method_negative_super_special_characters_count() -> None:
    super_special_characters_count = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PasswordMother super_special_characters_count <<<{super_special_characters_count}>>> must be a positive or zero integer.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.create(super_special_characters_count=super_special_characters_count)


@mark.unit_testing
def test_password_mother_random_length_method_happy_path() -> None:
    min_length = IntegerMother.positive(max=16)
    max_length = IntegerMother.create(min=16, max=32)
    value = PasswordMother.random_length(min_length=min_length, max_length=max_length)

    assert type(value) is str
    assert min_length <= len(value) <= max_length


@mark.unit_testing
def test_password_mother_random_length_method_exclude_super_special() -> None:
    min_length = IntegerMother.positive(max=16)
    max_length = IntegerMother.create(min=16, max=32)
    value = PasswordMother.random_length(min_length=min_length, max_length=max_length, exclude_super_special=True)

    assert type(value) is str
    assert min_length <= len(value) <= max_length
    assert not any(char in value for char in SUPER_SPECIAL_CHARS)


@mark.unit_testing
def test_password_mother_random_length_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.random_length(min_length=min_length)


@mark.unit_testing
def test_password_mother_random_length_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.random_length(max_length=max_length)


@mark.unit_testing
def test_password_mother_random_length_method_min_length_less_than_or_equal_to_zero() -> None:
    min_length = IntegerMother.create(max=0)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PasswordMother min_length <<<{min_length}>>> must be a positive integer.'),
    ):
        PasswordMother.random_length(min_length=min_length)


@mark.unit_testing
def test_password_mother_random_length_method_max_length_less_than_or_equal_to_zero() -> None:
    max_length = IntegerMother.create(max=0)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PasswordMother max_length <<<{max_length}>>> must be a positive integer.'),
    ):
        PasswordMother.random_length(max_length=max_length)


@mark.unit_testing
def test_password_mother_random_length_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=16, max=32)
    max_length = IntegerMother.create(min=1, max=15)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PasswordMother min_length <<<{min_length}>>> must be lower than or equal to max_length <<<{max_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.random_length(min_length=min_length, max_length=max_length)


@mark.unit_testing
def test_password_mother_random_length_method_invalid_exclude_duplicates_type() -> None:
    exclude_duplicates = BooleanMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother exclude_duplicates <<<{exclude_duplicates}>>> must be a boolean. Got <<<{type(exclude_duplicates).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.random_length(exclude_duplicates=exclude_duplicates)


@mark.unit_testing
def test_password_mother_random_length_method_invalid_exclude_super_special_type() -> None:
    exclude_super_special = BooleanMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother exclude_super_special <<<{exclude_super_special}>>> must be a boolean. Got <<<{type(exclude_super_special).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.random_length(exclude_super_special=exclude_super_special)


@mark.unit_testing
def test_password_mother_of_length_method_happy_path() -> None:
    length = IntegerMother.positive()
    value = PasswordMother.of_length(length=length)

    assert type(value) is str
    assert len(value) == length


@mark.unit_testing
def test_password_mother_of_length_method_invalid_length_type() -> None:
    length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother length <<<{length}>>> must be an integer. Got <<<{type(length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.of_length(length=length)


@mark.unit_testing
def test_password_mother_of_length_method_invalid_exclude_super_special_type() -> None:
    exclude_super_special = BooleanMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother exclude_super_special <<<{exclude_super_special}>>> must be a boolean. Got <<<{type(exclude_super_special).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.of_length(length=IntegerMother.positive(), exclude_super_special=exclude_super_special)


@mark.unit_testing
def test_password_mother_of_length_method_invalid_exclude_duplicates_type() -> None:
    exclude_duplicates = BooleanMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PasswordMother exclude_duplicates <<<{exclude_duplicates}>>> must be a boolean. Got <<<{type(exclude_duplicates).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PasswordMother.of_length(length=IntegerMother.positive(), exclude_duplicates=exclude_duplicates)


@mark.unit_testing
def test_password_mother_of_length_method_length_less_than_or_equal_to_zero() -> None:
    length = IntegerMother.create(max=0)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PasswordMother length <<<{length}>>> must be a positive integer.'),
    ):
        PasswordMother.of_length(length=length)


@mark.unit_testing
def test_password_mother_of_length_method_exclude_super_special() -> None:
    length = IntegerMother.positive()
    value = PasswordMother.of_length(length=length, exclude_super_special=True)

    assert type(value) is str
    assert len(value) == length
    assert not any(char in value for char in SUPER_SPECIAL_CHARS)


@mark.unit_testing
def test_password_mother_invalid_type_method() -> None:
    value = PasswordMother.invalid_type()

    assert type(value) is not str


@mark.unit_testing
def test_password_mother_invalid_value_method() -> None:
    value = PasswordMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
