from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.buy_service_hosting_request import BuyServiceHostingRequest
from ...models.order_list_response import OrderListResponse
from ...types import Response


def _get_kwargs(
    *,
    body: BuyServiceHostingRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v3/shop/hosting",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | OrderListResponse | None:
    if response.status_code == 201:
        response_201 = OrderListResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ApiError.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ApiError.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = ApiError.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ApiError.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | OrderListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BuyServiceHostingRequest,
) -> Response[ApiError | OrderListResponse]:
    """Buy Hosting

     Buy a hosting on a domain, with the domain (registration, transfer or restore) or its DNS management
    if requested. The choices are checked as in `GET /api/v3/shop/hosting/domain-availability` before
    the order: a choice that is not possible is 409, with its code in `meta.reason`
    (`HostingDomainRejectionReason`). The registry is queried again, and a premium domain is ordered at
    the prices of the check. The contacts of `data` go only on the purchase of the domain. One order is
    created for each service bought

    Not available to sub-accounts: the response is 403 (error 1601).

    Args:
        body (BuyServiceHostingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | OrderListResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: BuyServiceHostingRequest,
) -> ApiError | OrderListResponse | None:
    """Buy Hosting

     Buy a hosting on a domain, with the domain (registration, transfer or restore) or its DNS management
    if requested. The choices are checked as in `GET /api/v3/shop/hosting/domain-availability` before
    the order: a choice that is not possible is 409, with its code in `meta.reason`
    (`HostingDomainRejectionReason`). The registry is queried again, and a premium domain is ordered at
    the prices of the check. The contacts of `data` go only on the purchase of the domain. One order is
    created for each service bought

    Not available to sub-accounts: the response is 403 (error 1601).

    Args:
        body (BuyServiceHostingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | OrderListResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BuyServiceHostingRequest,
) -> Response[ApiError | OrderListResponse]:
    """Buy Hosting

     Buy a hosting on a domain, with the domain (registration, transfer or restore) or its DNS management
    if requested. The choices are checked as in `GET /api/v3/shop/hosting/domain-availability` before
    the order: a choice that is not possible is 409, with its code in `meta.reason`
    (`HostingDomainRejectionReason`). The registry is queried again, and a premium domain is ordered at
    the prices of the check. The contacts of `data` go only on the purchase of the domain. One order is
    created for each service bought

    Not available to sub-accounts: the response is 403 (error 1601).

    Args:
        body (BuyServiceHostingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | OrderListResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: BuyServiceHostingRequest,
) -> ApiError | OrderListResponse | None:
    """Buy Hosting

     Buy a hosting on a domain, with the domain (registration, transfer or restore) or its DNS management
    if requested. The choices are checked as in `GET /api/v3/shop/hosting/domain-availability` before
    the order: a choice that is not possible is 409, with its code in `meta.reason`
    (`HostingDomainRejectionReason`). The registry is queried again, and a premium domain is ordered at
    the prices of the check. The contacts of `data` go only on the purchase of the domain. One order is
    created for each service bought

    Not available to sub-accounts: the response is 403 (error 1601).

    Args:
        body (BuyServiceHostingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | OrderListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
