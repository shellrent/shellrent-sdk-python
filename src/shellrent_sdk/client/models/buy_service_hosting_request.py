from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.buy_service_hosting_request_configuration import (
        BuyServiceHostingRequestConfiguration,
    )
    from ..models.buy_service_hosting_request_data import BuyServiceHostingRequestData


T = TypeVar("T", bound="BuyServiceHostingRequest")


@_attrs_define
class BuyServiceHostingRequest:
    service_id: int
    """ ID of the hosting Service to buy: one of `hosting.service_ids` of `GET /api/v3/shop/hosting/domain-
    availability` for the domain """
    configuration: BuyServiceHostingRequestConfiguration
    """ Domain of the hosting and what to buy with it """
    recurrence_id: int | Unset = UNSET
    """ ID of the billing recurrence of the hosting: one of the `recurrences_available` of the chosen service, as
    listed by `GET /api/v3/shop/hosting`. If omitted, the default recurrence of the service (`recurrence`) is used.
    The domain and the DNS management have the default recurrence of their service. """
    account_id: int | Unset = UNSET
    """ ID of the account of the user that will be the owner of the purchase (available to Resellers only) """
    data: BuyServiceHostingRequestData | Unset = UNSET
    """ Registration data of the domain, only when it is bought: the contacts that its TLD requires and, for a
    transfer, the authcode """

    def to_dict(self) -> dict[str, Any]:
        service_id = self.service_id

        configuration = self.configuration.to_dict()

        recurrence_id = self.recurrence_id

        account_id = self.account_id

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "service_id": service_id,
                "configuration": configuration,
            }
        )
        if recurrence_id is not UNSET:
            field_dict["recurrence_id"] = recurrence_id
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.buy_service_hosting_request_configuration import (
            BuyServiceHostingRequestConfiguration,
        )
        from ..models.buy_service_hosting_request_data import (
            BuyServiceHostingRequestData,
        )

        d = dict(src_dict)
        service_id = d.pop("service_id")

        configuration = BuyServiceHostingRequestConfiguration.from_dict(d.pop("configuration"))

        recurrence_id = d.pop("recurrence_id", UNSET)

        account_id = d.pop("account_id", UNSET)

        _data = d.pop("data", UNSET)
        data: BuyServiceHostingRequestData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = BuyServiceHostingRequestData.from_dict(_data)

        buy_service_hosting_request = cls(
            service_id=service_id,
            configuration=configuration,
            recurrence_id=recurrence_id,
            account_id=account_id,
            data=data,
        )

        return buy_service_hosting_request
