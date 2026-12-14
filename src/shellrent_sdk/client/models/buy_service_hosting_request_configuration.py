from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BuyServiceHostingRequestConfiguration")


@_attrs_define
class BuyServiceHostingRequestConfiguration:
    """Domain of the hosting and what to buy with it"""

    domain_name: str
    """ Domain complete name (with TLD extension), for example: "example.com" or "example.co.uk". The TLD must be
    one we sell, even when the domain is not bought """
    extension: str
    """ TLD extension of the domain, for example: "com" or "co.uk" """
    buy_domain: bool | Unset = UNSET
    """ Whether to buy the domain with the hosting: registration, transfer or restore, as given by `domain.strategy`
    of `GET /api/v3/shop/hosting/domain-availability`. If omitted, true when the domain is free (its registration is
    required) and false otherwise """
    dns_management: bool | Unset = False
    """ Whether to buy the DNS management of the domain with the hosting; not together with `buy_domain` """

    def to_dict(self) -> dict[str, Any]:
        domain_name = self.domain_name

        extension = self.extension

        buy_domain = self.buy_domain

        dns_management = self.dns_management

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "domain_name": domain_name,
                "extension": extension,
            }
        )
        if buy_domain is not UNSET:
            field_dict["buy_domain"] = buy_domain
        if dns_management is not UNSET:
            field_dict["dns_management"] = dns_management

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        domain_name = d.pop("domain_name")

        extension = d.pop("extension")

        buy_domain = d.pop("buy_domain", UNSET)

        dns_management = d.pop("dns_management", UNSET)

        buy_service_hosting_request_configuration = cls(
            domain_name=domain_name,
            extension=extension,
            buy_domain=buy_domain,
            dns_management=dns_management,
        )

        return buy_service_hosting_request_configuration
