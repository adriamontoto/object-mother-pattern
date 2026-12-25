from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet.keys import SnakeCaseKeyValueObject

from object_mother_pattern.mothers import IntegerMother, StringMother
from object_mother_pattern.mothers.internet import SnakeCaseKeyMother


@mark.unit_testing
def test_snake_case_key_mother_create_method_happy_path() -> None:
    value = SnakeCaseKeyMother.create()

    assert type(value) is str
    assert 1 <= len(value) <= 64
    assert SnakeCaseKeyValueObject(value=value).value == value


@mark.unit_testing
def test_snake_case_key_mother_create_method_value() -> None:
    value = SnakeCaseKeyMother.create()

    assert SnakeCaseKeyMother.create(value=value) == value


@mark.unit_testing
def test_snake_case_key_mother_create_method_invalid_value_type() -> None:
    value = SnakeCaseKeyMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'SnakeCaseKeyMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        SnakeCaseKeyMother.create(value=value)


@mark.unit_testing
def test_snake_case_key_mother_create_method_invalid_value_format() -> None:
    value = SnakeCaseKeyMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'SnakeCaseKeyMother value <<<{value}>>> has invalid format. Only lowercase letters and digits separated by single underscores inside dot-separated segments are allowed.'),  # noqa: E501
    ):  # fmt: skip
        SnakeCaseKeyMother.create(value=value)


@mark.unit_testing
def test_snake_case_key_mother_create_method_min_length_and_max_length() -> None:
    min_length = IntegerMother.create(min=1, max=32)
    max_length = IntegerMother.create(min=32, max=128)
    value = SnakeCaseKeyMother.create(min_length=min_length, max_length=max_length)

    assert type(value) is str
    assert min_length <= len(value) <= max_length
    assert SnakeCaseKeyValueObject(value=value).value == value


@mark.unit_testing
def test_snake_case_key_mother_create_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'SnakeCaseKeyMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        SnakeCaseKeyMother.create(min_length=min_length)


@mark.unit_testing
def test_snake_case_key_mother_create_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'SnakeCaseKeyMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        SnakeCaseKeyMother.create(max_length=max_length)


@mark.unit_testing
def test_snake_case_key_mother_create_method_min_length_less_than_one() -> None:
    min_length = IntegerMother.create(min=-100, max=0)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'SnakeCaseKeyMother min_length <<<{min_length}>>> must be a positive integer.'),
    ):
        SnakeCaseKeyMother.create(min_length=min_length)


@mark.unit_testing
def test_snake_case_key_mother_create_method_max_length_less_than_one() -> None:
    max_length = IntegerMother.create(min=-100, max=0)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'SnakeCaseKeyMother max_length <<<{max_length}>>> must be a positive integer.'),
    ):
        SnakeCaseKeyMother.create(max_length=max_length)


@mark.unit_testing
def test_snake_case_key_mother_create_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=1, max=31)
    max_length = IntegerMother.create(min=32, max=64)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'SnakeCaseKeyMother min_length <<<{max_length}>>> must be lower than or equal to max_length <<<{min_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        SnakeCaseKeyMother.create(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_snake_case_key_mother_of_length_method() -> None:
    length = IntegerMother.create(min=1, max=64)
    value = SnakeCaseKeyMother.of_length(length=length)

    assert type(value) is str
    assert len(value) == length
    assert SnakeCaseKeyValueObject(value=value).value == value


@mark.unit_testing
def test_snake_case_key_mother_of_length_method_single_character() -> None:
    value = SnakeCaseKeyMother.of_length(length=1)

    assert type(value) is str
    assert len(value) == 1
    assert SnakeCaseKeyValueObject(value=value).value == value


@mark.unit_testing
def test_snake_case_key_mother_of_length_method_invalid_length_type() -> None:
    length = StringMother.invalid_type(remove_types=(int,))

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'SnakeCaseKeyMother min_length <<<{length}>>> must be an integer. Got <<<{type(length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        SnakeCaseKeyMother.of_length(length=length)


@mark.unit_testing
def test_snake_case_key_mother_of_length_method_length_less_than_one() -> None:
    length = IntegerMother.create(min=-100, max=0)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'SnakeCaseKeyMother min_length <<<{length}>>> must be a positive integer.'),
    ):
        SnakeCaseKeyMother.of_length(length=length)


@mark.unit_testing
def test_snake_case_key_mother_invalid_type_method() -> None:
    assert type(SnakeCaseKeyMother.invalid_type()) is not str


@mark.unit_testing
def test_snake_case_key_mother_invalid_value_method() -> None:
    value = SnakeCaseKeyMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_snake_case_key_mother_invalid_value_method_is_rejected_by_value_object() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=r'(?s)SnakeCaseKeyValueObject value <<<.*>>> has invalid format\. Only lowercase letters and digits separated by single underscores inside dot-separated segments are allowed\.',  # noqa: E501
    ):
        SnakeCaseKeyValueObject(value=SnakeCaseKeyMother.invalid_value())
