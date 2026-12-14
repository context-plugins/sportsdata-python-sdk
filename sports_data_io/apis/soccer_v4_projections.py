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
from ..errors.soccer_v4_projections_dfs_slates_by_date_error import (
    SoccerV4ProjectionsDfsSlatesByDateErrorBody,
    soccer_v4_projections_dfs_slates_by_date_error_mapper,
)
from ..errors.soccer_v4_projections_player_details_by_injured_error import (
    SoccerV4ProjectionsPlayerDetailsByInjuredErrorBody,
    soccer_v4_projections_player_details_by_injured_error_mapper,
)
from ..errors.soccer_v4_projections_projected_player_game_stats_by_date_error import (
    SoccerV4ProjectionsProjectedPlayerGameStatsByDateErrorBody,
    soccer_v4_projections_projected_player_game_stats_by_date_error_mapper,
)
from ..errors.soccer_v4_projections_upcoming_dfs_slates_by_competition_error import (
    SoccerV4ProjectionsUpcomingDfsSlatesByCompetitionErrorBody,
    soccer_v4_projections_upcoming_dfs_slates_by_competition_error_mapper,
)
from ..models.dfs_slate_soccer_api import DfsSlateSoccerApi
from ..models.enums.format import Format, FormatOrStr
from ..models.player_game_projection_soccer_api import PlayerGameProjectionSoccerApi
from ..models.player_soccer_api import PlayerSoccerApi
from ..server.server import Server


class SoccerV4Projections:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SoccerV4ProjectionsWithRawResponse(client, server, auth)

    def soccer_v4_projections_dfs_slates_by_date(
        self,
        competition: str,
        date: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[DfsSlateSoccerApi]:
        """Returns DFS Slates which have not yet started, with their player and salary information.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            date: The date of the game(s). <br>Examples: <code>2020-02-18</code>
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.soccer_v4_projections_dfs_slates_by_date(
                competition, date, format_=format_, request_options=request_options
            ),
        )

    def soccer_v4_projections_player_details_by_injured(
        self,
        competition: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[PlayerSoccerApi]:
        """This endpoint provides all currently injured soccer players by competition, along with injury details.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.soccer_v4_projections_player_details_by_injured(
                competition, format_=format_, request_options=request_options
            ),
        )

    def soccer_v4_projections_projected_player_game_stats_by_date(
        self,
        competition: str,
        date: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[PlayerGameProjectionSoccerApi]:
        """SportsDataIO's proprietary projections, including DFS salary information and injuries, for fantasy players,
        called by date.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            date: The date of the game(s). <br>Examples: <code>2017-02-27</code>, <code>2017-09-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.soccer_v4_projections_projected_player_game_stats_by_date(
                competition, date, format_=format_, request_options=request_options
            ),
        )

    def soccer_v4_projections_upcoming_dfs_slates_by_competition(
        self,
        competition: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[DfsSlateSoccerApi]:
        """Returns upcoming DFS Slates which have not yet started, with their player and salary information, by
        competition.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.soccer_v4_projections_upcoming_dfs_slates_by_competition(
                competition, format_=format_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SoccerV4ProjectionsWithRawResponse:
        return self._with_raw_response


class AsyncSoccerV4Projections:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSoccerV4ProjectionsWithRawResponse(client, server, auth)

    async def soccer_v4_projections_dfs_slates_by_date(
        self,
        competition: str,
        date: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[DfsSlateSoccerApi]:
        """Returns DFS Slates which have not yet started, with their player and salary information.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            date: The date of the game(s). <br>Examples: <code>2020-02-18</code>
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.soccer_v4_projections_dfs_slates_by_date(
                competition, date, format_=format_, request_options=request_options
            ),
        )

    async def soccer_v4_projections_player_details_by_injured(
        self,
        competition: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[PlayerSoccerApi]:
        """This endpoint provides all currently injured soccer players by competition, along with injury details.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.soccer_v4_projections_player_details_by_injured(
                competition, format_=format_, request_options=request_options
            ),
        )

    async def soccer_v4_projections_projected_player_game_stats_by_date(
        self,
        competition: str,
        date: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[PlayerGameProjectionSoccerApi]:
        """SportsDataIO's proprietary projections, including DFS salary information and injuries, for fantasy players,
        called by date.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            date: The date of the game(s). <br>Examples: <code>2017-02-27</code>, <code>2017-09-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.soccer_v4_projections_projected_player_game_stats_by_date(
                competition, date, format_=format_, request_options=request_options
            ),
        )

    async def soccer_v4_projections_upcoming_dfs_slates_by_competition(
        self,
        competition: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[DfsSlateSoccerApi]:
        """Returns upcoming DFS Slates which have not yet started, with their player and salary information, by
        competition.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.soccer_v4_projections_upcoming_dfs_slates_by_competition(
                competition, format_=format_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSoccerV4ProjectionsWithRawResponse:
        return self._with_raw_response


class SoccerV4ProjectionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def soccer_v4_projections_dfs_slates_by_date(
        self,
        competition: str,
        date: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[DfsSlateSoccerApi], SoccerV4ProjectionsDfsSlatesByDateErrorBody]:
        """Returns DFS Slates which have not yet started, with their player and salary information.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            date: The date of the game(s). <br>Examples: <code>2020-02-18</code>
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v4/soccer/projections/{format}/DfsSlatesByDate/{competition}/{date}"),
            path_params=[
                param[FormatOrStr]("format", format_),
                param[str]("competition", competition),
                param[str]("date", date),
            ],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[DfsSlateSoccerApi]],
            error_mapper=soccer_v4_projections_dfs_slates_by_date_error_mapper,
            request_options=request_options,
        )

    def soccer_v4_projections_player_details_by_injured(
        self,
        competition: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[PlayerSoccerApi], SoccerV4ProjectionsPlayerDetailsByInjuredErrorBody]:
        """This endpoint provides all currently injured soccer players by competition, along with injury details.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v4/soccer/projections/{format}/InjuredPlayers/{competition}"),
            path_params=[param[FormatOrStr]("format", format_), param[str]("competition", competition)],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[PlayerSoccerApi]],
            error_mapper=soccer_v4_projections_player_details_by_injured_error_mapper,
            request_options=request_options,
        )

    def soccer_v4_projections_projected_player_game_stats_by_date(
        self,
        competition: str,
        date: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[PlayerGameProjectionSoccerApi], SoccerV4ProjectionsProjectedPlayerGameStatsByDateErrorBody]:
        """SportsDataIO's proprietary projections, including DFS salary information and injuries, for fantasy players,
        called by date.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            date: The date of the game(s). <br>Examples: <code>2017-02-27</code>, <code>2017-09-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v4/soccer/projections/{format}/PlayerGameProjectionStatsByDate/{competition}/{date}"
            ),
            path_params=[
                param[FormatOrStr]("format", format_),
                param[str]("competition", competition),
                param[str]("date", date),
            ],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[PlayerGameProjectionSoccerApi]],
            error_mapper=soccer_v4_projections_projected_player_game_stats_by_date_error_mapper,
            request_options=request_options,
        )

    def soccer_v4_projections_upcoming_dfs_slates_by_competition(
        self,
        competition: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[DfsSlateSoccerApi], SoccerV4ProjectionsUpcomingDfsSlatesByCompetitionErrorBody]:
        """Returns upcoming DFS Slates which have not yet started, with their player and salary information, by
        competition.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v4/soccer/projections/{format}/UpcomingDfsSlatesByCompetition/{competition}"
            ),
            path_params=[param[FormatOrStr]("format", format_), param[str]("competition", competition)],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[DfsSlateSoccerApi]],
            error_mapper=soccer_v4_projections_upcoming_dfs_slates_by_competition_error_mapper,
            request_options=request_options,
        )


class AsyncSoccerV4ProjectionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def soccer_v4_projections_dfs_slates_by_date(
        self,
        competition: str,
        date: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[DfsSlateSoccerApi], SoccerV4ProjectionsDfsSlatesByDateErrorBody]:
        """Returns DFS Slates which have not yet started, with their player and salary information.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            date: The date of the game(s). <br>Examples: <code>2020-02-18</code>
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v4/soccer/projections/{format}/DfsSlatesByDate/{competition}/{date}"),
            path_params=[
                param[FormatOrStr]("format", format_),
                param[str]("competition", competition),
                param[str]("date", date),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[DfsSlateSoccerApi]],
            error_mapper=soccer_v4_projections_dfs_slates_by_date_error_mapper,
            request_options=request_options,
        )

    async def soccer_v4_projections_player_details_by_injured(
        self,
        competition: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[PlayerSoccerApi], SoccerV4ProjectionsPlayerDetailsByInjuredErrorBody]:
        """This endpoint provides all currently injured soccer players by competition, along with injury details.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v4/soccer/projections/{format}/InjuredPlayers/{competition}"),
            path_params=[param[FormatOrStr]("format", format_), param[str]("competition", competition)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[PlayerSoccerApi]],
            error_mapper=soccer_v4_projections_player_details_by_injured_error_mapper,
            request_options=request_options,
        )

    async def soccer_v4_projections_projected_player_game_stats_by_date(
        self,
        competition: str,
        date: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[PlayerGameProjectionSoccerApi], SoccerV4ProjectionsProjectedPlayerGameStatsByDateErrorBody]:
        """SportsDataIO's proprietary projections, including DFS salary information and injuries, for fantasy players,
        called by date.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            date: The date of the game(s). <br>Examples: <code>2017-02-27</code>, <code>2017-09-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v4/soccer/projections/{format}/PlayerGameProjectionStatsByDate/{competition}/{date}"
            ),
            path_params=[
                param[FormatOrStr]("format", format_),
                param[str]("competition", competition),
                param[str]("date", date),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[PlayerGameProjectionSoccerApi]],
            error_mapper=soccer_v4_projections_projected_player_game_stats_by_date_error_mapper,
            request_options=request_options,
        )

    async def soccer_v4_projections_upcoming_dfs_slates_by_competition(
        self,
        competition: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[DfsSlateSoccerApi], SoccerV4ProjectionsUpcomingDfsSlatesByCompetitionErrorBody]:
        """Returns upcoming DFS Slates which have not yet started, with their player and salary information, by
        competition.

        Args:
            competition: An indication of a soccer competition/league. This value can be the CompetitionId or the
                Competition Key. Possible values include: <code>EPL</code>, <code>1</code>, <code>MLS</code>,
                <code>8</code>, etc.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v4/soccer/projections/{format}/UpcomingDfsSlatesByCompetition/{competition}"
            ),
            path_params=[param[FormatOrStr]("format", format_), param[str]("competition", competition)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[DfsSlateSoccerApi]],
            error_mapper=soccer_v4_projections_upcoming_dfs_slates_by_competition_error_mapper,
            request_options=request_options,
        )
