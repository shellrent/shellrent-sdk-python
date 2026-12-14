from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.hosting_domain_rejection_reason import HostingDomainRejectionReason

T = TypeVar("T", bound="HostingDnsChoice")


@_attrs_define
class HostingDnsChoice:
    """Whether the DNS management of the domain can be bought with the hosting (`dns_management` of `POST
    /api/v3/shop/hosting`)

    """

    can_buy: bool
    """ Whether the DNS management can be bought: only for a domain that is not free and has no domain or DNS
    purchase with us, and never together with the domain """
    reason: HostingDomainRejectionReason | None
    """ Why the DNS management cannot be bought; null when it can """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_buy = self.can_buy

        reason: None | str
        if isinstance(self.reason, HostingDomainRejectionReason):
            reason = self.reason.value
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "can_buy": can_buy,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        can_buy = d.pop("can_buy")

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

        hosting_dns_choice = cls(
            can_buy=can_buy,
            reason=reason,
        )

        hosting_dns_choice.additional_properties = d
        return hosting_dns_choice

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
