from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.hosting_domain_availability_response import HostingDomainAvailabilityResponse
from ...types import UNSET, Response


def _get_kwargs(
    *,
    domain_name: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["domain_name"] = domain_name

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v3/shop/hosting/domain-availability",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | HostingDomainAvailabilityResponse | None:
    if response.status_code == 200:
        response_200 = HostingDomainAvailabilityResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ApiError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiError.from_dict(response.json())

        return response_403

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
) -> Response[ApiError | HostingDomainAvailabilityResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    domain_name: str,
) -> Response[ApiError | HostingDomainAvailabilityResponse]:
    """Check a domain for a hosting

     Check what can be bought with a hosting on a domain: the domain (registration, transfer or restore),
    its DNS management and the hosting services, each with the reason when it cannot. `POST
    /api/v3/shop/hosting` makes the same checks. The registry is queried as in `GET
    /api/v3/domains/availability`, with the same rate limits and the same counter

    Not available to sub-accounts: the response is 403 (error 1601).

    Args:
        domain_name (str):  Example: example.com.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | HostingDomainAvailabilityResponse]
    """

    kwargs = _get_kwargs(
        domain_name=domain_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    domain_name: str,
) -> ApiError | HostingDomainAvailabilityResponse | None:
    """Check a domain for a hosting

     Check what can be bought with a hosting on a domain: the domain (registration, transfer or restore),
    its DNS management and the hosting services, each with the reason when it cannot. `POST
    /api/v3/shop/hosting` makes the same checks. The registry is queried as in `GET
    /api/v3/domains/availability`, with the same rate limits and the same counter

    Not available to sub-accounts: the response is 403 (error 1601).

    Args:
        domain_name (str):  Example: example.com.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | HostingDomainAvailabilityResponse
    """

    return sync_detailed(
        client=client,
        domain_name=domain_name,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    domain_name: str,
) -> Response[ApiError | HostingDomainAvailabilityResponse]:
    """Check a domain for a hosting

     Check what can be bought with a hosting on a domain: the domain (registration, transfer or restore),
    its DNS management and the hosting services, each with the reason when it cannot. `POST
    /api/v3/shop/hosting` makes the same checks. The registry is queried as in `GET
    /api/v3/domains/availability`, with the same rate limits and the same counter

    Not available to sub-accounts: the response is 403 (error 1601).

    Args:
        domain_name (str):  Example: example.com.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | HostingDomainAvailabilityResponse]
    """

    kwargs = _get_kwargs(
        domain_name=domain_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    domain_name: str,
) -> ApiError | HostingDomainAvailabilityResponse | None:
    """Check a domain for a hosting

     Check what can be bought with a hosting on a domain: the domain (registration, transfer or restore),
    its DNS management and the hosting services, each with the reason when it cannot. `POST
    /api/v3/shop/hosting` makes the same checks. The registry is queried as in `GET
    /api/v3/domains/availability`, with the same rate limits and the same counter

    Not available to sub-accounts: the response is 403 (error 1601).

    Args:
        domain_name (str):  Example: example.com.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | HostingDomainAvailabilityResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            domain_name=domain_name,
        )
    ).parsed
