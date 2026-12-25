from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother


@mark.unit_testing
def test_integer_mother_create_method_happy_path() -> None:
    value = IntegerMother.create()

    assert type(value) is int
    assert -100 <= value <= 100


@mark.unit_testing
def test_integer_mother_create_method_value() -> None:
    value = IntegerMother.create()

    assert IntegerMother.create(value=value) == value


@mark.unit_testing
def test_integer_mother_create_method_invalid_value_type() -> None:
    value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IntegerMother value <<<{value}>>> must be an integer. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.create(value=value)


@mark.unit_testing
def test_integer_mother_create_method_same_min_max() -> None:
    value = IntegerMother.create()

    assert IntegerMother.create(min=value, max=value) == value


@mark.unit_testing
def test_integer_mother_create_method_invalid_max_type() -> None:
    max_value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IntegerMother max <<<{max_value}>>> must be an integer. Got <<<{type(max_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.create(max=max_value)


@mark.unit_testing
def test_integer_mother_create_method_invalid_min_type() -> None:
    min_value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IntegerMother min <<<{min_value}>>> must be an integer. Got <<<{type(min_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.create(min=min_value)


@mark.unit_testing
def test_integer_mother_create_method_min_greater_than_max() -> None:
    min_value = IntegerMother.negative()
    max_value = IntegerMother.positive()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'IntegerMother min <<<{max_value}>>> must be lower than or equal to max <<<{min_value}>>>.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.create(min=max_value, max=min_value)


@mark.unit_testing
def test_integer_mother_positive_method_happy_path() -> None:
    value = IntegerMother.positive()

    assert type(value) is int
    assert 0 < value <= 100


@mark.unit_testing
def test_integer_mother_positive_method_invalid_max_type() -> None:
    max_value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IntegerMother max <<<{max_value}>>> must be an integer. Got <<<{type(max_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.positive(max=max_value)


@mark.unit_testing
def test_integer_mother_positive_method_max_value() -> None:
    IntegerMother.positive(max=1)


@mark.unit_testing
def test_integer_mother_positive_method_max_random_value() -> None:
    max_value = IntegerMother.positive()

    IntegerMother.positive(max=max_value)


@mark.unit_testing
def test_integer_mother_positive_method_max_not_greater_than_zero_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='IntegerMother min <<<1>>> must be lower than or equal to max <<<0>>>.'),
    ):
        IntegerMother.positive(max=0)


@mark.unit_testing
def test_integer_mother_positive_method_max_not_greater_than_zero_random_value() -> None:
    max_value = IntegerMother.negative_or_zero()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'IntegerMother min <<<1>>> must be lower than or equal to max <<<{max_value}>>>.'),
    ):
        IntegerMother.positive(max=max_value)


@mark.unit_testing
def test_integer_mother_positive_or_zero_method_happy_path() -> None:
    value = IntegerMother.positive_or_zero()

    assert type(value) is int
    assert 0 <= value <= 100


@mark.unit_testing
def test_integer_mother_positive_or_zero_method_invalid_max_type() -> None:
    value = IntegerMother.negative()

    assert type(value) is int
    assert -100 <= value < 0


@mark.unit_testing
def test_integer_mother_negative_method_invalid_min_type() -> None:
    min_value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IntegerMother min <<<{min_value}>>> must be an integer. Got <<<{type(min_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.negative(min=min_value)


@mark.unit_testing
def test_integer_mother_negative_method_min_value() -> None:
    IntegerMother.negative(min=-1)


@mark.unit_testing
def test_integer_mother_negative_method_min_random_value() -> None:
    min_value = IntegerMother.negative()

    IntegerMother.negative(min=min_value)


@mark.unit_testing
def test_integer_mother_negative_method_min_greater_than_zero() -> None:
    min_value = IntegerMother.positive_or_zero()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'IntegerMother min <<<{min_value}>>> must be lower than or equal to max <<<-1>>>.'),
    ):
        IntegerMother.negative(min=min_value)


@mark.unit_testing
def test_integer_mother_negative_or_zero_method_happy_path() -> None:
    value = IntegerMother.negative_or_zero()

    assert type(value) is int
    assert -100 <= value <= 0


@mark.unit_testing
def test_integer_mother_negative_or_zero_method_invalid_min_type() -> None:
    min_value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IntegerMother min <<<{min_value}>>> must be an integer. Got <<<{type(min_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.negative_or_zero(min=min_value)


@mark.unit_testing
def test_integer_mother_negative_or_zero_method_min_value() -> None:
    IntegerMother.negative_or_zero(min=-1)


@mark.unit_testing
def test_integer_mother_negative_or_zero_method_min_random_value() -> None:
    min_value = IntegerMother.negative_or_zero()

    IntegerMother.negative_or_zero(min=min_value)


@mark.unit_testing
def test_integer_mother_even_method_happy_path() -> None:
    value = IntegerMother.even()

    assert type(value) is int
    assert value % 2 == 0


@mark.unit_testing
def test_integer_mother_even_method_value() -> None:
    assert IntegerMother.even(value=2) == 2


@mark.unit_testing
def test_integer_mother_even_method_invalid_value_type() -> None:
    value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IntegerMother value <<<{value}>>> must be an integer. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.even(value=value)


@mark.unit_testing
def test_integer_mother_even_method_odd_value() -> None:
    value = IntegerMother.odd()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'IntegerMother value <<<{value}>>> must be an even number.'),
    ):
        IntegerMother.even(value=value)


@mark.unit_testing
def test_integer_mother_odd_method_happy_path() -> None:
    value = IntegerMother.odd()

    assert type(value) is int
    assert value % 2 != 0


@mark.unit_testing
def test_integer_mother_odd_method_value() -> None:
    assert IntegerMother.odd(value=1) == 1


@mark.unit_testing
def test_integer_mother_odd_method_invalid_value_type() -> None:
    value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IntegerMother value <<<{value}>>> must be an integer. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.odd(value=value)


@mark.unit_testing
def test_integer_mother_odd_method_even_value() -> None:
    value = IntegerMother.even()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'IntegerMother value <<<{value}>>> must be an odd number.'),
    ):
        IntegerMother.odd(value=value)


@mark.unit_testing
def test_integer_mother_out_of_range_method_happy_path() -> None:
    min_value = IntegerMother.negative()
    max_value = IntegerMother.positive()

    value = IntegerMother.out_of_range(min=min_value, max=max_value)

    assert type(value) is int
    assert value < min_value or value > max_value
    assert value != min_value and value != max_value


@mark.unit_testing
def test_integer_mother_out_of_range_method_invalid_min_type() -> None:
    min_value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IntegerMother min <<<{min_value}>>> must be an integer. Got <<<{type(min_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.out_of_range(min=min_value)


@mark.unit_testing
def test_integer_mother_out_of_range_method_invalid_max_type() -> None:
    max_value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IntegerMother max <<<{max_value}>>> must be an integer. Got <<<{type(max_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.out_of_range(max=max_value)


@mark.unit_testing
def test_integer_mother_out_of_range_method_min_greater_than_max() -> None:
    min_value = IntegerMother.positive()
    max_value = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'IntegerMother min <<<{min_value}>>> must be lower than or equal to max <<<{max_value}>>>.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.out_of_range(min=min_value, max=max_value)


@mark.unit_testing
def test_integer_mother_out_of_range_method_invalid_range_type() -> None:
    range_value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IntegerMother range <<<{range_value}>>> must be an integer. Got <<<{type(range_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IntegerMother.out_of_range(range=range_value)


@mark.unit_testing
def test_integer_mother_out_of_range_method_negative_range_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='IntegerMother range <<<0>>> must be a positive integer.'),
    ):
        IntegerMother.out_of_range(range=0)


@mark.unit_testing
def test_integer_mother_out_of_range_method_negative_random_range_value() -> None:
    range_value = IntegerMother.negative_or_zero()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'IntegerMother range <<<{range_value}>>> must be a positive integer.'),
    ):
        IntegerMother.out_of_range(range=range_value)


@mark.unit_testing
def test_integer_mother_create_method_invalid_type() -> None:
    assert type(IntegerMother.invalid_type()) is not int
