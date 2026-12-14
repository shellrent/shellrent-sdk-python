from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.hosting_dns_record_list_response import HostingDnsRecordListResponse
from ...types import Response


def _get_kwargs(
    hosting_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v3/hostings/{hosting_id}/dns-records".format(
            hosting_id=quote(str(hosting_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | HostingDnsRecordListResponse | None:
    if response.status_code == 200:
        response_200 = HostingDnsRecordListResponse.from_dict(response.json())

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
) -> Response[ApiError | HostingDnsRecordListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    hosting_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[ApiError | HostingDnsRecordListResponse]:
    """Get hosting DNS records

     Lists the DNS records that the hosting expects, the same of the DNS page of the hosting in the
    control panel: those of the website (`group` `web`: web and database servers, with the dedicated IP
    of the hosting in the `A` records when it has one) and those of the email (`group` `mail`: mail, MX
    and SMTP servers, plus the TXT record of the active DKIM key). They are not the records published in
    the DNS zone of the domain: compare them with `GET /api/v3/domains/{domain_id}/dns/records` when the
    DNS of the domain is ours, otherwise with a public DNS query. A subdomain returns those of its main
    hosting

    Args:
        hosting_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | HostingDnsRecordListResponse]
    """

    kwargs = _get_kwargs(
        hosting_id=hosting_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    hosting_id: int,
    *,
    client: AuthenticatedClient,
) -> ApiError | HostingDnsRecordListResponse | None:
    """Get hosting DNS records

     Lists the DNS records that the hosting expects, the same of the DNS page of the hosting in the
    control panel: those of the website (`group` `web`: web and database servers, with the dedicated IP
    of the hosting in the `A` records when it has one) and those of the email (`group` `mail`: mail, MX
    and SMTP servers, plus the TXT record of the active DKIM key). They are not the records published in
    the DNS zone of the domain: compare them with `GET /api/v3/domains/{domain_id}/dns/records` when the
    DNS of the domain is ours, otherwise with a public DNS query. A subdomain returns those of its main
    hosting

    Args:
        hosting_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | HostingDnsRecordListResponse
    """

    return sync_detailed(
        hosting_id=hosting_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    hosting_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[ApiError | HostingDnsRecordListResponse]:
    """Get hosting DNS records

     Lists the DNS records that the hosting expects, the same of the DNS page of the hosting in the
    control panel: those of the website (`group` `web`: web and database servers, with the dedicated IP
    of the hosting in the `A` records when it has one) and those of the email (`group` `mail`: mail, MX
    and SMTP servers, plus the TXT record of the active DKIM key). They are not the records published in
    the DNS zone of the domain: compare them with `GET /api/v3/domains/{domain_id}/dns/records` when the
    DNS of the domain is ours, otherwise with a public DNS query. A subdomain returns those of its main
    hosting

    Args:
        hosting_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | HostingDnsRecordListResponse]
    """

    kwargs = _get_kwargs(
        hosting_id=hosting_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    hosting_id: int,
    *,
    client: AuthenticatedClient,
) -> ApiError | HostingDnsRecordListResponse | None:
    """Get hosting DNS records

     Lists the DNS records that the hosting expects, the same of the DNS page of the hosting in the
    control panel: those of the website (`group` `web`: web and database servers, with the dedicated IP
    of the hosting in the `A` records when it has one) and those of the email (`group` `mail`: mail, MX
    and SMTP servers, plus the TXT record of the active DKIM key). They are not the records published in
    the DNS zone of the domain: compare them with `GET /api/v3/domains/{domain_id}/dns/records` when the
    DNS of the domain is ours, otherwise with a public DNS query. A subdomain returns those of its main
    hosting

    Args:
        hosting_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | HostingDnsRecordListResponse
    """

    return (
        await asyncio_detailed(
            hosting_id=hosting_id,
            client=client,
        )
    ).parsed
