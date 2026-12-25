"""
Credit card network enumeration.
"""

from enum import StrEnum, unique


@unique
class CreditCardBrand(StrEnum):
    """
    Supported credit-card brands for generated card values.

    The enum is used by aggregate credit-card mothers to select or exclude a brand while keeping tests explicit about
    the payment network shape they need.

    Example:
    ```python
    from object_mother_pattern import CreditCardBrand, CreditCardMother

    card = CreditCardMother.create(exclude=(CreditCardBrand.AMEX, CreditCardBrand.DISCOVER))
    print(card)
    # >>> 2290298942906764
    ```
    """

    VISA = 'visa'
    MASTERCARD = 'mastercard'
    AMEX = 'amex'
    DISCOVER = 'discover'
