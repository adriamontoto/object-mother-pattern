from enum import StrEnum, unique


@unique
class StringCase(StrEnum):
    """
    Type of string case.

    Example:
    ```python
    from object_mother_pattern import StringCase
    from object_mother_pattern.mothers.people import FullNameMother

    name = FullNameMother.create(string_case=StringCase.UPPERCASE)
    print(name.isupper())
    # >>> True
    ```
    """

    LOWERCASE = 'lowercase'
    UPPERCASE = 'uppercase'
    MIXEDCASE = 'mixedcase'


from .dates import DateMother, DatetimeMother, StringDateMother, StringDatetimeMother  # noqa: E402
from .money import (  # noqa: E402
    AmexCreditCardMother,
    BtcWalletMother,
    CreditCardBrand,
    CreditCardMother,
    DiscoverCreditCardMother,
    IbanMother,
    MastercardCreditCardMother,
    VisaCreditCardMother,
)
from .primitives import BooleanMother, BytesMother, FloatMother, IntegerMother, StringMother  # noqa: E402

__all__ = (
    'AmexCreditCardMother',
    'BooleanMother',
    'BtcWalletMother',
    'BytesMother',
    'CreditCardBrand',
    'CreditCardMother',
    'DateMother',
    'DatetimeMother',
    'DiscoverCreditCardMother',
    'FloatMother',
    'IbanMother',
    'IntegerMother',
    'MastercardCreditCardMother',
    'StringCase',
    'StringDateMother',
    'StringDatetimeMother',
    'StringMother',
    'VisaCreditCardMother',
)
