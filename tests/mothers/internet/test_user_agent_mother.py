from pytest import MonkeyPatch, mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother
from object_mother_pattern.mothers.internet import UserAgentMother


class _ShortUserAgentRandom:
    def user_agent(self) -> str:
        return 'short-agent'


def _short_user_agent_random_factory(cls: type[UserAgentMother]) -> _ShortUserAgentRandom:
    return _ShortUserAgentRandom()


@mark.unit_testing
def test_user_agent_mother_create_method_happy_path() -> None:
    value = UserAgentMother.create()

    assert type(value) is str
    assert 64 <= len(value) <= 256
    assert value.isprintable()
    assert value == value.strip()


@mark.unit_testing
def test_user_agent_mother_create_method_extends_short_generated_user_agent(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(UserAgentMother, '_random', classmethod(_short_user_agent_random_factory))

    value = UserAgentMother.create(min_length=30, max_length=30)

    assert type(value) is str
    assert len(value) == 30


@mark.unit_testing
def test_user_agent_mother_create_method_value() -> None:
    custom = UserAgentMother.create()

    assert UserAgentMother.create(value=custom) == custom


@mark.unit_testing
def test_user_agent_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UserAgentMother value must be a string.',
    ):
        UserAgentMother.create(value=UserAgentMother.invalid_type())


@mark.unit_testing
def test_user_agent_mother_create_method_invalid_min_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UserAgentMother min_length must be an integer.',
    ):
        UserAgentMother.create(min_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_user_agent_mother_create_method_invalid_max_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='UserAgentMother max_length must be an integer.',
    ):
        UserAgentMother.create(max_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_user_agent_mother_create_method_min_length_too_small() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='UserAgentMother min_length must be greater than or equal to 1.',
    ):
        UserAgentMother.create(min_length=0)


@mark.unit_testing
def test_user_agent_mother_create_method_min_length_too_small_random() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='UserAgentMother min_length must be greater than or equal to 1.',
    ):
        UserAgentMother.create(min_length=IntegerMother.negative())


@mark.unit_testing
def test_user_agent_mother_create_method_max_length_too_small() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='UserAgentMother max_length must be greater than or equal to 1.',
    ):
        UserAgentMother.create(max_length=0)


@mark.unit_testing
def test_user_agent_mother_create_method_max_length_too_small_random() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='UserAgentMother max_length must be greater than or equal to 1.',
    ):
        UserAgentMother.create(max_length=IntegerMother.negative())


@mark.unit_testing
def test_user_agent_mother_create_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=2)
    max_length = min_length - 1

    with assert_raises(
        expected_exception=ValueError,
        match='UserAgentMother min_length must be less than or equal to max_length.',
    ):
        UserAgentMother.create(min_length=min_length, max_length=max_length)


@mark.unit_testing
def test_user_agent_mother_of_length_method_happy_path() -> None:
    length = IntegerMother.positive()
    value = UserAgentMother.of_length(length=length)

    assert type(value) is str
    assert len(value) == length


@mark.unit_testing
def test_user_agent_mother_invalid_value_method() -> None:
    value = UserAgentMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
