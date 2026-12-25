from re import Pattern, compile as re_compile

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet.keys import KebabCaseKeyValueObject, SnakeCaseKeyValueObject

from object_mother_pattern.mothers import IntegerMother, StringMother
from object_mother_pattern.mothers.internet import KeyMother

_KEY_REGEX: Pattern[str] = re_compile(pattern=r'^[a-z0-9]+(?:[.-][a-z0-9]+)*$')


@mark.unit_testing
def test_key_mother_create_method_happy_path() -> None:
    value = KeyMother.create()

    assert type(value) is str
    assert 3 <= len(value) <= 64
    assert _KEY_REGEX.fullmatch(string=value) is not None


@mark.unit_testing
def test_key_mother_create_method_value() -> None:
    value = KeyMother.create()

    assert KeyMother.create(value=value) == value


@mark.unit_testing
def test_key_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='KeyMother value must be a string.',
    ):
        KeyMother.create(value=KeyMother.invalid_type())


@mark.unit_testing
def test_key_mother_create_method_min_length_and_max_length() -> None:
    min_length = IntegerMother.create(min=1, max=32)
    max_length = IntegerMother.create(min=32, max=128)
    value = KeyMother.create(min_length=min_length, max_length=max_length)

    assert type(value) is str
    assert min_length <= len(value) <= max_length
    assert _KEY_REGEX.fullmatch(string=value) is not None


@mark.unit_testing
def test_key_mother_create_method_invalid_min_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='KeyMother min_length must be an integer.',
    ):
        KeyMother.create(min_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_key_mother_create_method_invalid_max_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='KeyMother max_length must be an integer.',
    ):
        KeyMother.create(max_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_key_mother_create_method_min_length_less_than_one() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='KeyMother min_length must be greater than or equal to 1.',
    ):
        KeyMother.create(min_length=IntegerMother.create(min=-100, max=0))


@mark.unit_testing
def test_key_mother_create_method_max_length_less_than_one() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='KeyMother max_length must be greater than or equal to 1.',
    ):
        KeyMother.create(max_length=IntegerMother.create(min=-100, max=0))


@mark.unit_testing
def test_key_mother_create_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=1, max=31)
    max_length = IntegerMother.create(min=32, max=64)

    with assert_raises(
        expected_exception=ValueError,
        match='KeyMother min_length must be less than or equal to max_length.',
    ):
        KeyMother.create(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_key_mother_of_length_method() -> None:
    length = IntegerMother.create(min=1, max=64)
    value = KeyMother.of_length(length=length)

    assert type(value) is str
    assert len(value) == length
    assert _KEY_REGEX.fullmatch(string=value) is not None


@mark.unit_testing
def test_key_mother_of_length_method_single_character() -> None:
    value = KeyMother.of_length(length=1)

    assert type(value) is str
    assert len(value) == 1
    assert _KEY_REGEX.fullmatch(string=value) is not None


@mark.unit_testing
def test_key_mother_of_length_method_invalid_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='KeyMother min_length must be an integer.',
    ):
        KeyMother.of_length(length=StringMother.invalid_type(remove_types=(int,)))


@mark.unit_testing
def test_key_mother_snake_case_method_happy_path() -> None:
    value = KeyMother.snake_case()

    assert type(value) is str
    assert 1 <= len(value) <= 64
    assert SnakeCaseKeyValueObject(value=value).value == value


@mark.unit_testing
def test_key_mother_snake_case_method_min_length_and_max_length() -> None:
    min_length = IntegerMother.create(min=1, max=32)
    max_length = IntegerMother.create(min=32, max=128)
    value = KeyMother.snake_case(min_length=min_length, max_length=max_length)

    assert type(value) is str
    assert min_length <= len(value) <= max_length
    assert SnakeCaseKeyValueObject(value=value).value == value


@mark.unit_testing
def test_key_mother_snake_case_method_single_character() -> None:
    value = KeyMother.snake_case(min_length=1, max_length=1)

    assert type(value) is str
    assert len(value) == 1
    assert SnakeCaseKeyValueObject(value=value).value == value


@mark.unit_testing
def test_key_mother_snake_case_method_invalid_min_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='KeyMother min_length must be an integer.',
    ):
        KeyMother.snake_case(min_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_key_mother_snake_case_method_invalid_max_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='KeyMother max_length must be an integer.',
    ):
        KeyMother.snake_case(max_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_key_mother_snake_case_method_min_length_less_than_one() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='KeyMother min_length must be greater than or equal to 1.',
    ):
        KeyMother.snake_case(min_length=IntegerMother.create(min=-100, max=0))


@mark.unit_testing
def test_key_mother_snake_case_method_max_length_less_than_one() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='KeyMother max_length must be greater than or equal to 1.',
    ):
        KeyMother.snake_case(max_length=IntegerMother.create(min=-100, max=0))


@mark.unit_testing
def test_key_mother_snake_case_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=1, max=31)
    max_length = IntegerMother.create(min=32, max=64)

    with assert_raises(
        expected_exception=ValueError,
        match='KeyMother min_length must be less than or equal to max_length.',
    ):
        KeyMother.snake_case(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_key_mother_kebab_case_method_happy_path() -> None:
    value = KeyMother.kebab_case()

    assert type(value) is str
    assert 1 <= len(value) <= 64
    assert KebabCaseKeyValueObject(value=value).value == value


@mark.unit_testing
def test_key_mother_kebab_case_method_min_length_and_max_length() -> None:
    min_length = IntegerMother.create(min=1, max=32)
    max_length = IntegerMother.create(min=32, max=128)
    value = KeyMother.kebab_case(min_length=min_length, max_length=max_length)

    assert type(value) is str
    assert min_length <= len(value) <= max_length
    assert KebabCaseKeyValueObject(value=value).value == value


@mark.unit_testing
def test_key_mother_kebab_case_method_single_character() -> None:
    value = KeyMother.kebab_case(min_length=1, max_length=1)

    assert type(value) is str
    assert len(value) == 1
    assert KebabCaseKeyValueObject(value=value).value == value


@mark.unit_testing
def test_key_mother_kebab_case_method_invalid_min_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='KeyMother min_length must be an integer.',
    ):
        KeyMother.kebab_case(min_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_key_mother_kebab_case_method_invalid_max_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='KeyMother max_length must be an integer.',
    ):
        KeyMother.kebab_case(max_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_key_mother_kebab_case_method_min_length_less_than_one() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='KeyMother min_length must be greater than or equal to 1.',
    ):
        KeyMother.kebab_case(min_length=IntegerMother.create(min=-100, max=0))


@mark.unit_testing
def test_key_mother_kebab_case_method_max_length_less_than_one() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='KeyMother max_length must be greater than or equal to 1.',
    ):
        KeyMother.kebab_case(max_length=IntegerMother.create(min=-100, max=0))


@mark.unit_testing
def test_key_mother_kebab_case_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=1, max=31)
    max_length = IntegerMother.create(min=32, max=64)

    with assert_raises(
        expected_exception=ValueError,
        match='KeyMother min_length must be less than or equal to max_length.',
    ):
        KeyMother.kebab_case(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_key_mother_invalid_type_method() -> None:
    assert type(KeyMother.invalid_type()) is not str


@mark.unit_testing
def test_key_mother_invalid_value_method() -> None:
    value = KeyMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
