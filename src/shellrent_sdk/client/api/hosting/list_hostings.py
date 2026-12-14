from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.hosting_paginated_list_response import HostingPaginatedListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    domain_name: str | Unset = UNSET,
    service_code: str | Unset = UNSET,
    include_subdomains: bool | Unset = False,
    page: int | Unset = 1,
    per_page: int | Unset = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["domain_name"] = domain_name

    params["service_code"] = service_code

    params["include_subdomains"] = include_subdomains

    params["page"] = page

    params["per_page"] = per_page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v3/hostings",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | HostingPaginatedListResponse | None:
    if response.status_code == 200:
        response_200 = HostingPaginatedListResponse.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = ApiError.from_dict(response.json())

        return response_404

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
) -> Response[ApiError | HostingPaginatedListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    domain_name: str | Unset = UNSET,
    service_code: str | Unset = UNSET,
    include_subdomains: bool | Unset = False,
    page: int | Unset = 1,
    per_page: int | Unset = 20,
) -> Response[ApiError | HostingPaginatedListResponse]:
    """List all hostings

     Lists the active main hostings of the account, one for each hosting purchase; their subdomains are
    included only with `include_subdomains`. The filters find a hosting by its name or by its service

    Args:
        domain_name (str | Unset):
        service_code (str | Unset):
        include_subdomains (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | HostingPaginatedListResponse]
    """

    kwargs = _get_kwargs(
        domain_name=domain_name,
        service_code=service_code,
        include_subdomains=include_subdomains,
        page=page,
        per_page=per_page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    domain_name: str | Unset = UNSET,
    service_code: str | Unset = UNSET,
    include_subdomains: bool | Unset = False,
    page: int | Unset = 1,
    per_page: int | Unset = 20,
) -> ApiError | HostingPaginatedListResponse | None:
    """List all hostings

     Lists the active main hostings of the account, one for each hosting purchase; their subdomains are
    included only with `include_subdomains`. The filters find a hosting by its name or by its service

    Args:
        domain_name (str | Unset):
        service_code (str | Unset):
        include_subdomains (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | HostingPaginatedListResponse
    """

    return sync_detailed(
        client=client,
        domain_name=domain_name,
        service_code=service_code,
        include_subdomains=include_subdomains,
        page=page,
        per_page=per_page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    domain_name: str | Unset = UNSET,
    service_code: str | Unset = UNSET,
    include_subdomains: bool | Unset = False,
    page: int | Unset = 1,
    per_page: int | Unset = 20,
) -> Response[ApiError | HostingPaginatedListResponse]:
    """List all hostings

     Lists the active main hostings of the account, one for each hosting purchase; their subdomains are
    included only with `include_subdomains`. The filters find a hosting by its name or by its service

    Args:
        domain_name (str | Unset):
        service_code (str | Unset):
        include_subdomains (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | HostingPaginatedListResponse]
    """

    kwargs = _get_kwargs(
        domain_name=domain_name,
        service_code=service_code,
        include_subdomains=include_subdomains,
        page=page,
        per_page=per_page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    domain_name: str | Unset = UNSET,
    service_code: str | Unset = UNSET,
    include_subdomains: bool | Unset = False,
    page: int | Unset = 1,
    per_page: int | Unset = 20,
) -> ApiError | HostingPaginatedListResponse | None:
    """List all hostings

     Lists the active main hostings of the account, one for each hosting purchase; their subdomains are
    included only with `include_subdomains`. The filters find a hosting by its name or by its service

    Args:
        domain_name (str | Unset):
        service_code (str | Unset):
        include_subdomains (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | HostingPaginatedListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            domain_name=domain_name,
            service_code=service_code,
            include_subdomains=include_subdomains,
            page=page,
            per_page=per_page,
        )
    ).parsed
