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
    with assert_raises(
        expected_exception=TypeError,
        match='IntegerMother value must be an integer.',
    ):
        IntegerMother.create(value=IntegerMother.invalid_type())


@mark.unit_testing
def test_integer_mother_create_method_same_min_max() -> None:
    value = IntegerMother.create()

    assert IntegerMother.create(min=value, max=value) == value


@mark.unit_testing
def test_integer_mother_create_method_invalid_max_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='IntegerMother max value must be an integer.',
    ):
        IntegerMother.create(max=IntegerMother.invalid_type())


@mark.unit_testing
def test_integer_mother_create_method_invalid_min_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='IntegerMother min value must be an integer.',
    ):
        IntegerMother.create(min=IntegerMother.invalid_type())


@mark.unit_testing
def test_integer_mother_create_method_min_greater_than_max() -> None:
    min_value = IntegerMother.negative()
    max_value = IntegerMother.positive()

    with assert_raises(
        expected_exception=ValueError,
        match='IntegerMother min value must be less than or equal to max value.',
    ):
        IntegerMother.create(min=max_value, max=min_value)


@mark.unit_testing
def test_integer_mother_positive_method_happy_path() -> None:
    value = IntegerMother.positive()

    assert type(value) is int
    assert 0 < value <= 100


@mark.unit_testing
def test_integer_mother_positive_method_invalid_max_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='IntegerMother max value must be an integer.',
    ):
        IntegerMother.positive(max=IntegerMother.invalid_type())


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
        match='IntegerMother min value must be less than or equal to max value.',
    ):
        IntegerMother.positive(max=0)


@mark.unit_testing
def test_integer_mother_positive_method_max_not_greater_than_zero_random_value() -> None:
    max_value = IntegerMother.negative_or_zero()

    with assert_raises(
        expected_exception=ValueError,
        match='IntegerMother min value must be less than or equal to max value.',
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
    with assert_raises(
        expected_exception=TypeError,
        match='IntegerMother min value must be an integer.',
    ):
        IntegerMother.negative(min=IntegerMother.invalid_type())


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
        match='IntegerMother min value must be less than or equal to max value.',
    ):
        IntegerMother.negative(min=min_value)


@mark.unit_testing
def test_integer_mother_negative_or_zero_method_happy_path() -> None:
    value = IntegerMother.negative_or_zero()

    assert type(value) is int
    assert -100 <= value <= 0


@mark.unit_testing
def test_integer_mother_negative_or_zero_method_invalid_min_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='IntegerMother min value must be an integer.',
    ):
        IntegerMother.negative_or_zero(min=IntegerMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='IntegerMother value must be an integer.',
    ):
        IntegerMother.even(value=IntegerMother.invalid_type())


@mark.unit_testing
def test_integer_mother_even_method_odd_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='IntegerMother value must be even.',
    ):
        IntegerMother.even(value=IntegerMother.odd())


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
    with assert_raises(
        expected_exception=TypeError,
        match='IntegerMother value must be an integer.',
    ):
        IntegerMother.odd(value=IntegerMother.invalid_type())


@mark.unit_testing
def test_integer_mother_odd_method_even_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='IntegerMother value must be odd.',
    ):
        IntegerMother.odd(value=IntegerMother.even())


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
    with assert_raises(
        expected_exception=TypeError,
        match='IntegerMother min value must be an integer.',
    ):
        IntegerMother.out_of_range(min=IntegerMother.invalid_type())


@mark.unit_testing
def test_integer_mother_out_of_range_method_invalid_max_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='IntegerMother max value must be an integer.',
    ):
        IntegerMother.out_of_range(max=IntegerMother.invalid_type())


@mark.unit_testing
def test_integer_mother_out_of_range_method_min_greater_than_max() -> None:
    min_value = IntegerMother.positive()
    max_value = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match='IntegerMother min value must be less than or equal to max value.',
    ):
        IntegerMother.out_of_range(min=min_value, max=max_value)


@mark.unit_testing
def test_integer_mother_out_of_range_method_invalid_range_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='IntegerMother range must be an integer.',
    ):
        IntegerMother.out_of_range(range=IntegerMother.invalid_type())


@mark.unit_testing
def test_integer_mother_out_of_range_method_negative_range_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='IntegerMother range must be greater than 0.',
    ):
        IntegerMother.out_of_range(range=0)


@mark.unit_testing
def test_integer_mother_out_of_range_method_negative_random_range_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='IntegerMother range must be greater than 0.',
    ):
        IntegerMother.out_of_range(range=IntegerMother.negative_or_zero())


@mark.unit_testing
def test_integer_mother_create_method_invalid_type() -> None:
    assert type(IntegerMother.invalid_type()) is not int
