from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.domain_name import DomainName
    from ..models.hosting_dns_choice import HostingDnsChoice
    from ..models.hosting_domain_choice import HostingDomainChoice
    from ..models.hosting_service_choice import HostingServiceChoice


T = TypeVar("T", bound="HostingDomainAvailability")


@_attrs_define
class HostingDomainAvailability:
    """What can be bought with a hosting on a domain: the same checks as its purchase (`POST /api/v3/shop/hosting`)"""

    domain_name: DomainName
    """ Name of a domain, whole and split into name and extension, in Unicode and in punycode """
    domain: HostingDomainChoice
    """ State of the domain and whether it can be bought with the hosting (`buy_domain` of `POST
    /api/v3/shop/hosting`) """
    dns: HostingDnsChoice
    """ Whether the DNS management of the domain can be bought with the hosting (`dns_management` of `POST
    /api/v3/shop/hosting`) """
    hosting: HostingServiceChoice
    """ Hosting services that can be bought on the domain """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        domain_name = self.domain_name.to_dict()

        domain = self.domain.to_dict()

        dns = self.dns.to_dict()

        hosting = self.hosting.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "domain_name": domain_name,
                "domain": domain,
                "dns": dns,
                "hosting": hosting,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.domain_name import DomainName
        from ..models.hosting_dns_choice import HostingDnsChoice
        from ..models.hosting_domain_choice import HostingDomainChoice
        from ..models.hosting_service_choice import HostingServiceChoice

        d = dict(src_dict)
        domain_name = DomainName.from_dict(d.pop("domain_name"))

        domain = HostingDomainChoice.from_dict(d.pop("domain"))

        dns = HostingDnsChoice.from_dict(d.pop("dns"))

        hosting = HostingServiceChoice.from_dict(d.pop("hosting"))

        hosting_domain_availability = cls(
            domain_name=domain_name,
            domain=domain,
            dns=dns,
            hosting=hosting,
        )

        hosting_domain_availability.additional_properties = d
        return hosting_domain_availability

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
