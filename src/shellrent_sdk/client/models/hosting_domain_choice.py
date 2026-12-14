from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.hosting_domain_choice_strategy import HostingDomainChoiceStrategy
from ..models.hosting_domain_rejection_reason import HostingDomainRejectionReason
from ..models.hosting_domain_status import HostingDomainStatus

if TYPE_CHECKING:
    from ..models.domain_premium_prices import DomainPremiumPrices


T = TypeVar("T", bound="HostingDomainChoice")


@_attrs_define
class HostingDomainChoice:
    """State of the domain and whether it can be bought with the hosting (`buy_domain` of `POST /api/v3/shop/hosting`)"""

    status: HostingDomainStatus
    """ State of a domain for the purchase of a hosting (`GET /api/v3/shop/hosting/domain-availability`) """
    can_buy: bool
    """ Whether the domain can be bought with the hosting (`buy_domain: true`) """
    required: bool
    """ Whether the domain must be bought with the hosting: a free domain is registered with it, as in the control
    panel """
    strategy: HostingDomainChoiceStrategy
    """ How the domain is bought with `buy_domain`: `A` (registration, or a new purchase of a dismissed domain), `T`
    (transfer) or `R` (restore) """
    owned: bool
    """ Whether the domain has a purchase with us of the account, active or dismissed """
    premium: bool
    """ Whether the registry sells the domain at a premium price, which it sets itself """
    premium_prices: DomainPremiumPrices | None
    """ Our prices for the premium domain; null when the domain is not premium and when the registry gave no price
    (the domain cannot be bought) """
    reason: HostingDomainRejectionReason | None
    """ Why the domain cannot be bought; null when it can """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.domain_premium_prices import DomainPremiumPrices

        status = self.status.value

        can_buy = self.can_buy

        required = self.required

        strategy = self.strategy.value

        owned = self.owned

        premium = self.premium

        premium_prices: dict[str, Any] | None
        if isinstance(self.premium_prices, DomainPremiumPrices):
            premium_prices = self.premium_prices.to_dict()
        else:
            premium_prices = self.premium_prices

        reason: None | str
        if isinstance(self.reason, HostingDomainRejectionReason):
            reason = self.reason.value
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "can_buy": can_buy,
                "required": required,
                "strategy": strategy,
                "owned": owned,
                "premium": premium,
                "premium_prices": premium_prices,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.domain_premium_prices import DomainPremiumPrices

        d = dict(src_dict)
        status = HostingDomainStatus(d.pop("status"))

        can_buy = d.pop("can_buy")

        required = d.pop("required")

        strategy = HostingDomainChoiceStrategy(d.pop("strategy"))

        owned = d.pop("owned")

        premium = d.pop("premium")

        def _parse_premium_prices(data: object) -> DomainPremiumPrices | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                premium_prices_type_0 = DomainPremiumPrices.from_dict(data)

                return premium_prices_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DomainPremiumPrices | None, data)

        premium_prices = _parse_premium_prices(d.pop("premium_prices"))

        def _parse_reason(data: object) -> HostingDomainRejectionReason | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_0 = HostingDomainRejectionReason(data)

                return reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HostingDomainRejectionReason | None, data)

        reason = _parse_reason(d.pop("reason"))

        hosting_domain_choice = cls(
            status=status,
            can_buy=can_buy,
            required=required,
            strategy=strategy,
            owned=owned,
            premium=premium,
            premium_prices=premium_prices,
            reason=reason,
        )

        hosting_domain_choice.additional_properties = d
        return hosting_domain_choice

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
