"""
Values of many types for the invalid-type helpers of the mothers.
"""

from collections import deque
from collections.abc import Callable
from datetime import date, datetime, time, timedelta
from decimal import Decimal
from enum import Enum, unique
from fractions import Fraction
from functools import lru_cache
from inspect import isclass
from ipaddress import IPv4Address, IPv6Address
from pathlib import Path
from re import Pattern, compile, escape
from typing import Any
from uuid import UUID
from zoneinfo import ZoneInfo

from ._random import choice


@unique
class UnexpectedEnumeration(Enum):
    """
    Enumeration that no mother accepts, so its members are invalid values for all of them.
    """

    FIRST = 'first'
    SECOND = 'second'


def create_invalid_type(*, remove_types: set[Any]) -> Any:
    """
    Create a random value whose type is not accepted by `remove_types`.

    Removing a type also removes its subclasses, so removing `tzinfo` removes `ZoneInfo`. The exceptions are `bool` and
    `datetime`: they stay when only `int` or `date` is removed, because the validators reject them.

    Args:
        remove_types (set[Any]): Types that the value must not have.

    Raises:
        IndexError: If `remove_types` removes every candidate type.

    Returns:
        Any: Value of a random candidate type.
    """
    candidates = tuple(
        create
        for candidate, create in _candidates().items()
        if not any(_is_removed(candidate=candidate, remove_type=remove_type) for remove_type in remove_types)
    )

    return choice(seq=candidates)()  # noqa: S311


def _is_removed(*, candidate: type[Any], remove_type: Any) -> bool:
    """
    Check if removing `remove_type` also removes `candidate`.

    Args:
        candidate (type[Any]): Type of a value that could be created.
        remove_type (Any): Type to remove. It can be something that is not a class, such as `int | str`.

    Returns:
        bool: True if the candidate must not be created, otherwise False.
    """
    if candidate is remove_type:
        return True

    # Every type is a subclass of object, so removing it would leave no candidates.
    if not isclass(object=remove_type) or remove_type is object:
        return False

    if (candidate, remove_type) in ((bool, int), (datetime, date)):
        return False

    try:
        return issubclass(candidate, remove_type)
    except TypeError:
        # Some classes, such as protocols that are not runtime checkable, do not support subclass checks.
        return False


@lru_cache(maxsize=1)
def _candidates() -> dict[type[Any], Callable[[], Any]]:
    """
    Get the function that creates a value of each candidate type.

    `None`, functions and classes are left out on purpose, because some mothers accept them: `None` asks for a random
    value, a function can be an `item_mother`, and a class can be the target of a mother.

    Returns:
        dict[type[Any], Callable[[], Any]]: Function that creates a value of each type.
    """
    # The mothers inherit from the classes that use this module, so a module-level import would be circular.
    from object_mother_pattern.mothers.dates import (
        DateMother,
        DatetimeMother,
        DurationMother,
        TimeMother,
        TimezoneMother,
    )
    from object_mother_pattern.mothers.identifiers import UuidV4Mother
    from object_mother_pattern.mothers.internet import Ipv4AddressMother, Ipv6AddressMother
    from object_mother_pattern.mothers.primitives import (
        BooleanMother,
        BytesMother,
        FloatMother,
        IntegerMother,
        StringMother,
    )

    def items() -> tuple[Any, ...]:
        return (IntegerMother.create(), FloatMother.create(), StringMother.create())

    return {
        int: IntegerMother.create,
        float: FloatMother.create,
        complex: lambda: complex(FloatMother.create(), FloatMother.create()),
        bool: BooleanMother.create,
        Decimal: lambda: Decimal(value=str(object=FloatMother.create())),
        Fraction: lambda: Fraction(IntegerMother.create(), IntegerMother.positive()),
        str: StringMother.create,
        bytes: BytesMother.create,
        bytearray: lambda: bytearray(BytesMother.create()),
        memoryview: lambda: memoryview(BytesMother.create()),
        list: lambda: list(items()),
        tuple: items,
        set: lambda: set(items()),
        frozenset: lambda: frozenset(items()),
        dict: lambda: {StringMother.create(): item for item in items()},
        deque: lambda: deque(items()),
        range: lambda: range(IntegerMother.positive()),
        date: DateMother.create,
        datetime: DatetimeMother.create,
        time: TimeMother.create,
        timedelta: DurationMother.create,
        ZoneInfo: TimezoneMother.create,
        UUID: UuidV4Mother.create,
        IPv4Address: lambda: IPv4Address(address=Ipv4AddressMother.create()),
        IPv6Address: lambda: IPv6Address(address=Ipv6AddressMother.create()),
        Path: lambda: Path(StringMother.alphanumeric()),
        Pattern: lambda: compile(pattern=escape(pattern=StringMother.create())),
        UnexpectedEnumeration: lambda: choice(seq=tuple(UnexpectedEnumeration)),  # noqa: S311
        object: object,
    }
