"""
CreditCardMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import Iterable, assert_never

from value_object_pattern.usables import StringValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .amex_credit_card_mother import AmexCreditCardMother
from .credit_card_brand import CreditCardBrand
from .discover_credit_card_mother import DiscoverCreditCardMother
from .mastercard_credit_card_mother import MastercardCreditCardMother
from .visa_credit_card_mother import VisaCreditCardMother


class CreditCardMother(BaseMother[str]):
    """
    CreditCardMother randomly generates a card number from the supported networks (Visa, Mastercard, American Express,
    Discover).

    Example:
    ```python
    from object_mother_pattern import CreditCardMother

    card = CreditCardMother.create()
    print(card)
    # >>> 349280312844184
    ```
    """

    _NETWORK_MOTHERS = (
        VisaCreditCardMother,
        MastercardCreditCardMother,
        AmexCreditCardMother,
        DiscoverCreditCardMother,
    )

    @classmethod
    @override
    def create(
        cls,
        *,
        value: str | None = None,
        brand: CreditCardBrand | str | None = None,
        exclude: Iterable[CreditCardBrand | str] | None = None,
    ) -> str:
        """
        Create a random credit card number or return the provided value.

        Args:
            value (str | None, optional): Specific card number to return. Defaults to None.
            brand (CreditCardBrand | str | None, optional): Brand to generate. Defaults to None (random brand).
            exclude (Iterable[CreditCardBrand | str] | None, optional): Brands to skip when picking randomly. Defaults
            to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            TypeError: If `brand` or an item of `exclude` is not a CreditCardBrand or string.
            ValueError: If `brand` or an item of `exclude` is not a supported brand.
            ValueError: If `brand` is also in `exclude`.
            ValueError: If `exclude` contains all the brands.

        Returns:
            str: A credit card number.

        Example:
        ```python
        from object_mother_pattern import CreditCardBrand, CreditCardMother

        card = CreditCardMother.create(brand=CreditCardBrand.AMEX)
        print(card)
        # >>> 340000651810136
        ```
        """
        if value is not None:
            StringValueObject(value=value, title=cls.__name__)

            return value

        available = cls._filtered_brands(exclude=exclude)

        if brand is None:
            brand_to_use = choice(seq=available)  # noqa: S311
        else:
            brand_to_use = cls._coerce_brand(value=brand)
            if brand_to_use not in available:
                raise ValueError(f'{cls.__name__} brand <<<{brand_to_use.value}>>> must not be excluded.')

        return cls._mother_for_brand(brand=brand_to_use).create()

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid credit card number for negative-path tests.

        Returns:
            str: Invalid credit-card value.

        Example:
        ```python
        from object_mother_pattern import CreditCardMother

        value = CreditCardMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()

    @classmethod
    def _filtered_brands(cls, *, exclude: Iterable[CreditCardBrand | str] | None) -> tuple[CreditCardBrand, ...]:
        """
        Get the brands that are not excluded.

        Args:
            exclude (Iterable[CreditCardBrand | str] | None): Brands to exclude.

        Raises:
            TypeError: If an item of `exclude` is not a CreditCardBrand or string.
            ValueError: If an item of `exclude` is not a supported brand.
            ValueError: If `exclude` contains all the brands.

        Returns:
            tuple[CreditCardBrand, ...]: The remaining brands.
        """
        brands = tuple(CreditCardBrand)
        if exclude is None:
            return brands

        excluded: set[CreditCardBrand] = {cls._coerce_brand(value=item) for item in exclude}
        remaining = tuple(brand for brand in brands if brand not in excluded)
        if not remaining:
            raise ValueError(f'{cls.__name__} exclude must not contain all the values of <<<CreditCardBrand>>>.')

        return remaining

    @staticmethod
    def _coerce_brand(*, value: CreditCardBrand | str) -> CreditCardBrand:
        """
        Convert a brand or its string value to a CreditCardBrand.

        Args:
            value (CreditCardBrand | str): Brand to convert.

        Raises:
            TypeError: If `value` is not a CreditCardBrand or string.
            ValueError: If `value` is not a supported brand.

        Returns:
            CreditCardBrand: The brand.
        """
        if isinstance(value, CreditCardBrand):
            return value

        if type(value) is not str:
            raise TypeError(f'CreditCardMother brand <<<{value}>>> must be a CreditCardBrand or string. Got <<<{type(value).__name__}>>> type.')  # noqa: E501  # fmt: skip

        try:
            return CreditCardBrand(value.lower())

        except ValueError as exc:
            raise ValueError(f'CreditCardMother brand <<<{value}>>> must be one of <<<{[b.value for b in CreditCardBrand]}>>>.') from exc  # noqa: E501  # fmt: skip

    @staticmethod
    def _mother_for_brand(*, brand: CreditCardBrand) -> type[BaseMother[str]]:
        """
        Get the mother that generates the brand.

        Args:
            brand (CreditCardBrand): Brand to generate.

        Returns:
            type[BaseMother[str]]: The mother of the brand.
        """
        match brand:
            case CreditCardBrand.VISA:
                return VisaCreditCardMother

            case CreditCardBrand.MASTERCARD:
                return MastercardCreditCardMother

            case CreditCardBrand.AMEX:
                return AmexCreditCardMother

            case CreditCardBrand.DISCOVER:
                return DiscoverCreditCardMother

            case _:
                assert_never(brand)
