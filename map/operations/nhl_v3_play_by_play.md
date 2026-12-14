<!-- Generated file — do not edit; regenerated with the SDK. -->

# NhlV3PlayByPlay — operations

Accessor: `client.nhl_v3_play_by_play` · Source: `sports_data_io/apis/nhl_v3_play_by_play.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.nhl_v3_play_by_play.nhl_v3_pbp_play_by_play_final

- **Route**: `GET /v3/nhl/pbp/{format}/PlayByPlayFinal/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nhl_v3_pbp_play_by_play_final(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `PlayByPlayNhlApi`
- **Returns (raw)**: `ApiResult[PlayByPlayNhlApi, NhlV3PbpPlayByPlayFinalErrorBody]`
- **Error**: `NhlV3PbpPlayByPlayFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayByPlayNhlApi` | `sports_data_io/models/play_by_play_nhl_api.py` |
| `NhlV3PbpPlayByPlayFinalErrorBody` | `sports_data_io/errors/nhl_v3_pbp_play_by_play_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nhl_v3_play_by_play.nhl_v3_pbp_play_by_play_live_final

- **Route**: `GET /v3/nhl/pbp/{format}/PlayByPlay/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nhl_v3_pbp_play_by_play_live_final(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `PlayByPlayNhlApi`
- **Returns (raw)**: `ApiResult[PlayByPlayNhlApi, NhlV3PbpPlayByPlayLiveFinalErrorBody]`
- **Error**: `NhlV3PbpPlayByPlayLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayByPlayNhlApi` | `sports_data_io/models/play_by_play_nhl_api.py` |
| `NhlV3PbpPlayByPlayLiveFinalErrorBody` | `sports_data_io/errors/nhl_v3_pbp_play_by_play_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nhl_v3_play_by_play.nhl_v3_pbp_play_by_play_delta

- **Route**: `GET /v3/nhl/pbp/{format}/PlayByPlayDelta/{date}/{minutes}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nhl_v3_pbp_play_by_play_delta(date: str, minutes: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`, `minutes`
- **Params**: `format_` — path `format` · `date` — path · `minutes` — path
- **Returns (parsed)**: `list[PlayByPlayNhlApi]`
- **Returns (raw)**: `ApiResult[list[PlayByPlayNhlApi], NhlV3PbpPlayByPlayDeltaErrorBody]`
- **Error**: `NhlV3PbpPlayByPlayDeltaErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayByPlayNhlApi` | `sports_data_io/models/play_by_play_nhl_api.py` |
| `NhlV3PbpPlayByPlayDeltaErrorBody` | `sports_data_io/errors/nhl_v3_pbp_play_by_play_delta_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

