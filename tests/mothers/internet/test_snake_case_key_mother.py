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
    with assert_raises(
        expected_exception=TypeError,
        match='SnakeCaseKeyMother value must be a string.',
    ):
        SnakeCaseKeyMother.create(value=SnakeCaseKeyMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='SnakeCaseKeyMother min_length must be an integer.',
    ):
        SnakeCaseKeyMother.create(min_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_snake_case_key_mother_create_method_invalid_max_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='SnakeCaseKeyMother max_length must be an integer.',
    ):
        SnakeCaseKeyMother.create(max_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_snake_case_key_mother_create_method_min_length_less_than_one() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='SnakeCaseKeyMother min_length must be greater than or equal to 1.',
    ):
        SnakeCaseKeyMother.create(min_length=IntegerMother.create(min=-100, max=0))


@mark.unit_testing
def test_snake_case_key_mother_create_method_max_length_less_than_one() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='SnakeCaseKeyMother max_length must be greater than or equal to 1.',
    ):
        SnakeCaseKeyMother.create(max_length=IntegerMother.create(min=-100, max=0))


@mark.unit_testing
def test_snake_case_key_mother_create_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=1, max=31)
    max_length = IntegerMother.create(min=32, max=64)

    with assert_raises(
        expected_exception=ValueError,
        match='SnakeCaseKeyMother min_length must be less than or equal to max_length.',
    ):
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
    with assert_raises(
        expected_exception=TypeError,
        match='SnakeCaseKeyMother min_length must be an integer.',
    ):
        SnakeCaseKeyMother.of_length(length=StringMother.invalid_type(remove_types=(int,)))


@mark.unit_testing
def test_snake_case_key_mother_of_length_method_length_less_than_one() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='SnakeCaseKeyMother min_length must be greater than or equal to 1.',
    ):
        SnakeCaseKeyMother.of_length(length=IntegerMother.create(min=-100, max=0))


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
        match=(
            r'(?s)SnakeCaseKeyValueObject value <<<.*>>> has invalid format\. Only lowercase letters and digits '
            r'separated by single underscores inside dot-separated segments are allowed\.'
        ),
    ):
        SnakeCaseKeyValueObject(value=SnakeCaseKeyMother.invalid_value())
