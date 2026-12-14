<!-- Generated file — do not edit; regenerated with the SDK. -->

# NascarV3Odds — operations

Accessor: `client.nascar_v3_odds` · Source: `sports_data_io/apis/nascar_v3_odds.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.nascar_v3_odds.nascar_v3_odds_betting_events_by_date

- **Route**: `GET /v3/nascar/odds/{format}/BettingEventsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nascar_v3_odds_betting_events_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[BettingEventNascarApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventNascarApi], NascarV3OddsBettingEventsByDateErrorBody]`
- **Error**: `NascarV3OddsBettingEventsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventNascarApi` | `sports_data_io/models/betting_event_nascar_api.py` |
| `NascarV3OddsBettingEventsByDateErrorBody` | `sports_data_io/errors/nascar_v3_odds_betting_events_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nascar_v3_odds.nascar_v3_odds_betting_events_by_season

- **Route**: `GET /v3/nascar/odds/{format}/BettingEvents/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nascar_v3_odds_betting_events_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[BettingEventNascarApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventNascarApi], NascarV3OddsBettingEventsBySeasonErrorBody]`
- **Error**: `NascarV3OddsBettingEventsBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventNascarApi` | `sports_data_io/models/betting_event_nascar_api.py` |
| `NascarV3OddsBettingEventsBySeasonErrorBody` | `sports_data_io/errors/nascar_v3_odds_betting_events_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nascar_v3_odds.nascar_v3_odds_betting_market

- **Route**: `GET /v3/nascar/odds/{format}/BettingMarket/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nascar_v3_odds_betting_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketNascarApi`
- **Returns (raw)**: `ApiResult[BettingMarketNascarApi, NascarV3OddsBettingMarketErrorBody]`
- **Error**: `NascarV3OddsBettingMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketNascarApi` | `sports_data_io/models/betting_market_nascar_api.py` |
| `NascarV3OddsBettingMarketErrorBody` | `sports_data_io/errors/nascar_v3_odds_betting_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nascar_v3_odds.nascar_v3_odds_betting_markets_by_event

- **Route**: `GET /v3/nascar/odds/{format}/BettingMarkets/{eventId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nascar_v3_odds_betting_markets_by_event(event_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `include` — query
- **Returns (parsed)**: `list[BettingMarketNascarApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketNascarApi], NascarV3OddsBettingMarketsByEventErrorBody]`
- **Error**: `NascarV3OddsBettingMarketsByEventErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketNascarApi` | `sports_data_io/models/betting_market_nascar_api.py` |
| `NascarV3OddsBettingMarketsByEventErrorBody` | `sports_data_io/errors/nascar_v3_odds_betting_markets_by_event_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nascar_v3_odds.nascar_v3_odds_betting_markets_by_market_type

- **Route**: `GET /v3/nascar/odds/{format}/BettingMarketsByMarketType/{eventID}/{marketTypeID}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nascar_v3_odds_betting_markets_by_market_type(event_id: str, market_type_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventID` · `market_type_id` — path `marketTypeID` · `include` — query
- **Returns (parsed)**: `list[BettingMarketNascarApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketNascarApi], NascarV3OddsBettingMarketsByMarketTypeErrorBody]`
- **Error**: `NascarV3OddsBettingMarketsByMarketTypeErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketNascarApi` | `sports_data_io/models/betting_market_nascar_api.py` |
| `NascarV3OddsBettingMarketsByMarketTypeErrorBody` | `sports_data_io/errors/nascar_v3_odds_betting_markets_by_market_type_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nascar_v3_odds.nascar_v3_odds_betting_markets_by_race

- **Route**: `GET /v3/nascar/odds/{format}/BettingMarketsByRaceID/{raceID}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nascar_v3_odds_betting_markets_by_race(race_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `race_id`
- **Params**: `format_` — path `format` · `race_id` — path `raceID` · `include` — query
- **Returns (parsed)**: `list[BettingMarketNascarApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketNascarApi], NascarV3OddsBettingMarketsByRaceErrorBody]`
- **Error**: `NascarV3OddsBettingMarketsByRaceErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketNascarApi` | `sports_data_io/models/betting_market_nascar_api.py` |
| `NascarV3OddsBettingMarketsByRaceErrorBody` | `sports_data_io/errors/nascar_v3_odds_betting_markets_by_race_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nascar_v3_odds.nascar_v3_odds_betting_metadata

- **Route**: `GET /v3/nascar/odds/{format}/BettingMetaData`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nascar_v3_odds_betting_metadata(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `BettingEntityMetadataCollectionNascarApi`
- **Returns (raw)**: `ApiResult[BettingEntityMetadataCollectionNascarApi, NascarV3OddsBettingMetadataErrorBody]`
- **Error**: `NascarV3OddsBettingMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEntityMetadataCollectionNascarApi` | `sports_data_io/models/betting_entity_metadata_collection_nascar_api.py` |
| `NascarV3OddsBettingMetadataErrorBody` | `sports_data_io/errors/nascar_v3_odds_betting_metadata_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nascar_v3_odds.nascar_v3_odds_race_odds

- **Route**: `GET /v3/nascar/odds/{format}/RaceOdds/{Raceid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nascar_v3_odds_race_odds(raceid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `raceid`
- **Params**: `format_` — path `format` · `raceid` — path `Raceid`
- **Returns (parsed)**: `RaceOdds`
- **Returns (raw)**: `ApiResult[RaceOdds, NascarV3OddsRaceOddsErrorBody]`
- **Error**: `NascarV3OddsRaceOddsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `RaceOdds` | `sports_data_io/models/race_odds.py` |
| `NascarV3OddsRaceOddsErrorBody` | `sports_data_io/errors/nascar_v3_odds_race_odds_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nascar_v3_odds.nascar_v3_odds_race_odds_line_movement

- **Route**: `GET /v3/nascar/odds/{format}/RaceOddsLineMovement/{Raceid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nascar_v3_odds_race_odds_line_movement(raceid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `raceid`
- **Params**: `format_` — path `format` · `raceid` — path `Raceid`
- **Returns (parsed)**: `RaceOdds`
- **Returns (raw)**: `ApiResult[RaceOdds, NascarV3OddsRaceOddsLineMovementErrorBody]`
- **Error**: `NascarV3OddsRaceOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `RaceOdds` | `sports_data_io/models/race_odds.py` |
| `NascarV3OddsRaceOddsLineMovementErrorBody` | `sports_data_io/errors/nascar_v3_odds_race_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nascar_v3_odds.nascar_v3_odds_sportsbooks_by_active

- **Route**: `GET /v3/nascar/odds/{format}/ActiveSportsbooks`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nascar_v3_odds_sportsbooks_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[SportsbookCfbApi]`
- **Returns (raw)**: `ApiResult[list[SportsbookCfbApi], NascarV3OddsSportsbooksByActiveErrorBody]`
- **Error**: `NascarV3OddsSportsbooksByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `SportsbookCfbApi` | `sports_data_io/models/sportsbook_cfb_api.py` |
| `NascarV3OddsSportsbooksByActiveErrorBody` | `sports_data_io/errors/nascar_v3_odds_sportsbooks_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

