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
from ..errors.mlb_v3_projections_depth_charts_error import (
    MlbV3ProjectionsDepthChartsErrorBody,
    mlb_v3_projections_depth_charts_error_mapper,
)
from ..errors.mlb_v3_projections_dfs_slate_ownership_projections_by_slate_error import (
    MlbV3ProjectionsDfsSlateOwnershipProjectionsBySlateErrorBody,
    mlb_v3_projections_dfs_slate_ownership_projections_by_slate_error_mapper,
)
from ..errors.mlb_v3_projections_dfs_slate_ownership_projections_upcoming_error import (
    MlbV3ProjectionsDfsSlateOwnershipProjectionsUpcomingErrorBody,
    mlb_v3_projections_dfs_slate_ownership_projections_upcoming_error_mapper,
)
from ..errors.mlb_v3_projections_dfs_slates_by_date_error import (
    MlbV3ProjectionsDfsSlatesByDateErrorBody,
    mlb_v3_projections_dfs_slates_by_date_error_mapper,
)
from ..errors.mlb_v3_projections_player_details_by_injured_error import (
    MlbV3ProjectionsPlayerDetailsByInjuredErrorBody,
    mlb_v3_projections_player_details_by_injured_error_mapper,
)
from ..errors.mlb_v3_projections_projected_player_game_stats_by_date_error import (
    MlbV3ProjectionsProjectedPlayerGameStatsByDateErrorBody,
    mlb_v3_projections_projected_player_game_stats_by_date_error_mapper,
)
from ..errors.mlb_v3_projections_projected_player_season_stats_with_adp_error import (
    MlbV3ProjectionsProjectedPlayerSeasonStatsWithAdpErrorBody,
    mlb_v3_projections_projected_player_season_stats_with_adp_error_mapper,
)
from ..errors.mlb_v3_projections_starting_lineups_by_date_error import (
    MlbV3ProjectionsStartingLineupsByDateErrorBody,
    mlb_v3_projections_starting_lineups_by_date_error_mapper,
)
from ..models.dfs_slate_mlb_api import DfsSlateMlbApi
from ..models.dfs_slate_with_ownership_projection_mlb_api import DfsSlateWithOwnershipProjectionMlbApi
from ..models.enums.format import Format, FormatOrStr
from ..models.player_game_projection_mlb_api import PlayerGameProjectionMlbApi
from ..models.player_mlb_api import PlayerMlbApi
from ..models.player_season_projection_mlb_api import PlayerSeasonProjectionMlbApi
from ..models.starting_lineups_mlb_api import StartingLineupsMlbApi
from ..models.team_depth_chart_mlb_api import TeamDepthChartMlbApi
from ..server.server import Server


class MlbV3Projections:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MlbV3ProjectionsWithRawResponse(client, server, auth)

    def mlb_v3_projections_depth_charts(
        self, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> list[TeamDepthChartMlbApi]:
        """Returns Depth Charts for all active MLB teams.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.mlb_v3_projections_depth_charts(format_=format_, request_options=request_options)
        )

    def mlb_v3_projections_dfs_slate_ownership_projections_by_slate(
        self, slate_id: int, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> DfsSlateWithOwnershipProjectionMlbApi:
        """Slate Ownership Projections for a specific slate. Projections are for Guaranteed Prize Pool (GPP) format
        ownership. Will return an empty list if the slate is not yet projected or not a slate we have projections for.

        Args:
            slate_id: SlateID of the DFS Slate you wish to get ownership projections for. Will have an empty
                SlateOwnershipProjections if this slate was not projected
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.mlb_v3_projections_dfs_slate_ownership_projections_by_slate(
                slate_id, format_=format_, request_options=request_options
            ),
        )

    def mlb_v3_projections_dfs_slate_ownership_projections_upcoming(
        self, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> list[DfsSlateWithOwnershipProjectionMlbApi]:
        """Returns DFS Slates which have not yet started for which we have DFS Ownership projections.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.mlb_v3_projections_dfs_slate_ownership_projections_upcoming(
                format_=format_, request_options=request_options
            ),
        )

    def mlb_v3_projections_dfs_slates_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> list[DfsSlateMlbApi]:
        """Returns DFS Slates which have not yet started for which we have DFS projections.

        Args:
            date: The date of the slates. <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.mlb_v3_projections_dfs_slates_by_date(
                date, format_=format_, request_options=request_options
            ),
        )

    def mlb_v3_projections_player_details_by_injured(
        self, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> list[PlayerMlbApi]:
        """This endpoint provides all currently injured MLB players, along with injury details.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.mlb_v3_projections_player_details_by_injured(
                format_=format_, request_options=request_options
            ),
        )

    def mlb_v3_projections_projected_player_game_stats_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> list[PlayerGameProjectionMlbApi]:
        """SportsDataIO's proprietary projections, including DFS salary information and injuries, for fantasy players,
        called by date.

        Args:
            date: The date of the game(s). <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.mlb_v3_projections_projected_player_game_stats_by_date(
                date, format_=format_, request_options=request_options
            ),
        )

    def mlb_v3_projections_projected_player_season_stats_with_adp(
        self, season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> list[PlayerSeasonProjectionMlbApi]:
        """SportsDataIO's proprietary projections, including average draft position, for all active players for the
        season.

        Args:
            season: Year of the season. <br>Examples: <code>2017</code>, <code>2018</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.mlb_v3_projections_projected_player_season_stats_with_adp(
                season, format_=format_, request_options=request_options
            ),
        )

    def mlb_v3_projections_starting_lineups_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> list[StartingLineupsMlbApi]:
        """Returns both projected and confirmed starting lineups for all games on a given date.

        Args:
            date: The date of the slates. <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            self._with_raw_response.mlb_v3_projections_starting_lineups_by_date(
                date, format_=format_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MlbV3ProjectionsWithRawResponse:
        return self._with_raw_response


class AsyncMlbV3Projections:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMlbV3ProjectionsWithRawResponse(client, server, auth)

    async def mlb_v3_projections_depth_charts(
        self, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[TeamDepthChartMlbApi]:
        """Returns Depth Charts for all active MLB teams.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.mlb_v3_projections_depth_charts(
                format_=format_, request_options=request_options
            ),
        )

    async def mlb_v3_projections_dfs_slate_ownership_projections_by_slate(
        self,
        slate_id: int,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DfsSlateWithOwnershipProjectionMlbApi:
        """Slate Ownership Projections for a specific slate. Projections are for Guaranteed Prize Pool (GPP) format
        ownership. Will return an empty list if the slate is not yet projected or not a slate we have projections for.

        Args:
            slate_id: SlateID of the DFS Slate you wish to get ownership projections for. Will have an empty
                SlateOwnershipProjections if this slate was not projected
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.mlb_v3_projections_dfs_slate_ownership_projections_by_slate(
                slate_id, format_=format_, request_options=request_options
            ),
        )

    async def mlb_v3_projections_dfs_slate_ownership_projections_upcoming(
        self, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[DfsSlateWithOwnershipProjectionMlbApi]:
        """Returns DFS Slates which have not yet started for which we have DFS Ownership projections.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.mlb_v3_projections_dfs_slate_ownership_projections_upcoming(
                format_=format_, request_options=request_options
            ),
        )

    async def mlb_v3_projections_dfs_slates_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[DfsSlateMlbApi]:
        """Returns DFS Slates which have not yet started for which we have DFS projections.

        Args:
            date: The date of the slates. <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.mlb_v3_projections_dfs_slates_by_date(
                date, format_=format_, request_options=request_options
            ),
        )

    async def mlb_v3_projections_player_details_by_injured(
        self, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[PlayerMlbApi]:
        """This endpoint provides all currently injured MLB players, along with injury details.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.mlb_v3_projections_player_details_by_injured(
                format_=format_, request_options=request_options
            ),
        )

    async def mlb_v3_projections_projected_player_game_stats_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[PlayerGameProjectionMlbApi]:
        """SportsDataIO's proprietary projections, including DFS salary information and injuries, for fantasy players,
        called by date.

        Args:
            date: The date of the game(s). <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.mlb_v3_projections_projected_player_game_stats_by_date(
                date, format_=format_, request_options=request_options
            ),
        )

    async def mlb_v3_projections_projected_player_season_stats_with_adp(
        self,
        season: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[PlayerSeasonProjectionMlbApi]:
        """SportsDataIO's proprietary projections, including average draft position, for all active players for the
        season.

        Args:
            season: Year of the season. <br>Examples: <code>2017</code>, <code>2018</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.mlb_v3_projections_projected_player_season_stats_with_adp(
                season, format_=format_, request_options=request_options
            ),
        )

    async def mlb_v3_projections_starting_lineups_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[StartingLineupsMlbApi]:
        """Returns both projected and confirmed starting lineups for all games on a given date.

        Args:
            date: The date of the slates. <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Unauthorized ``error`` is ``Unauthorized | RawError``."""
        return unwrap(
            await self._with_raw_response.mlb_v3_projections_starting_lineups_by_date(
                date, format_=format_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMlbV3ProjectionsWithRawResponse:
        return self._with_raw_response


class MlbV3ProjectionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def mlb_v3_projections_depth_charts(
        self, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[TeamDepthChartMlbApi], MlbV3ProjectionsDepthChartsErrorBody]:
        """Returns Depth Charts for all active MLB teams.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/DepthCharts"),
            path_params=[param[FormatOrStr]("format", format_)],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[TeamDepthChartMlbApi]],
            error_mapper=mlb_v3_projections_depth_charts_error_mapper,
            request_options=request_options,
        )

    def mlb_v3_projections_dfs_slate_ownership_projections_by_slate(
        self, slate_id: int, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DfsSlateWithOwnershipProjectionMlbApi, MlbV3ProjectionsDfsSlateOwnershipProjectionsBySlateErrorBody]:
        """Slate Ownership Projections for a specific slate. Projections are for Guaranteed Prize Pool (GPP) format
        ownership. Will return an empty list if the slate is not yet projected or not a slate we have projections for.

        Args:
            slate_id: SlateID of the DFS Slate you wish to get ownership projections for. Will have an empty
                SlateOwnershipProjections if this slate was not projected
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v3/mlb/projections/{format}/DfsSlateOwnershipProjectionsBySlateID/{slateId}"
            ),
            path_params=[param[FormatOrStr]("format", format_), param[int]("slateId", slate_id)],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[DfsSlateWithOwnershipProjectionMlbApi],
            error_mapper=mlb_v3_projections_dfs_slate_ownership_projections_by_slate_error_mapper,
            request_options=request_options,
        )

    def mlb_v3_projections_dfs_slate_ownership_projections_upcoming(
        self, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[DfsSlateWithOwnershipProjectionMlbApi], MlbV3ProjectionsDfsSlateOwnershipProjectionsUpcomingErrorBody
    ]:
        """Returns DFS Slates which have not yet started for which we have DFS Ownership projections.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/UpcomingDfsSlateOwnershipProjections"),
            path_params=[param[FormatOrStr]("format", format_)],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[DfsSlateWithOwnershipProjectionMlbApi]],
            error_mapper=mlb_v3_projections_dfs_slate_ownership_projections_upcoming_error_mapper,
            request_options=request_options,
        )

    def mlb_v3_projections_dfs_slates_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[DfsSlateMlbApi], MlbV3ProjectionsDfsSlatesByDateErrorBody]:
        """Returns DFS Slates which have not yet started for which we have DFS projections.

        Args:
            date: The date of the slates. <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/DfsSlatesByDate/{date}"),
            path_params=[param[FormatOrStr]("format", format_), param[str]("date", date)],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[DfsSlateMlbApi]],
            error_mapper=mlb_v3_projections_dfs_slates_by_date_error_mapper,
            request_options=request_options,
        )

    def mlb_v3_projections_player_details_by_injured(
        self, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[PlayerMlbApi], MlbV3ProjectionsPlayerDetailsByInjuredErrorBody]:
        """This endpoint provides all currently injured MLB players, along with injury details.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/InjuredPlayers"),
            path_params=[param[FormatOrStr]("format", format_)],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[PlayerMlbApi]],
            error_mapper=mlb_v3_projections_player_details_by_injured_error_mapper,
            request_options=request_options,
        )

    def mlb_v3_projections_projected_player_game_stats_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[PlayerGameProjectionMlbApi], MlbV3ProjectionsProjectedPlayerGameStatsByDateErrorBody]:
        """SportsDataIO's proprietary projections, including DFS salary information and injuries, for fantasy players,
        called by date.

        Args:
            date: The date of the game(s). <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/PlayerGameProjectionStatsByDate/{date}"),
            path_params=[param[FormatOrStr]("format", format_), param[str]("date", date)],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[PlayerGameProjectionMlbApi]],
            error_mapper=mlb_v3_projections_projected_player_game_stats_by_date_error_mapper,
            request_options=request_options,
        )

    def mlb_v3_projections_projected_player_season_stats_with_adp(
        self, season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[PlayerSeasonProjectionMlbApi], MlbV3ProjectionsProjectedPlayerSeasonStatsWithAdpErrorBody]:
        """SportsDataIO's proprietary projections, including average draft position, for all active players for the
        season.

        Args:
            season: Year of the season. <br>Examples: <code>2017</code>, <code>2018</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/PlayerSeasonProjectionStats/{season}"),
            path_params=[param[FormatOrStr]("format", format_), param[str]("season", season)],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[PlayerSeasonProjectionMlbApi]],
            error_mapper=mlb_v3_projections_projected_player_season_stats_with_adp_error_mapper,
            request_options=request_options,
        )

    def mlb_v3_projections_starting_lineups_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[StartingLineupsMlbApi], MlbV3ProjectionsStartingLineupsByDateErrorBody]:
        """Returns both projected and confirmed starting lineups for all games on a given date.

        Args:
            date: The date of the slates. <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/StartingLineupsByDate/{date}"),
            path_params=[param[FormatOrStr]("format", format_), param[str]("date", date)],
            auth_scheme=AnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=json_decoder[list[StartingLineupsMlbApi]],
            error_mapper=mlb_v3_projections_starting_lineups_by_date_error_mapper,
            request_options=request_options,
        )


class AsyncMlbV3ProjectionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def mlb_v3_projections_depth_charts(
        self, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[TeamDepthChartMlbApi], MlbV3ProjectionsDepthChartsErrorBody]:
        """Returns Depth Charts for all active MLB teams.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/DepthCharts"),
            path_params=[param[FormatOrStr]("format", format_)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[TeamDepthChartMlbApi]],
            error_mapper=mlb_v3_projections_depth_charts_error_mapper,
            request_options=request_options,
        )

    async def mlb_v3_projections_dfs_slate_ownership_projections_by_slate(
        self,
        slate_id: int,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DfsSlateWithOwnershipProjectionMlbApi, MlbV3ProjectionsDfsSlateOwnershipProjectionsBySlateErrorBody]:
        """Slate Ownership Projections for a specific slate. Projections are for Guaranteed Prize Pool (GPP) format
        ownership. Will return an empty list if the slate is not yet projected or not a slate we have projections for.

        Args:
            slate_id: SlateID of the DFS Slate you wish to get ownership projections for. Will have an empty
                SlateOwnershipProjections if this slate was not projected
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v3/mlb/projections/{format}/DfsSlateOwnershipProjectionsBySlateID/{slateId}"
            ),
            path_params=[param[FormatOrStr]("format", format_), param[int]("slateId", slate_id)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[DfsSlateWithOwnershipProjectionMlbApi],
            error_mapper=mlb_v3_projections_dfs_slate_ownership_projections_by_slate_error_mapper,
            request_options=request_options,
        )

    async def mlb_v3_projections_dfs_slate_ownership_projections_upcoming(
        self, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[DfsSlateWithOwnershipProjectionMlbApi], MlbV3ProjectionsDfsSlateOwnershipProjectionsUpcomingErrorBody
    ]:
        """Returns DFS Slates which have not yet started for which we have DFS Ownership projections.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/UpcomingDfsSlateOwnershipProjections"),
            path_params=[param[FormatOrStr]("format", format_)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[DfsSlateWithOwnershipProjectionMlbApi]],
            error_mapper=mlb_v3_projections_dfs_slate_ownership_projections_upcoming_error_mapper,
            request_options=request_options,
        )

    async def mlb_v3_projections_dfs_slates_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[DfsSlateMlbApi], MlbV3ProjectionsDfsSlatesByDateErrorBody]:
        """Returns DFS Slates which have not yet started for which we have DFS projections.

        Args:
            date: The date of the slates. <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/DfsSlatesByDate/{date}"),
            path_params=[param[FormatOrStr]("format", format_), param[str]("date", date)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[DfsSlateMlbApi]],
            error_mapper=mlb_v3_projections_dfs_slates_by_date_error_mapper,
            request_options=request_options,
        )

    async def mlb_v3_projections_player_details_by_injured(
        self, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[PlayerMlbApi], MlbV3ProjectionsPlayerDetailsByInjuredErrorBody]:
        """This endpoint provides all currently injured MLB players, along with injury details.

        Args:
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/InjuredPlayers"),
            path_params=[param[FormatOrStr]("format", format_)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[PlayerMlbApi]],
            error_mapper=mlb_v3_projections_player_details_by_injured_error_mapper,
            request_options=request_options,
        )

    async def mlb_v3_projections_projected_player_game_stats_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[PlayerGameProjectionMlbApi], MlbV3ProjectionsProjectedPlayerGameStatsByDateErrorBody]:
        """SportsDataIO's proprietary projections, including DFS salary information and injuries, for fantasy players,
        called by date.

        Args:
            date: The date of the game(s). <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/PlayerGameProjectionStatsByDate/{date}"),
            path_params=[param[FormatOrStr]("format", format_), param[str]("date", date)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[PlayerGameProjectionMlbApi]],
            error_mapper=mlb_v3_projections_projected_player_game_stats_by_date_error_mapper,
            request_options=request_options,
        )

    async def mlb_v3_projections_projected_player_season_stats_with_adp(
        self,
        season: str,
        *,
        format_: FormatOrStr = Format.JSON,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[PlayerSeasonProjectionMlbApi], MlbV3ProjectionsProjectedPlayerSeasonStatsWithAdpErrorBody]:
        """SportsDataIO's proprietary projections, including average draft position, for all active players for the
        season.

        Args:
            season: Year of the season. <br>Examples: <code>2017</code>, <code>2018</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/PlayerSeasonProjectionStats/{season}"),
            path_params=[param[FormatOrStr]("format", format_), param[str]("season", season)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[PlayerSeasonProjectionMlbApi]],
            error_mapper=mlb_v3_projections_projected_player_season_stats_with_adp_error_mapper,
            request_options=request_options,
        )

    async def mlb_v3_projections_starting_lineups_by_date(
        self, date: str, *, format_: FormatOrStr = Format.JSON, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[StartingLineupsMlbApi], MlbV3ProjectionsStartingLineupsByDateErrorBody]:
        """Returns both projected and confirmed starting lineups for all games on a given date.

        Args:
            date: The date of the slates. <br>Examples: <code>2017-JUL-31</code>, <code>2017-SEP-01</code>.
            format_: Desired response format. Valid entries are <code>JSON</code> or <code>XML</code>.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v3/mlb/projections/{format}/StartingLineupsByDate/{date}"),
            path_params=[param[FormatOrStr]("format", format_), param[str]("date", date)],
            auth_scheme=AsyncAnySchemes(self._auth.api_key_header, self._auth.api_key_query),
            decoder=async_json_decoder[list[StartingLineupsMlbApi]],
            error_mapper=mlb_v3_projections_starting_lineups_by_date_error_mapper,
            request_options=request_options,
        )
