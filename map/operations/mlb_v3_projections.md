<!-- Generated file — do not edit; regenerated with the SDK. -->

# MlbV3Projections — operations

Accessor: `client.mlb_v3_projections` · Source: `sports_data_io/apis/mlb_v3_projections.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mlb_v3_projections.mlb_v3_projections_depth_charts

- **Route**: `GET /v3/mlb/projections/{format}/DepthCharts`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_projections_depth_charts(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[TeamDepthChartMlbApi]`
- **Returns (raw)**: `ApiResult[list[TeamDepthChartMlbApi], MlbV3ProjectionsDepthChartsErrorBody]`
- **Error**: `MlbV3ProjectionsDepthChartsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamDepthChartMlbApi` | `sports_data_io/models/team_depth_chart_mlb_api.py` |
| `MlbV3ProjectionsDepthChartsErrorBody` | `sports_data_io/errors/mlb_v3_projections_depth_charts_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_projections.mlb_v3_projections_dfs_slate_ownership_projections_by_slate

- **Route**: `GET /v3/mlb/projections/{format}/DfsSlateOwnershipProjectionsBySlateID/{slateId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_projections_dfs_slate_ownership_projections_by_slate(slate_id: int, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slate_id`
- **Params**: `format_` — path `format` · `slate_id` — path `slateId`
- **Returns (parsed)**: `DfsSlateWithOwnershipProjectionMlbApi`
- **Returns (raw)**: `ApiResult[DfsSlateWithOwnershipProjectionMlbApi, MlbV3ProjectionsDfsSlateOwnershipProjectionsBySlateErrorBody]`
- **Error**: `MlbV3ProjectionsDfsSlateOwnershipProjectionsBySlateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `DfsSlateWithOwnershipProjectionMlbApi` | `sports_data_io/models/dfs_slate_with_ownership_projection_mlb_api.py` |
| `MlbV3ProjectionsDfsSlateOwnershipProjectionsBySlateErrorBody` | `sports_data_io/errors/mlb_v3_projections_dfs_slate_ownership_projections_by_slate_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_projections.mlb_v3_projections_dfs_slate_ownership_projections_upcoming

- **Route**: `GET /v3/mlb/projections/{format}/UpcomingDfsSlateOwnershipProjections`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_projections_dfs_slate_ownership_projections_upcoming(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[DfsSlateWithOwnershipProjectionMlbApi]`
- **Returns (raw)**: `ApiResult[list[DfsSlateWithOwnershipProjectionMlbApi], MlbV3ProjectionsDfsSlateOwnershipProjectionsUpcomingErrorBody]`
- **Error**: `MlbV3ProjectionsDfsSlateOwnershipProjectionsUpcomingErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `DfsSlateWithOwnershipProjectionMlbApi` | `sports_data_io/models/dfs_slate_with_ownership_projection_mlb_api.py` |
| `MlbV3ProjectionsDfsSlateOwnershipProjectionsUpcomingErrorBody` | `sports_data_io/errors/mlb_v3_projections_dfs_slate_ownership_projections_upcoming_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_projections.mlb_v3_projections_dfs_slates_by_date

- **Route**: `GET /v3/mlb/projections/{format}/DfsSlatesByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_projections_dfs_slates_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[DfsSlateMlbApi]`
- **Returns (raw)**: `ApiResult[list[DfsSlateMlbApi], MlbV3ProjectionsDfsSlatesByDateErrorBody]`
- **Error**: `MlbV3ProjectionsDfsSlatesByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `DfsSlateMlbApi` | `sports_data_io/models/dfs_slate_mlb_api.py` |
| `MlbV3ProjectionsDfsSlatesByDateErrorBody` | `sports_data_io/errors/mlb_v3_projections_dfs_slates_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_projections.mlb_v3_projections_player_details_by_injured

- **Route**: `GET /v3/mlb/projections/{format}/InjuredPlayers`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_projections_player_details_by_injured(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[PlayerMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerMlbApi], MlbV3ProjectionsPlayerDetailsByInjuredErrorBody]`
- **Error**: `MlbV3ProjectionsPlayerDetailsByInjuredErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerMlbApi` | `sports_data_io/models/player_mlb_api.py` |
| `MlbV3ProjectionsPlayerDetailsByInjuredErrorBody` | `sports_data_io/errors/mlb_v3_projections_player_details_by_injured_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_projections.mlb_v3_projections_projected_player_game_stats_by_date

- **Route**: `GET /v3/mlb/projections/{format}/PlayerGameProjectionStatsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_projections_projected_player_game_stats_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[PlayerGameProjectionMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerGameProjectionMlbApi], MlbV3ProjectionsProjectedPlayerGameStatsByDateErrorBody]`
- **Error**: `MlbV3ProjectionsProjectedPlayerGameStatsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameProjectionMlbApi` | `sports_data_io/models/player_game_projection_mlb_api.py` |
| `MlbV3ProjectionsProjectedPlayerGameStatsByDateErrorBody` | `sports_data_io/errors/mlb_v3_projections_projected_player_game_stats_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_projections.mlb_v3_projections_projected_player_season_stats_with_adp

- **Route**: `GET /v3/mlb/projections/{format}/PlayerSeasonProjectionStats/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_projections_projected_player_season_stats_with_adp(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[PlayerSeasonProjectionMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonProjectionMlbApi], MlbV3ProjectionsProjectedPlayerSeasonStatsWithAdpErrorBody]`
- **Error**: `MlbV3ProjectionsProjectedPlayerSeasonStatsWithAdpErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonProjectionMlbApi` | `sports_data_io/models/player_season_projection_mlb_api.py` |
| `MlbV3ProjectionsProjectedPlayerSeasonStatsWithAdpErrorBody` | `sports_data_io/errors/mlb_v3_projections_projected_player_season_stats_with_adp_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_projections.mlb_v3_projections_starting_lineups_by_date

- **Route**: `GET /v3/mlb/projections/{format}/StartingLineupsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_projections_starting_lineups_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[StartingLineupsMlbApi]`
- **Returns (raw)**: `ApiResult[list[StartingLineupsMlbApi], MlbV3ProjectionsStartingLineupsByDateErrorBody]`
- **Error**: `MlbV3ProjectionsStartingLineupsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `StartingLineupsMlbApi` | `sports_data_io/models/starting_lineups_mlb_api.py` |
| `MlbV3ProjectionsStartingLineupsByDateErrorBody` | `sports_data_io/errors/mlb_v3_projections_starting_lineups_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

