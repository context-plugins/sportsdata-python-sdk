<!-- Generated file — do not edit; regenerated with the SDK. -->

# NhlV3Headshots — operations

Accessor: `client.nhl_v3_headshots` · Source: `sports_data_io/apis/nhl_v3_headshots.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.nhl_v3_headshots.nhl_v3_headshots_headshots

- **Route**: `GET /v3/nhl/headshots/{format}/Headshots`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nhl_v3_headshots_headshots(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[HeadshotNhlApi]`
- **Returns (raw)**: `ApiResult[list[HeadshotNhlApi], NhlV3HeadshotsHeadshotsErrorBody]`
- **Error**: `NhlV3HeadshotsHeadshotsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `HeadshotNhlApi` | `sports_data_io/models/headshot_nhl_api.py` |
| `NhlV3HeadshotsHeadshotsErrorBody` | `sports_data_io/errors/nhl_v3_headshots_headshots_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

