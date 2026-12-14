from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.golf_v3_headshots_headshots_error import (
    GolfV3HeadshotsHeadshotsErrorBody,
    golf_v3_headshots_headshots_error_mapper,
)
from ..models.enums.format import Format, FormatOrStr
from ..models.headshot_golf_api import HeadshotGolfApi
from ..server.server import Server


class GolfV3Headshots:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GolfV3HeadshotsWithRawResponse(client, server, auth)

    def golf_v3_headshots_headshots(
        self, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> list[HeadshotGolfApi]:
        """Headshots

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.golf_v3_headshots_headshots(format_=format_, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GolfV3HeadshotsWithRawResponse:
        return self._with_raw_response


class AsyncGolfV3Headshots:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGolfV3HeadshotsWithRawResponse(client, server, auth)

    async def golf_v3_headshots_headshots(
        self, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[HeadshotGolfApi]:
        """Headshots

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.golf_v3_headshots_headshots(format_=format_, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGolfV3HeadshotsWithRawResponse:
        return self._with_raw_response


class GolfV3HeadshotsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def golf_v3_headshots_headshots(
        self, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[HeadshotGolfApi], GolfV3HeadshotsHeadshotsErrorBody]:
        """Headshots

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/golf/headshots/{format}/Headshots"),
            path_params=[param[FormatOrStr]("format", format_)],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[HeadshotGolfApi]],
            error_mapper=golf_v3_headshots_headshots_error_mapper,
            request_options=request_options,
        )


class AsyncGolfV3HeadshotsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def golf_v3_headshots_headshots(
        self, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[HeadshotGolfApi], GolfV3HeadshotsHeadshotsErrorBody]:
        """Headshots

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/golf/headshots/{format}/Headshots"),
            path_params=[param[FormatOrStr]("format", format_)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[HeadshotGolfApi]],
            error_mapper=golf_v3_headshots_headshots_error_mapper,
            request_options=request_options,
        )
