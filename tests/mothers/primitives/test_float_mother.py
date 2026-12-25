from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import FloatMother, IntegerMother


@mark.unit_testing
def test_float_mother_create_method_happy_path() -> None:
    value = FloatMother.create()

    assert type(value) is float
    assert -1 <= value <= 1
    assert 0 <= len(str(value).split('.')[1]) <= 10


@mark.unit_testing
def test_float_mother_create_method_value() -> None:
    value = FloatMother.create()

    assert FloatMother.create(value=value) == value


@mark.unit_testing
def test_float_mother_create_method_invalid_value_type() -> None:
    value = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother value <<<{value}>>> must be an integer or float. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.create(value=value)


@mark.unit_testing
def test_float_mother_create_method_same_min_max() -> None:
    decimal_number = IntegerMother.create(min=0, max=10)
    value = FloatMother.create(decimals=decimal_number)

    assert FloatMother.create(min=value, max=value, decimals=decimal_number) == value


@mark.unit_testing
def test_float_mother_create_method_invalid_min_type() -> None:
    min_value = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother min <<<{min_value}>>> must be an integer or float. Got <<<{type(min_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.create(min=min_value)


@mark.unit_testing
def test_float_mother_create_method_invalid_max_type() -> None:
    max_value = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother max <<<{max_value}>>> must be an integer or float. Got <<<{type(max_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.create(max=max_value)


@mark.unit_testing
def test_float_mother_create_method_invalid_decimals_type() -> None:
    decimals = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother decimals <<<{decimals}>>> must be an integer. Got <<<{type(decimals).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.create(decimals=decimals)


@mark.unit_testing
def test_float_mother_create_method_min_greater_than_max() -> None:
    min_value = IntegerMother.negative()
    max_value = IntegerMother.positive()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'FloatMother min <<<{max_value}>>> must be lower than or equal to max <<<{min_value}>>>.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.create(min=max_value, max=min_value)


@mark.unit_testing
def test_float_mother_create_method_min_decimals_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother decimals <<<-1>>> must be a positive or zero integer.'),
    ):
        FloatMother.create(decimals=-1)


@mark.unit_testing
def test_float_mother_create_method_negative_decimals_random_value() -> None:
    decimals = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'FloatMother decimals <<<{decimals}>>> must be a positive or zero integer.'),
    ):
        FloatMother.create(decimals=decimals)


@mark.unit_testing
def test_float_mother_create_method_max_decimal_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother decimals <<<11>>> must be lower than or equal to <<<10>>>.'),
    ):
        FloatMother.create(decimals=11)


@mark.unit_testing
def test_float_mother_create_method_max_decimal_random_value() -> None:
    decimals = IntegerMother.create(min=11)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'FloatMother decimals <<<{decimals}>>> must be lower than or equal to <<<10>>>.'),
    ):
        FloatMother.create(decimals=decimals)


@mark.unit_testing
def test_float_mother_create_method_invalid_type() -> None:
    assert type(FloatMother.invalid_type()) is not float


@mark.unit_testing
def test_float_mother_positive_method_happy_path() -> None:
    value = FloatMother.positive()

    assert type(value) is float
    assert 0 < value <= 1


@mark.unit_testing
def test_float_mother_positive_method_invalid_max_type() -> None:
    max_value = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother max <<<{max_value}>>> must be an integer or float. Got <<<{type(max_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.positive(max=max_value)


@mark.unit_testing
def test_float_mother_positive_method_invalid_decimals_type() -> None:
    decimals = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother decimals <<<{decimals}>>> must be an integer. Got <<<{type(decimals).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.positive(decimals=decimals)


@mark.unit_testing
def test_float_mother_positive_method_negative_decimals_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother decimals <<<-1>>> must be a positive or zero integer.'),
    ):
        FloatMother.positive(decimals=-1)


@mark.unit_testing
def test_float_mother_positive_method_decimals_above_max() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother decimals <<<11>>> must be lower than or equal to <<<10>>>.'),
    ):
        FloatMother.positive(decimals=11)


@mark.unit_testing
def test_float_mother_positive_method_max_value() -> None:
    FloatMother.positive(max=1)


@mark.unit_testing
def test_float_mother_positive_method_max_random_value() -> None:
    max_value = FloatMother.positive()

    FloatMother.positive(max=max_value)


@mark.unit_testing
def test_float_mother_positive_method_handles_tiny_max() -> None:
    for _ in range(100):
        value = FloatMother.positive(max=0.0005)

        assert 0 < value <= 0.0005


@mark.unit_testing
def test_float_mother_positive_method_decimals_without_valid_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother decimals <<<3>>> must allow a value between <<<0.0>>> and <<<0.0005>>>.'),
    ):
        FloatMother.positive(max=0.0005, decimals=3)


@mark.unit_testing
def test_float_mother_positive_or_zero_method_happy_path() -> None:
    value = FloatMother.positive_or_zero()

    assert type(value) is float
    assert 0 <= value <= 1


@mark.unit_testing
def test_float_mother_positive_or_zero_method_invalid_max_type() -> None:
    max_value = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother max <<<{max_value}>>> must be an integer or float. Got <<<{type(max_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.positive_or_zero(max=max_value)


@mark.unit_testing
def test_float_mother_negative_method_happy_path() -> None:
    value = FloatMother.negative()

    assert type(value) is float
    assert -1 <= value < 0


@mark.unit_testing
def test_float_mother_negative_method_invalid_min_type() -> None:
    min_value = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother min <<<{min_value}>>> must be an integer or float. Got <<<{type(min_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.negative(min=min_value)


@mark.unit_testing
def test_float_mother_negative_method_invalid_decimals_type() -> None:
    decimals = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother decimals <<<{decimals}>>> must be an integer. Got <<<{type(decimals).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.negative(decimals=decimals)


@mark.unit_testing
def test_float_mother_negative_method_negative_decimals_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother decimals <<<-1>>> must be a positive or zero integer.'),
    ):
        FloatMother.negative(decimals=-1)


@mark.unit_testing
def test_float_mother_negative_method_decimals_above_max() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother decimals <<<11>>> must be lower than or equal to <<<10>>>.'),
    ):
        FloatMother.negative(decimals=11)


@mark.unit_testing
def test_float_mother_negative_method_min_value() -> None:
    FloatMother.negative(min=-1)


@mark.unit_testing
def test_float_mother_negative_method_min_random_value() -> None:
    min_value = FloatMother.negative()

    FloatMother.negative(min=min_value)


@mark.unit_testing
def test_float_mother_negative_method_handles_tiny_min() -> None:
    for _ in range(100):
        value = FloatMother.negative(min=-0.0005)

        assert -0.0005 <= value < 0


@mark.unit_testing
def test_float_mother_negative_method_decimals_without_valid_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother decimals <<<3>>> must allow a value between <<<-0.0005>>> and <<<0.0>>>.'),
    ):
        FloatMother.negative(min=-0.0005, decimals=3)


@mark.unit_testing
def test_float_mother_negative_or_zero_method_happy_path() -> None:
    value = FloatMother.negative_or_zero()

    assert type(value) is float
    assert -1 <= value <= 0


@mark.unit_testing
def test_float_mother_negative_or_zero_method_invalid_min_type() -> None:
    min_value = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother min <<<{min_value}>>> must be an integer or float. Got <<<{type(min_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.negative_or_zero(min=min_value)


@mark.unit_testing
def test_float_mother_negative_or_zero_method_min_value() -> None:
    FloatMother.negative_or_zero(min=-1)


@mark.unit_testing
def test_float_mother_negative_or_zero_method_min_random_value() -> None:
    min_value = FloatMother.negative_or_zero()

    FloatMother.negative_or_zero(min=min_value)


@mark.unit_testing
def test_float_mother_out_of_range_method_happy_path() -> None:
    min_value = FloatMother.negative()
    max_value = FloatMother.positive()

    value = FloatMother.out_of_range(min=min_value, max=max_value)

    assert type(value) is float
    assert value < min_value or value > max_value
    assert value != min_value and value != max_value


@mark.unit_testing
def test_float_mother_out_of_range_method_invalid_min_type() -> None:
    min_value = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother min <<<{min_value}>>> must be an integer or float. Got <<<{type(min_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.out_of_range(min=min_value)


@mark.unit_testing
def test_float_mother_out_of_range_method_invalid_max_type() -> None:
    max_value = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother max <<<{max_value}>>> must be an integer or float. Got <<<{type(max_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.out_of_range(max=max_value)


@mark.unit_testing
def test_float_mother_out_of_range_method_min_greater_than_max() -> None:
    min_value = FloatMother.positive()
    max_value = FloatMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'FloatMother min <<<{min_value}>>> must be lower than or equal to max <<<{max_value}>>>.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.out_of_range(min=min_value, max=max_value)


@mark.unit_testing
def test_float_mother_out_of_range_method_invalid_range_type() -> None:
    range_value = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother range <<<{range_value}>>> must be an integer or float. Got <<<{type(range_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.out_of_range(range=range_value)


@mark.unit_testing
def test_float_mother_out_of_range_method_invalid_decimals_type() -> None:
    decimals = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'FloatMother decimals <<<{decimals}>>> must be an integer. Got <<<{type(decimals).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        FloatMother.out_of_range(decimals=decimals)


@mark.unit_testing
def test_float_mother_out_of_range_method_negative_decimals_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother decimals <<<-1>>> must be a positive or zero integer.'),
    ):
        FloatMother.out_of_range(decimals=-1)


@mark.unit_testing
def test_float_mother_out_of_range_method_decimals_above_max() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother decimals <<<11>>> must be lower than or equal to <<<10>>>.'),
    ):
        FloatMother.out_of_range(decimals=11)


@mark.unit_testing
def test_float_mother_out_of_range_method_negative_range_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother range <<<0>>> must be greater than zero.'),
    ):
        FloatMother.out_of_range(range=0)


@mark.unit_testing
def test_float_mother_create_method_stays_in_narrow_range() -> None:
    for _ in range(500):
        value = FloatMother.create(min=0.11, max=0.14)

        assert type(value) is float
        assert 0.11 <= value <= 0.14


@mark.unit_testing
def test_float_mother_create_method_range_smaller_than_max_decimals() -> None:
    assert FloatMother.create(min=1e-12, max=2e-12) == 1e-12


@mark.unit_testing
def test_float_mother_create_method_decimals_without_valid_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother decimals <<<0>>> must allow a value between <<<0.11>>> and <<<0.14>>>.'),
    ):
        FloatMother.create(min=0.11, max=0.14, decimals=0)


@mark.unit_testing
def test_float_mother_create_method_equal_integer_limits_return_float() -> None:
    assert type(FloatMother.create(min=1, max=1)) is float


@mark.unit_testing
def test_float_mother_positive_method_never_returns_zero() -> None:
    for _ in range(500):
        assert 0 < FloatMother.positive(max=0.5) <= 0.5


@mark.unit_testing
def test_float_mother_positive_method_max_smaller_than_max_decimals() -> None:
    assert FloatMother.positive(max=1e-12) == 1e-12


@mark.unit_testing
def test_float_mother_positive_method_zero_max() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother max <<<0>>> must be greater than zero.'),
    ):
        FloatMother.positive(max=0)


@mark.unit_testing
def test_float_mother_negative_method_never_returns_zero() -> None:
    for _ in range(500):
        assert -0.5 <= FloatMother.negative(min=-0.5) < 0


@mark.unit_testing
def test_float_mother_negative_method_zero_min() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='FloatMother min <<<0>>> must be lower than zero.'),
    ):
        FloatMother.negative(min=0)


@mark.unit_testing
def test_float_mother_out_of_range_method_small_range() -> None:
    for _ in range(500):
        value = FloatMother.out_of_range(min=0.0, max=0.1, range=0.01)

        assert -0.01 <= value < 0 or 0.1 < value <= 0.11


@mark.unit_testing
def test_float_mother_out_of_range_method_range_smaller_than_decimals() -> None:
    for _ in range(100):
        assert FloatMother.out_of_range(min=0.0, max=1.0, range=0.01, decimals=0) in (-1.0, 2.0)
