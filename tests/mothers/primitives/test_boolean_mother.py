from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import BooleanMother, FloatMother


@mark.unit_testing
def test_boolean_mother_create_method_happy_path() -> None:
    value = BooleanMother.create()

    assert type(value) is bool


@mark.unit_testing
def test_boolean_mother_create_method_value() -> None:
    value = BooleanMother.create()

    assert BooleanMother.create(value=value) == value


@mark.unit_testing
def test_boolean_mother_create_method_invalid_value_type() -> None:
    value = BooleanMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'BooleanMother value <<<{value}>>> must be a boolean. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        BooleanMother.create(value=value)


@mark.unit_testing
def test_boolean_mother_create_method_probability_true_hundred_percent() -> None:
    value = BooleanMother.create(probability_true=1.0)

    assert value


@mark.unit_testing
def test_boolean_mother_create_method_probability_true_zero_percent() -> None:
    value = BooleanMother.create(probability_true=0.0)

    assert not value


@mark.unit_testing
def test_boolean_mother_create_method_invalid_probability_true_type() -> None:
    probability_true = FloatMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'BooleanMother probability_true <<<{probability_true}>>> must be a float. Got <<<{type(probability_true).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        BooleanMother.create(probability_true=probability_true)


@mark.unit_testing
def test_boolean_mother_create_method_negative_probability_true() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='BooleanMother probability_true <<<-0.01>>> must be a positive or zero float.'),
    ):
        BooleanMother.create(probability_true=-0.01)


@mark.unit_testing
def test_boolean_mother_create_method_random_negative_probability_true() -> None:
    probability_true = FloatMother.create(min=-100, max=-0.01)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'BooleanMother probability_true <<<{probability_true}>>> must be a positive or zero float.'),  # noqa: E501
    ):  # fmt: skip
        BooleanMother.create(probability_true=probability_true)


@mark.unit_testing
def test_boolean_mother_create_method_greater_than_one_probability_true() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='BooleanMother probability_true <<<1.01>>> must be lower than or equal to <<<1.0>>>.'),
    ):
        BooleanMother.create(probability_true=1.01)


@mark.unit_testing
def test_boolean_mother_create_method_random_positive_probability_true() -> None:
    probability_true = FloatMother.create(min=1.01, max=100)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'BooleanMother probability_true <<<{probability_true}>>> must be lower than or equal to <<<1.0>>>.'),  # noqa: E501
    ):  # fmt: skip
        BooleanMother.create(probability_true=probability_true)


@mark.unit_testing
def test_boolean_mother_true_method_happy_path() -> None:
    assert BooleanMother.true() is True


@mark.unit_testing
def test_boolean_mother_false_method_happy_path() -> None:
    assert BooleanMother.false() is False


@mark.unit_testing
def test_boolean_mother_invalid_type_method() -> None:
    assert type(BooleanMother.invalid_type()) is not bool
