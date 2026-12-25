from re import escape, fullmatch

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
    value = UsernameMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UsernameMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UsernameMother.create(value=value)


@mark.unit_testing
def test_username_mother_create_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UsernameMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UsernameMother.create(min_length=min_length)


@mark.unit_testing
def test_username_mother_create_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UsernameMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UsernameMother.create(max_length=max_length)


@mark.unit_testing
def test_username_mother_create_method_invalid_separator_type() -> None:
    separators = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UsernameMother separators <<<{separators}>>> must be a string. Got <<<{type(separators).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UsernameMother.create(separators=separators)


@mark.unit_testing
def test_username_mother_create_method_min_length_less_than_one() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UsernameMother min_length <<<{min_length}>>> must be a positive integer.'),
    ):
        UsernameMother.create(min_length=min_length)


@mark.unit_testing
def test_username_mother_create_method_max_length_less_than_one() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UsernameMother max_length <<<{max_length}>>> must be a positive integer.'),
    ):
        UsernameMother.create(max_length=max_length)


@mark.unit_testing
def test_username_mother_create_method_min_length_greater_than_max_length() -> None:
    min_value = IntegerMother.create(min=1, max=16)
    max_value = IntegerMother.create(min=17, max=32)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UsernameMother min_length <<<{max_value}>>> must be lower than or equal to max_length <<<{min_value}>>>.'),  # noqa: E501
    ):  # fmt: skip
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


@mark.unit_testing
def test_username_mother_create_method_empty_separators() -> None:
    value = UsernameMother.create(min_length=60, max_length=60, separators='')

    assert len(value) == 60
    assert value.isalnum()


@mark.unit_testing
def test_username_mother_create_method_only_lowercase_alphanumeric_and_separators() -> None:
    value = UsernameMother.create(separators='_')

    assert fullmatch(pattern=r'[a-z0-9_]+', string=value)
