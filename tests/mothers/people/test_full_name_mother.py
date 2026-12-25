from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother, StringCase, StringMother
from object_mother_pattern.mothers.people import FullNameMother


@mark.unit_testing
def test_full_name_mother_create_method_happy_path() -> None:
    value = FullNameMother.create()

    assert type(value) is str
    assert 3 <= len(value) <= 128


@mark.unit_testing
def test_full_name_mother_create_method_name_has_trailing_spaces() -> None:
    value = FullNameMother.create()

    assert value.strip() == value


@mark.unit_testing
def test_full_name_mother_create_method_value() -> None:
    value = FullNameMother.create()

    assert FullNameMother.create(value=value) == value


@mark.unit_testing
def test_full_name_mother_create_method_invalid_value_type() -> None:
    value = FullNameMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FullNameMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FullNameMother.create(value=value)


@mark.unit_testing
def test_full_name_mother_create_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FullNameMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FullNameMother.create(min_length=min_length)


@mark.unit_testing
def test_full_name_mother_create_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FullNameMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FullNameMother.create(max_length=max_length)


@mark.unit_testing
def test_full_name_mother_create_method_min_length_less_than_one() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'FullNameMother min_length <<<{min_length}>>> must be a positive integer.'),
    ):
        FullNameMother.create(min_length=min_length)


@mark.unit_testing
def test_full_name_mother_create_method_max_length_less_than_one() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'FullNameMother max_length <<<{max_length}>>> must be a positive integer.'),
    ):
        FullNameMother.create(max_length=max_length)


@mark.unit_testing
def test_full_name_mother_create_method_min_length_greater_than_max_length() -> None:
    min_value = IntegerMother.create(min=1, max=1024)
    max_value = IntegerMother.create(min=1025, max=2048)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'FullNameMother min_length <<<{max_value}>>> must be lower than or equal to max_length <<<{min_value}>>>.'),  # noqa: E501
    ):  # fmt: skip
        FullNameMother.create(min_length=max_value, max_length=min_value)


@mark.unit_testing
def test_full_name_mother_create_method_case_lowercase() -> None:
    value = FullNameMother.create(string_case=StringCase.LOWERCASE)

    assert value.islower()


@mark.unit_testing
def test_full_name_mother_create_method_case_uppercase() -> None:
    value = FullNameMother.create(string_case=StringCase.UPPERCASE)

    assert value.isupper()


@mark.unit_testing
def test_full_name_mother_create_method_case_mixed() -> None:
    value = FullNameMother.create(string_case=StringCase.MIXEDCASE)

    assert all(char.islower() or char.isupper() or char.isspace() or char == '.' for char in value)


@mark.unit_testing
def test_full_name_mother_create_method_invalid_full_name_case_type() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FullNameMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FullNameMother.create(string_case=string_case)


@mark.unit_testing
def test_full_name_mother_create_method_string_case_string_value() -> None:
    value = FullNameMother.create(string_case='uppercase')

    assert value == value.upper()


@mark.unit_testing
def test_full_name_mother_of_length_method() -> None:
    length = IntegerMother.create(min=1, max=128)
    value = FullNameMother.of_length(length=length)

    assert type(value) is str
    assert len(value) == length


@mark.unit_testing
def test_full_name_mother_invalid_type_method() -> None:
    assert type(FullNameMother.invalid_type()) is not str


@mark.unit_testing
def test_full_name_mother_invalid_value_method() -> None:
    value = FullNameMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
