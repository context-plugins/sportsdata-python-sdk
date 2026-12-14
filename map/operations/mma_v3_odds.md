<!-- Generated file — do not edit; regenerated with the SDK. -->

# MmaV3Odds — operations

Accessor: `client.mma_v3_odds` · Source: `sports_data_io/apis/mma_v3_odds.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mma_v3_odds.mma_v3_odds_betting_events_by_event

- **Route**: `GET /v3/mma/odds/{format}/BettingEventsByEvent/{eventId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mma_v3_odds_betting_events_by_event(event_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId`
- **Returns (parsed)**: `list[BettingEventMmaApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventMmaApi], MmaV3OddsBettingEventsByEventErrorBody]`
- **Error**: `MmaV3OddsBettingEventsByEventErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventMmaApi` | `sports_data_io/models/betting_event_mma_api.py` |
| `MmaV3OddsBettingEventsByEventErrorBody` | `sports_data_io/errors/mma_v3_odds_betting_events_by_event_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mma_v3_odds.mma_v3_odds_betting_events_upcoming

- **Route**: `GET /v3/mma/odds/{format}/UpcomingBettingEvents`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mma_v3_odds_betting_events_upcoming(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[BettingEventMmaApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventMmaApi], MmaV3OddsBettingEventsUpcomingErrorBody]`
- **Error**: `MmaV3OddsBettingEventsUpcomingErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventMmaApi` | `sports_data_io/models/betting_event_mma_api.py` |
| `MmaV3OddsBettingEventsUpcomingErrorBody` | `sports_data_io/errors/mma_v3_odds_betting_events_upcoming_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mma_v3_odds.mma_v3_odds_betting_fighter_props_by_event

- **Route**: `GET /v3/mma/odds/{format}/BettingFighterPropsByEvent/{eventId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mma_v3_odds_betting_fighter_props_by_event(event_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `include` — query
- **Returns (parsed)**: `list[BettingMarketMmaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketMmaApi], MmaV3OddsBettingFighterPropsByEventErrorBody]`
- **Error**: `MmaV3OddsBettingFighterPropsByEventErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMmaApi` | `sports_data_io/models/betting_market_mma_api.py` |
| `MmaV3OddsBettingFighterPropsByEventErrorBody` | `sports_data_io/errors/mma_v3_odds_betting_fighter_props_by_event_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mma_v3_odds.mma_v3_odds_betting_market

- **Route**: `GET /v3/mma/odds/{format}/BettingMarket/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mma_v3_odds_betting_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketMmaApi`
- **Returns (raw)**: `ApiResult[BettingMarketMmaApi, MmaV3OddsBettingMarketErrorBody]`
- **Error**: `MmaV3OddsBettingMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketMmaApi` | `sports_data_io/models/betting_market_mma_api.py` |
| `MmaV3OddsBettingMarketErrorBody` | `sports_data_io/errors/mma_v3_odds_betting_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mma_v3_odds.mma_v3_odds_betting_markets_by_event

- **Route**: `GET /v3/mma/odds/{format}/BettingMarketsByBettingEvent/{bettingEventId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mma_v3_odds_betting_markets_by_event(betting_event_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `betting_event_id`
- **Params**: `format_` — path `format` · `betting_event_id` — path `bettingEventId` · `include` — query
- **Returns (parsed)**: `list[BettingMarketMmaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketMmaApi], MmaV3OddsBettingMarketsByEventErrorBody]`
- **Error**: `MmaV3OddsBettingMarketsByEventErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMmaApi` | `sports_data_io/models/betting_market_mma_api.py` |
| `MmaV3OddsBettingMarketsByEventErrorBody` | `sports_data_io/errors/mma_v3_odds_betting_markets_by_event_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mma_v3_odds.mma_v3_odds_betting_markets_by_market_type

- **Route**: `GET /v3/mma/odds/{format}/BettingMarketsByMarketType/{eventId}/{marketTypeId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mma_v3_odds_betting_markets_by_market_type(event_id: str, market_type_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `market_type_id` — path `marketTypeId` · `include` — query
- **Returns (parsed)**: `list[BettingMarketMmaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketMmaApi], MmaV3OddsBettingMarketsByMarketTypeErrorBody]`
- **Error**: `MmaV3OddsBettingMarketsByMarketTypeErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMmaApi` | `sports_data_io/models/betting_market_mma_api.py` |
| `MmaV3OddsBettingMarketsByMarketTypeErrorBody` | `sports_data_io/errors/mma_v3_odds_betting_markets_by_market_type_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mma_v3_odds.mma_v3_odds_betting_metadata

- **Route**: `GET /v3/mma/odds/{format}/BettingMetadata`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mma_v3_odds_betting_metadata(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `BettingEntityMetadataCollectionMmaApi`
- **Returns (raw)**: `ApiResult[BettingEntityMetadataCollectionMmaApi, MmaV3OddsBettingMetadataErrorBody]`
- **Error**: `MmaV3OddsBettingMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEntityMetadataCollectionMmaApi` | `sports_data_io/models/betting_entity_metadata_collection_mma_api.py` |
| `MmaV3OddsBettingMetadataErrorBody` | `sports_data_io/errors/mma_v3_odds_betting_metadata_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mma_v3_odds.mma_v3_odds_event_fight_odds

- **Route**: `GET /v3/mma/odds/{format}/EventOdds/{eventid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mma_v3_odds_event_fight_odds(eventid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `eventid`
- **Params**: `format_` — path `format` · `eventid` — path
- **Returns (parsed)**: `EventOdds`
- **Returns (raw)**: `ApiResult[EventOdds, MmaV3OddsEventFightOddsErrorBody]`
- **Error**: `MmaV3OddsEventFightOddsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `EventOdds` | `sports_data_io/models/event_odds.py` |
| `MmaV3OddsEventFightOddsErrorBody` | `sports_data_io/errors/mma_v3_odds_event_fight_odds_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mma_v3_odds.mma_v3_odds_event_fight_odds_line_movement

- **Route**: `GET /v3/mma/odds/{format}/EventOddsLineMovement/{eventid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mma_v3_odds_event_fight_odds_line_movement(eventid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `eventid`
- **Params**: `format_` — path `format` · `eventid` — path
- **Returns (parsed)**: `EventOdds`
- **Returns (raw)**: `ApiResult[EventOdds, MmaV3OddsEventFightOddsLineMovementErrorBody]`
- **Error**: `MmaV3OddsEventFightOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `EventOdds` | `sports_data_io/models/event_odds.py` |
| `MmaV3OddsEventFightOddsLineMovementErrorBody` | `sports_data_io/errors/mma_v3_odds_event_fight_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mma_v3_odds.mma_v3_odds_sportsbooks_by_active

- **Route**: `GET /v3/mma/odds/{format}/ActiveSportsbooks`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mma_v3_odds_sportsbooks_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[SportsbookWnbaApi]`
- **Returns (raw)**: `ApiResult[list[SportsbookWnbaApi], MmaV3OddsSportsbooksByActiveErrorBody]`
- **Error**: `MmaV3OddsSportsbooksByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `SportsbookWnbaApi` | `sports_data_io/models/sportsbook_wnba_api.py` |
| `MmaV3OddsSportsbooksByActiveErrorBody` | `sports_data_io/errors/mma_v3_odds_sportsbooks_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

