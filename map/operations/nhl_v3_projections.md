<!-- Generated file — do not edit; regenerated with the SDK. -->

# NhlV3Projections — operations

Accessor: `client.nhl_v3_projections` · Source: `sports_data_io/apis/nhl_v3_projections.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.nhl_v3_projections.nhl_v3_projections_dfs_slates_by_date

- **Route**: `GET /v3/nhl/projections/{format}/DfsSlatesByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nhl_v3_projections_dfs_slates_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[DfsSlateNhlApi]`
- **Returns (raw)**: `ApiResult[list[DfsSlateNhlApi], NhlV3ProjectionsDfsSlatesByDateErrorBody]`
- **Error**: `NhlV3ProjectionsDfsSlatesByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `DfsSlateNhlApi` | `sports_data_io/models/dfs_slate_nhl_api.py` |
| `NhlV3ProjectionsDfsSlatesByDateErrorBody` | `sports_data_io/errors/nhl_v3_projections_dfs_slates_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nhl_v3_projections.nhl_v3_projections_player_details_by_injured

- **Route**: `GET /v3/nhl/projections/{format}/InjuredPlayers`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nhl_v3_projections_player_details_by_injured(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[PlayerNhlApi]`
- **Returns (raw)**: `ApiResult[list[PlayerNhlApi], NhlV3ProjectionsPlayerDetailsByInjuredErrorBody]`
- **Error**: `NhlV3ProjectionsPlayerDetailsByInjuredErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerNhlApi` | `sports_data_io/models/player_nhl_api.py` |
| `NhlV3ProjectionsPlayerDetailsByInjuredErrorBody` | `sports_data_io/errors/nhl_v3_projections_player_details_by_injured_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nhl_v3_projections.nhl_v3_projections_projected_player_game_stats_by_date

- **Route**: `GET /v3/nhl/projections/{format}/PlayerGameProjectionStatsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nhl_v3_projections_projected_player_game_stats_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[PlayerGameProjectionNhlApi]`
- **Returns (raw)**: `ApiResult[list[PlayerGameProjectionNhlApi], NhlV3ProjectionsProjectedPlayerGameStatsByDateErrorBody]`
- **Error**: `NhlV3ProjectionsProjectedPlayerGameStatsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameProjectionNhlApi` | `sports_data_io/models/player_game_projection_nhl_api.py` |
| `NhlV3ProjectionsProjectedPlayerGameStatsByDateErrorBody` | `sports_data_io/errors/nhl_v3_projections_projected_player_game_stats_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nhl_v3_projections.nhl_v3_projections_starting_goaltenders_by_date

- **Route**: `GET /v3/nhl/projections/{format}/StartingGoaltendersByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nhl_v3_projections_starting_goaltenders_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[StartingGoaltenders]`
- **Returns (raw)**: `ApiResult[list[StartingGoaltenders], NhlV3ProjectionsStartingGoaltendersByDateErrorBody]`
- **Error**: `NhlV3ProjectionsStartingGoaltendersByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `StartingGoaltenders` | `sports_data_io/models/starting_goaltenders.py` |
| `NhlV3ProjectionsStartingGoaltendersByDateErrorBody` | `sports_data_io/errors/nhl_v3_projections_starting_goaltenders_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

