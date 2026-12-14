from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.hosting_ssl_certificate_install_request import HostingSslCertificateInstallRequest
from ...models.task_response import TaskResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    hosting_id: int,
    *,
    body: HostingSslCertificateInstallRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v3/hostings/{hosting_id}/ssl-certificates".format(
            hosting_id=quote(str(hosting_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | TaskResponse | None:
    if response.status_code == 202:
        response_202 = TaskResponse.from_dict(response.json())

        return response_202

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
) -> Response[ApiError | TaskResponse]:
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
    body: HostingSslCertificateInstallRequest | Unset = UNSET,
) -> Response[ApiError | TaskResponse]:
    """Install SSL certificate on hosting

     Installs a purchased SSL certificate on the hosting, or issues and installs a Let's Encrypt
    certificate, with the rules of the control panel. With DNS that are not on our nameservers, Let's
    Encrypt requires the CNAME record that delegates its DNS validation: `GET
    /api/v3/hostings/{hosting_id}/ssl-certificates/can-install` tells whether the installation can
    start, and which record to create. 409 when a certificate is already installed on the destination,
    the CNAME record is missing, the limit of Let's Encrypt installations is reached, the hosting is not
    active yet or an operation is running; 403 when the mail server of the hosting does not accept
    certificates, or when the SSL certificates of the hosting are managed from its control panel (cPanel
    hostings)

    Args:
        hosting_id (int):
        body (HostingSslCertificateInstallRequest | Unset): SSL certificate to install on the
            hosting; with no body, a wildcard Let's Encrypt certificate for the website and the mail
            of a main hosting, or for the website of a subdomain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | TaskResponse]
    """

    kwargs = _get_kwargs(
        hosting_id=hosting_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    hosting_id: int,
    *,
    client: AuthenticatedClient,
    body: HostingSslCertificateInstallRequest | Unset = UNSET,
) -> ApiError | TaskResponse | None:
    """Install SSL certificate on hosting

     Installs a purchased SSL certificate on the hosting, or issues and installs a Let's Encrypt
    certificate, with the rules of the control panel. With DNS that are not on our nameservers, Let's
    Encrypt requires the CNAME record that delegates its DNS validation: `GET
    /api/v3/hostings/{hosting_id}/ssl-certificates/can-install` tells whether the installation can
    start, and which record to create. 409 when a certificate is already installed on the destination,
    the CNAME record is missing, the limit of Let's Encrypt installations is reached, the hosting is not
    active yet or an operation is running; 403 when the mail server of the hosting does not accept
    certificates, or when the SSL certificates of the hosting are managed from its control panel (cPanel
    hostings)

    Args:
        hosting_id (int):
        body (HostingSslCertificateInstallRequest | Unset): SSL certificate to install on the
            hosting; with no body, a wildcard Let's Encrypt certificate for the website and the mail
            of a main hosting, or for the website of a subdomain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | TaskResponse
    """

    return sync_detailed(
        hosting_id=hosting_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    hosting_id: int,
    *,
    client: AuthenticatedClient,
    body: HostingSslCertificateInstallRequest | Unset = UNSET,
) -> Response[ApiError | TaskResponse]:
    """Install SSL certificate on hosting

     Installs a purchased SSL certificate on the hosting, or issues and installs a Let's Encrypt
    certificate, with the rules of the control panel. With DNS that are not on our nameservers, Let's
    Encrypt requires the CNAME record that delegates its DNS validation: `GET
    /api/v3/hostings/{hosting_id}/ssl-certificates/can-install` tells whether the installation can
    start, and which record to create. 409 when a certificate is already installed on the destination,
    the CNAME record is missing, the limit of Let's Encrypt installations is reached, the hosting is not
    active yet or an operation is running; 403 when the mail server of the hosting does not accept
    certificates, or when the SSL certificates of the hosting are managed from its control panel (cPanel
    hostings)

    Args:
        hosting_id (int):
        body (HostingSslCertificateInstallRequest | Unset): SSL certificate to install on the
            hosting; with no body, a wildcard Let's Encrypt certificate for the website and the mail
            of a main hosting, or for the website of a subdomain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | TaskResponse]
    """

    kwargs = _get_kwargs(
        hosting_id=hosting_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    hosting_id: int,
    *,
    client: AuthenticatedClient,
    body: HostingSslCertificateInstallRequest | Unset = UNSET,
) -> ApiError | TaskResponse | None:
    """Install SSL certificate on hosting

     Installs a purchased SSL certificate on the hosting, or issues and installs a Let's Encrypt
    certificate, with the rules of the control panel. With DNS that are not on our nameservers, Let's
    Encrypt requires the CNAME record that delegates its DNS validation: `GET
    /api/v3/hostings/{hosting_id}/ssl-certificates/can-install` tells whether the installation can
    start, and which record to create. 409 when a certificate is already installed on the destination,
    the CNAME record is missing, the limit of Let's Encrypt installations is reached, the hosting is not
    active yet or an operation is running; 403 when the mail server of the hosting does not accept
    certificates, or when the SSL certificates of the hosting are managed from its control panel (cPanel
    hostings)

    Args:
        hosting_id (int):
        body (HostingSslCertificateInstallRequest | Unset): SSL certificate to install on the
            hosting; with no body, a wildcard Let's Encrypt certificate for the website and the mail
            of a main hosting, or for the website of a subdomain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | TaskResponse
    """

    return (
        await asyncio_detailed(
            hosting_id=hosting_id,
            client=client,
            body=body,
        )
    ).parsed
