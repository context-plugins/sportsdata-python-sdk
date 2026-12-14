<!-- Generated file — do not edit; regenerated with the SDK. -->

# NflV3Projections — operations

Accessor: `client.nfl_v3_projections` · Source: `sports_data_io/apis/nfl_v3_projections.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.nfl_v3_projections.nfl_v3_projections_dfs_slate_ownership_projections_by_slate

- **Route**: `GET /v3/nfl/projections/{format}/DfsSlateOwnershipProjectionsBySlateID/{slateId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_dfs_slate_ownership_projections_by_slate(slate_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slate_id`
- **Params**: `format_` — path `format` · `slate_id` — path `slateId`
- **Returns (parsed)**: `DfsSlateWithOwnershipProjection`
- **Returns (raw)**: `ApiResult[DfsSlateWithOwnershipProjection, NflV3ProjectionsDfsSlateOwnershipProjectionsBySlateErrorBody]`
- **Error**: `NflV3ProjectionsDfsSlateOwnershipProjectionsBySlateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `DfsSlateWithOwnershipProjection` | `sports_data_io/models/dfs_slate_with_ownership_projection.py` |
| `NflV3ProjectionsDfsSlateOwnershipProjectionsBySlateErrorBody` | `sports_data_io/errors/nfl_v3_projections_dfs_slate_ownership_projections_by_slate_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_dfs_slate_ownership_projections_upcoming

- **Route**: `GET /v3/nfl/projections/{format}/UpcomingDfsSlateOwnershipProjections`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_dfs_slate_ownership_projections_upcoming(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[DfsSlateWithOwnershipProjection]`
- **Returns (raw)**: `ApiResult[list[DfsSlateWithOwnershipProjection], NflV3ProjectionsDfsSlateOwnershipProjectionsUpcomingErrorBody]`
- **Error**: `NflV3ProjectionsDfsSlateOwnershipProjectionsUpcomingErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `DfsSlateWithOwnershipProjection` | `sports_data_io/models/dfs_slate_with_ownership_projection.py` |
| `NflV3ProjectionsDfsSlateOwnershipProjectionsUpcomingErrorBody` | `sports_data_io/errors/nfl_v3_projections_dfs_slate_ownership_projections_upcoming_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_dfs_slates_by_date

- **Route**: `GET /v3/nfl/projections/{format}/DfsSlatesByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_dfs_slates_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[DfsSlate]`
- **Returns (raw)**: `ApiResult[list[DfsSlate], NflV3ProjectionsDfsSlatesByDateErrorBody]`
- **Error**: `NflV3ProjectionsDfsSlatesByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `DfsSlate` | `sports_data_io/models/dfs_slate.py` |
| `NflV3ProjectionsDfsSlatesByDateErrorBody` | `sports_data_io/errors/nfl_v3_projections_dfs_slates_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_dfs_slates_by_week

- **Route**: `GET /v3/nfl/projections/{format}/DfsSlatesByWeek/{season}/{week}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_dfs_slates_by_week(season: str, week: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `week`
- **Params**: `format_` — path `format` · `season` — path · `week` — path
- **Returns (parsed)**: `list[DfsSlate]`
- **Returns (raw)**: `ApiResult[list[DfsSlate], NflV3ProjectionsDfsSlatesByWeekErrorBody]`
- **Error**: `NflV3ProjectionsDfsSlatesByWeekErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `DfsSlate` | `sports_data_io/models/dfs_slate.py` |
| `NflV3ProjectionsDfsSlatesByWeekErrorBody` | `sports_data_io/errors/nfl_v3_projections_dfs_slates_by_week_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_idp_projected_player_game_stats_by_team

- **Route**: `GET /v3/nfl/projections/{format}/IdpPlayerGameProjectionStatsByTeam/{season}/{week}/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_idp_projected_player_game_stats_by_team(season: str, week: str, team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `week`, `team`
- **Params**: `format_` — path `format` · `season` — path · `week` — path · `team` — path
- **Returns (parsed)**: `list[PlayerGameProjection]`
- **Returns (raw)**: `ApiResult[list[PlayerGameProjection], NflV3ProjectionsIdpProjectedPlayerGameStatsByTeamErrorBody]`
- **Error**: `NflV3ProjectionsIdpProjectedPlayerGameStatsByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameProjection` | `sports_data_io/models/player_game_projection.py` |
| `NflV3ProjectionsIdpProjectedPlayerGameStatsByTeamErrorBody` | `sports_data_io/errors/nfl_v3_projections_idp_projected_player_game_stats_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_idp_projected_player_game_stats_by_week

- **Route**: `GET /v3/nfl/projections/{format}/IdpPlayerGameProjectionStatsByWeek/{season}/{week}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_idp_projected_player_game_stats_by_week(season: str, week: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `week`
- **Params**: `format_` — path `format` · `season` — path · `week` — path
- **Returns (parsed)**: `list[PlayerGameProjection]`
- **Returns (raw)**: `ApiResult[list[PlayerGameProjection], NflV3ProjectionsIdpProjectedPlayerGameStatsByWeekErrorBody]`
- **Error**: `NflV3ProjectionsIdpProjectedPlayerGameStatsByWeekErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameProjection` | `sports_data_io/models/player_game_projection.py` |
| `NflV3ProjectionsIdpProjectedPlayerGameStatsByWeekErrorBody` | `sports_data_io/errors/nfl_v3_projections_idp_projected_player_game_stats_by_week_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_player_details_by_injured

- **Route**: `GET /v3/nfl/projections/{format}/InjuredPlayers`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_player_details_by_injured(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[Player]`
- **Returns (raw)**: `ApiResult[list[Player], NflV3ProjectionsPlayerDetailsByInjuredErrorBody]`
- **Error**: `NflV3ProjectionsPlayerDetailsByInjuredErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `Player` | `sports_data_io/models/player.py` |
| `NflV3ProjectionsPlayerDetailsByInjuredErrorBody` | `sports_data_io/errors/nfl_v3_projections_player_details_by_injured_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_projected_fantasy_defense_game_stats_with_dfs_salaries

- **Route**: `GET /v3/nfl/projections/{format}/FantasyDefenseProjectionsByGame/{season}/{week}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_projected_fantasy_defense_game_stats_with_dfs_salaries(season: str, week: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `week`
- **Params**: `format_` — path `format` · `season` — path · `week` — path
- **Returns (parsed)**: `list[FantasyDefenseGameProjection]`
- **Returns (raw)**: `ApiResult[list[FantasyDefenseGameProjection], NflV3ProjectionsProjectedFantasyDefenseGameStatsWithDfsSalariesErrorBody]`
- **Error**: `NflV3ProjectionsProjectedFantasyDefenseGameStatsWithDfsSalariesErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `FantasyDefenseGameProjection` | `sports_data_io/models/fantasy_defense_game_projection.py` |
| `NflV3ProjectionsProjectedFantasyDefenseGameStatsWithDfsSalariesErrorBody` | `sports_data_io/errors/nfl_v3_projections_projected_fantasy_defense_game_stats_with_dfs_salaries_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_projected_fantasy_defense_season_stats_with_adp

- **Route**: `GET /v3/nfl/projections/{format}/FantasyDefenseProjectionsBySeason/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_projected_fantasy_defense_season_stats_with_adp(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[FantasyDefenseSeasonProjection]`
- **Returns (raw)**: `ApiResult[list[FantasyDefenseSeasonProjection], NflV3ProjectionsProjectedFantasyDefenseSeasonStatsWithAdpErrorBody]`
- **Error**: `NflV3ProjectionsProjectedFantasyDefenseSeasonStatsWithAdpErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `FantasyDefenseSeasonProjection` | `sports_data_io/models/fantasy_defense_season_projection.py` |
| `NflV3ProjectionsProjectedFantasyDefenseSeasonStatsWithAdpErrorBody` | `sports_data_io/errors/nfl_v3_projections_projected_fantasy_defense_season_stats_with_adp_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_projected_player_game_stats_by_team

- **Route**: `GET /v3/nfl/projections/{format}/PlayerGameProjectionStatsByTeam/{season}/{week}/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_projected_player_game_stats_by_team(season: str, week: str, team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `week`, `team`
- **Params**: `format_` — path `format` · `season` — path · `week` — path · `team` — path
- **Returns (parsed)**: `list[PlayerGameProjection]`
- **Returns (raw)**: `ApiResult[list[PlayerGameProjection], NflV3ProjectionsProjectedPlayerGameStatsByTeamErrorBody]`
- **Error**: `NflV3ProjectionsProjectedPlayerGameStatsByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameProjection` | `sports_data_io/models/player_game_projection.py` |
| `NflV3ProjectionsProjectedPlayerGameStatsByTeamErrorBody` | `sports_data_io/errors/nfl_v3_projections_projected_player_game_stats_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_projected_player_game_stats_by_week

- **Route**: `GET /v3/nfl/projections/{format}/PlayerGameProjectionStatsByWeek/{season}/{week}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_projected_player_game_stats_by_week(season: str, week: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `week`
- **Params**: `format_` — path `format` · `season` — path · `week` — path
- **Returns (parsed)**: `list[PlayerGameProjection]`
- **Returns (raw)**: `ApiResult[list[PlayerGameProjection], NflV3ProjectionsProjectedPlayerGameStatsByWeekErrorBody]`
- **Error**: `NflV3ProjectionsProjectedPlayerGameStatsByWeekErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameProjection` | `sports_data_io/models/player_game_projection.py` |
| `NflV3ProjectionsProjectedPlayerGameStatsByWeekErrorBody` | `sports_data_io/errors/nfl_v3_projections_projected_player_game_stats_by_week_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_projected_player_season_stats_with_adp

- **Route**: `GET /v3/nfl/projections/{format}/PlayerSeasonProjectionStats/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_projected_player_season_stats_with_adp(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[PlayerSeasonProjection]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonProjection], NflV3ProjectionsProjectedPlayerSeasonStatsWithAdpErrorBody]`
- **Error**: `NflV3ProjectionsProjectedPlayerSeasonStatsWithAdpErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonProjection` | `sports_data_io/models/player_season_projection.py` |
| `NflV3ProjectionsProjectedPlayerSeasonStatsWithAdpErrorBody` | `sports_data_io/errors/nfl_v3_projections_projected_player_season_stats_with_adp_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nfl_v3_projections.nfl_v3_projections_projected_player_season_stats_with_adp_by_team

- **Route**: `GET /v3/nfl/projections/{format}/PlayerSeasonProjectionStatsByTeam/{season}/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nfl_v3_projections_projected_player_season_stats_with_adp_by_team(season: str, team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `team`
- **Params**: `format_` — path `format` · `season` — path · `team` — path
- **Returns (parsed)**: `list[PlayerSeasonProjection]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonProjection], NflV3ProjectionsProjectedPlayerSeasonStatsWithAdpByTeamErrorBody]`
- **Error**: `NflV3ProjectionsProjectedPlayerSeasonStatsWithAdpByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonProjection` | `sports_data_io/models/player_season_projection.py` |
| `NflV3ProjectionsProjectedPlayerSeasonStatsWithAdpByTeamErrorBody` | `sports_data_io/errors/nfl_v3_projections_projected_player_season_stats_with_adp_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

