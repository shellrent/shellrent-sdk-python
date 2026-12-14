from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.buy_service_hosting_request_data_contact_data import (
        BuyServiceHostingRequestDataContactData,
    )


T = TypeVar("T", bound="BuyServiceHostingRequestData")


@_attrs_define
class BuyServiceHostingRequestData:
    """Registration data of the domain, only when it is bought: the contacts that its TLD requires and, for a transfer, the
    authcode

    """

    contact_data: BuyServiceHostingRequestDataContactData | Unset = UNSET
    """ Domain contact data, required when the domain is bought. Values depend on the TLD requirements. """
    domain_authcode: str | Unset = UNSET
    """ Domain auth-info code (authcode). Required if the domain must be transferred. """

    def to_dict(self) -> dict[str, Any]:
        contact_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.contact_data, Unset):
            contact_data = self.contact_data.to_dict()

        domain_authcode = self.domain_authcode

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if contact_data is not UNSET:
            field_dict["contact_data"] = contact_data
        if domain_authcode is not UNSET:
            field_dict["domain_authcode"] = domain_authcode

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.buy_service_hosting_request_data_contact_data import (
            BuyServiceHostingRequestDataContactData,
        )

        d = dict(src_dict)
        _contact_data = d.pop("contact_data", UNSET)
        contact_data: BuyServiceHostingRequestDataContactData | Unset
        if isinstance(_contact_data, Unset):
            contact_data = UNSET
        else:
            contact_data = BuyServiceHostingRequestDataContactData.from_dict(_contact_data)

        domain_authcode = d.pop("domain_authcode", UNSET)

        buy_service_hosting_request_data = cls(
            contact_data=contact_data,
            domain_authcode=domain_authcode,
        )

        return buy_service_hosting_request_data
