from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.hosting_domain_rejection_reason import HostingDomainRejectionReason

T = TypeVar("T", bound="HostingServiceChoice")


@_attrs_define
class HostingServiceChoice:
    """Hosting services that can be bought on the domain"""

    can_buy: bool
    """ Whether a hosting can be bought on the domain """
    service_ids: list[int]
    """ IDs of the hosting services that can be bought on the domain (`service_id` of `POST /api/v3/shop/hosting`,
    services of `GET /api/v3/shop/hosting`). A category in which another account already has a hosting on the domain
    is left out """
    reason: HostingDomainRejectionReason | None
    """ Why no hosting can be bought on the domain; null when one can """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_buy = self.can_buy

        service_ids = self.service_ids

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
                "service_ids": service_ids,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        can_buy = d.pop("can_buy")

        service_ids = cast(list[int], d.pop("service_ids"))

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

        hosting_service_choice = cls(
            can_buy=can_buy,
            service_ids=service_ids,
            reason=reason,
        )

        hosting_service_choice.additional_properties = d
        return hosting_service_choice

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
