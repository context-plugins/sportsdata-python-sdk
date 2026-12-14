<!-- Generated file — do not edit; regenerated with the SDK. -->

# NbaV3RotoBallerPremiumNews — operations

Accessor: `client.nba_v3_roto_baller_premium_news` · Source: `sports_data_io/apis/nba_v3_roto_baller_premium_news.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.nba_v3_roto_baller_premium_news.nba_v3_news_rotoballer_premium_news

- **Route**: `GET /v3/nba/news-rotoballer/{format}/RotoBallerPremiumNews`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_news_rotoballer_premium_news(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[NewsNbaApi]`
- **Returns (raw)**: `ApiResult[list[NewsNbaApi], NbaV3NewsRotoballerPremiumNewsErrorBody]`
- **Error**: `NbaV3NewsRotoballerPremiumNewsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `NewsNbaApi` | `sports_data_io/models/news_nba_api.py` |
| `NbaV3NewsRotoballerPremiumNewsErrorBody` | `sports_data_io/errors/nba_v3_news_rotoballer_premium_news_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_roto_baller_premium_news.nba_v3_news_rotoballer_premium_news_by_date

- **Route**: `GET /v3/nba/news-rotoballer/{format}/RotoBallerPremiumNewsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_news_rotoballer_premium_news_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[NewsNbaApi]`
- **Returns (raw)**: `ApiResult[list[NewsNbaApi], NbaV3NewsRotoballerPremiumNewsByDateErrorBody]`
- **Error**: `NbaV3NewsRotoballerPremiumNewsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `NewsNbaApi` | `sports_data_io/models/news_nba_api.py` |
| `NbaV3NewsRotoballerPremiumNewsByDateErrorBody` | `sports_data_io/errors/nba_v3_news_rotoballer_premium_news_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

