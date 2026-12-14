<!-- Generated file — do not edit; regenerated with the SDK. -->

# NbaV3Odds — operations

Accessor: `client.nba_v3_odds` · Source: `sports_data_io/apis/nba_v3_odds.py` · 34 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.nba_v3_odds.nba_v3_odds_betting_events_by_date

- **Route**: `GET /v3/nba/odds/{format}/BettingEventsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_events_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[BettingEventNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventNbaApi], NbaV3OddsBettingEventsByDateErrorBody]`
- **Error**: `NbaV3OddsBettingEventsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventNbaApi` | `sports_data_io/models/betting_event_nba_api.py` |
| `NbaV3OddsBettingEventsByDateErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_events_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_events_by_season

- **Route**: `GET /v3/nba/odds/{format}/BettingEvents/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_events_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[BettingEventNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventNbaApi], NbaV3OddsBettingEventsBySeasonErrorBody]`
- **Error**: `NbaV3OddsBettingEventsBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventNbaApi` | `sports_data_io/models/betting_event_nba_api.py` |
| `NbaV3OddsBettingEventsBySeasonErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_events_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_futures_by_season

- **Route**: `GET /v3/nba/odds/{format}/BettingFuturesBySeason/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_futures_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[BettingEventNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventNbaApi], NbaV3OddsBettingFuturesBySeasonErrorBody]`
- **Error**: `NbaV3OddsBettingFuturesBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventNbaApi` | `sports_data_io/models/betting_event_nba_api.py` |
| `NbaV3OddsBettingFuturesBySeasonErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_futures_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_futures_by_season_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/BettingFuturesBySeason/{season}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_futures_by_season_sportsbook_group(season: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `season` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[BettingEventNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventNbaApi], NbaV3OddsBettingFuturesBySeasonSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsBettingFuturesBySeasonSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventNbaApi` | `sports_data_io/models/betting_event_nba_api.py` |
| `NbaV3OddsBettingFuturesBySeasonSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_futures_by_season_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_market

- **Route**: `GET /v3/nba/odds/{format}/BettingMarket/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketNbaApi`
- **Returns (raw)**: `ApiResult[BettingMarketNbaApi, NbaV3OddsBettingMarketErrorBody]`
- **Error**: `NbaV3OddsBettingMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketNbaApi` | `sports_data_io/models/betting_market_nba_api.py` |
| `NbaV3OddsBettingMarketErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_market_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/BettingMarket/{marketId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_market_sportsbook_group(market_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `market_id` — path `marketId` · `sportsbookgroup` — path
- **Returns (parsed)**: `BettingMarketNbaApi`
- **Returns (raw)**: `ApiResult[BettingMarketNbaApi, NbaV3OddsBettingMarketSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsBettingMarketSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketNbaApi` | `sports_data_io/models/betting_market_nba_api.py` |
| `NbaV3OddsBettingMarketSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_market_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_markets_by_event

- **Route**: `GET /v3/nba/odds/{format}/BettingMarkets/{eventId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_markets_by_event(event_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `include` — query
- **Returns (parsed)**: `list[BettingMarketNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketNbaApi], NbaV3OddsBettingMarketsByEventErrorBody]`
- **Error**: `NbaV3OddsBettingMarketsByEventErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketNbaApi` | `sports_data_io/models/betting_market_nba_api.py` |
| `NbaV3OddsBettingMarketsByEventErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_markets_by_event_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_markets_by_event_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/BettingMarketsByEvent/{eventId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_markets_by_event_sportsbook_group(event_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketNbaApi], NbaV3OddsBettingMarketsByEventSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsBettingMarketsByEventSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketNbaApi` | `sports_data_io/models/betting_market_nba_api.py` |
| `NbaV3OddsBettingMarketsByEventSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_markets_by_event_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_markets_by_game

- **Route**: `GET /v3/nba/odds/{format}/BettingMarketsByGameID/{gameID}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_markets_by_game(game_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`
- **Params**: `format_` — path `format` · `game_id` — path `gameID` · `include` — query
- **Returns (parsed)**: `list[BettingMarketNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketNbaApi], NbaV3OddsBettingMarketsByGameErrorBody]`
- **Error**: `NbaV3OddsBettingMarketsByGameErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketNbaApi` | `sports_data_io/models/betting_market_nba_api.py` |
| `NbaV3OddsBettingMarketsByGameErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_markets_by_game_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_markets_by_game_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/BettingMarketsByGameID/{gameID}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_markets_by_game_sportsbook_group(game_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `game_id` — path `gameID` · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketNbaApi], NbaV3OddsBettingMarketsByGameSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsBettingMarketsByGameSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketNbaApi` | `sports_data_io/models/betting_market_nba_api.py` |
| `NbaV3OddsBettingMarketsByGameSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_markets_by_game_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_markets_by_market_type

- **Route**: `GET /v3/nba/odds/{format}/BettingMarketsByMarketType/{eventId}/{marketTypeID}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_markets_by_market_type(event_id: str, market_type_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `market_type_id` — path `marketTypeID` · `include` — query
- **Returns (parsed)**: `list[BettingMarketNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketNbaApi], NbaV3OddsBettingMarketsByMarketTypeErrorBody]`
- **Error**: `NbaV3OddsBettingMarketsByMarketTypeErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketNbaApi` | `sports_data_io/models/betting_market_nba_api.py` |
| `NbaV3OddsBettingMarketsByMarketTypeErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_markets_by_market_type_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_markets_by_market_type_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/BettingMarketsByMarketType/{eventId}/{marketTypeID}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_markets_by_market_type_sportsbook_group(event_id: str, market_type_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `market_type_id` — path `marketTypeID` · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketNbaApi], NbaV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketNbaApi` | `sports_data_io/models/betting_market_nba_api.py` |
| `NbaV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_markets_by_market_type_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_metadata

- **Route**: `GET /v3/nba/odds/{format}/BettingMetadata`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_metadata(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `BettingEntityMetadataCollectionNbaApi`
- **Returns (raw)**: `ApiResult[BettingEntityMetadataCollectionNbaApi, NbaV3OddsBettingMetadataErrorBody]`
- **Error**: `NbaV3OddsBettingMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEntityMetadataCollectionNbaApi` | `sports_data_io/models/betting_entity_metadata_collection_nba_api.py` |
| `NbaV3OddsBettingMetadataErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_metadata_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_player_props_by_game

- **Route**: `GET /v3/nba/odds/{format}/BettingPlayerPropsByGameID/{gameId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_player_props_by_game(game_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`
- **Params**: `format_` — path `format` · `game_id` — path `gameId` · `include` — query
- **Returns (parsed)**: `list[BettingMarketNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketNbaApi], NbaV3OddsBettingPlayerPropsByGameErrorBody]`
- **Error**: `NbaV3OddsBettingPlayerPropsByGameErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketNbaApi` | `sports_data_io/models/betting_market_nba_api.py` |
| `NbaV3OddsBettingPlayerPropsByGameErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_player_props_by_game_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_player_props_by_game_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/BettingPlayerPropsByGameID/{gameId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_player_props_by_game_sportsbook_group(game_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `game_id` — path `gameId` · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketNbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketNbaApi], NbaV3OddsBettingPlayerPropsByGameSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsBettingPlayerPropsByGameSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketNbaApi` | `sports_data_io/models/betting_market_nba_api.py` |
| `NbaV3OddsBettingPlayerPropsByGameSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_player_props_by_game_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_results_by_market

- **Route**: `GET /v3/nba/odds/{format}/BettingMarketResults/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_results_by_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketResultNbaApi`
- **Returns (raw)**: `ApiResult[BettingMarketResultNbaApi, NbaV3OddsBettingResultsByMarketErrorBody]`
- **Error**: `NbaV3OddsBettingResultsByMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketResultNbaApi` | `sports_data_io/models/betting_market_result_nba_api.py` |
| `NbaV3OddsBettingResultsByMarketErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_results_by_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_results_by_market_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/BettingResultsByMarket/{marketId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_results_by_market_sportsbook_group(market_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `market_id` — path `marketId` · `sportsbookgroup` — path
- **Returns (parsed)**: `BettingMarketResultNbaApi`
- **Returns (raw)**: `ApiResult[BettingMarketResultNbaApi, NbaV3OddsBettingResultsByMarketSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsBettingResultsByMarketSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketResultNbaApi` | `sports_data_io/models/betting_market_result_nba_api.py` |
| `NbaV3OddsBettingResultsByMarketSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_results_by_market_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_splits_by_betting_market

- **Route**: `GET /v3/nba/odds/{format}/BettingSplitsByMarketId/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_splits_by_betting_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketSplitNbaApi`
- **Returns (raw)**: `ApiResult[BettingMarketSplitNbaApi, NbaV3OddsBettingSplitsByBettingMarketErrorBody]`
- **Error**: `NbaV3OddsBettingSplitsByBettingMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketSplitNbaApi` | `sports_data_io/models/betting_market_split_nba_api.py` |
| `NbaV3OddsBettingSplitsByBettingMarketErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_splits_by_betting_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_splits_by_game

- **Route**: `GET /v3/nba/odds/{format}/BettingSplitsByGameId/{gameId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_splits_by_game(game_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`
- **Params**: `format_` — path `format` · `game_id` — path `gameId`
- **Returns (parsed)**: `GameBettingSplitNbaApi`
- **Returns (raw)**: `ApiResult[GameBettingSplitNbaApi, NbaV3OddsBettingSplitsByGameErrorBody]`
- **Error**: `NbaV3OddsBettingSplitsByGameErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameBettingSplitNbaApi` | `sports_data_io/models/game_betting_split_nba_api.py` |
| `NbaV3OddsBettingSplitsByGameErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_splits_by_game_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_trends_by_matchup

- **Route**: `GET /v3/nba/odds/{format}/MatchupTrends/{team}/{opponent}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_trends_by_matchup(team: str, opponent: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team`, `opponent`
- **Params**: `format_` — path `format` · `team` — path · `opponent` — path
- **Returns (parsed)**: `MatchupTrendsNbaApi`
- **Returns (raw)**: `ApiResult[MatchupTrendsNbaApi, NbaV3OddsBettingTrendsByMatchupErrorBody]`
- **Error**: `NbaV3OddsBettingTrendsByMatchupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `MatchupTrendsNbaApi` | `sports_data_io/models/matchup_trends_nba_api.py` |
| `NbaV3OddsBettingTrendsByMatchupErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_trends_by_matchup_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_betting_trends_by_team

- **Route**: `GET /v3/nba/odds/{format}/TeamTrends/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_betting_trends_by_team(team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team`
- **Params**: `format_` — path `format` · `team` — path
- **Returns (parsed)**: `TeamTrendsNbaApi`
- **Returns (raw)**: `ApiResult[TeamTrendsNbaApi, NbaV3OddsBettingTrendsByTeamErrorBody]`
- **Error**: `NbaV3OddsBettingTrendsByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamTrendsNbaApi` | `sports_data_io/models/team_trends_nba_api.py` |
| `NbaV3OddsBettingTrendsByTeamErrorBody` | `sports_data_io/errors/nba_v3_odds_betting_trends_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_in_game_odds_by_date

- **Route**: `GET /v3/nba/odds/{format}/LiveGameOddsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_in_game_odds_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameInfoNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoNbaApi], NbaV3OddsInGameOddsByDateErrorBody]`
- **Error**: `NbaV3OddsInGameOddsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoNbaApi` | `sports_data_io/models/game_info_nba_api.py` |
| `NbaV3OddsInGameOddsByDateErrorBody` | `sports_data_io/errors/nba_v3_odds_in_game_odds_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_in_game_odds_by_date_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/InGameOddsByDate/{date}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_in_game_odds_by_date_sportsbook_group(date: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `date` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoNbaApi], NbaV3OddsInGameOddsByDateSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsInGameOddsByDateSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoNbaApi` | `sports_data_io/models/game_info_nba_api.py` |
| `NbaV3OddsInGameOddsByDateSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_in_game_odds_by_date_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_in_game_odds_line_movement

- **Route**: `GET /v3/nba/odds/{format}/LiveGameOddsLineMovement/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_in_game_odds_line_movement(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `list[GameInfoNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoNbaApi], NbaV3OddsInGameOddsLineMovementErrorBody]`
- **Error**: `NbaV3OddsInGameOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoNbaApi` | `sports_data_io/models/game_info_nba_api.py` |
| `NbaV3OddsInGameOddsLineMovementErrorBody` | `sports_data_io/errors/nba_v3_odds_in_game_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_in_game_odds_line_movement_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/InGameLineMovement/{gameid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_in_game_odds_line_movement_sportsbook_group(gameid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoNbaApi], NbaV3OddsInGameOddsLineMovementSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsInGameOddsLineMovementSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoNbaApi` | `sports_data_io/models/game_info_nba_api.py` |
| `NbaV3OddsInGameOddsLineMovementSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_in_game_odds_line_movement_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_in_game_odds_line_movement_with_resulting_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/InGameLineMovementWithResulting/{gameid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_in_game_odds_line_movement_with_resulting_sportsbook_group(gameid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoResultNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoResultNbaApi], NbaV3OddsInGameOddsLineMovementWithResultingSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsInGameOddsLineMovementWithResultingSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoResultNbaApi` | `sports_data_io/models/game_info_result_nba_api.py` |
| `NbaV3OddsInGameOddsLineMovementWithResultingSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_in_game_odds_line_movement_with_resulting_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_period_game_odds_by_date

- **Route**: `GET /v3/nba/odds/{format}/AlternateMarketGameOddsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_period_game_odds_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameInfoNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoNbaApi], NbaV3OddsPeriodGameOddsByDateErrorBody]`
- **Error**: `NbaV3OddsPeriodGameOddsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoNbaApi` | `sports_data_io/models/game_info_nba_api.py` |
| `NbaV3OddsPeriodGameOddsByDateErrorBody` | `sports_data_io/errors/nba_v3_odds_period_game_odds_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_period_game_odds_line_movement

- **Route**: `GET /v3/nba/odds/{format}/AlternateMarketGameOddsLineMovement/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_period_game_odds_line_movement(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `list[GameInfoNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoNbaApi], NbaV3OddsPeriodGameOddsLineMovementErrorBody]`
- **Error**: `NbaV3OddsPeriodGameOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoNbaApi` | `sports_data_io/models/game_info_nba_api.py` |
| `NbaV3OddsPeriodGameOddsLineMovementErrorBody` | `sports_data_io/errors/nba_v3_odds_period_game_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_pre_game_and_period_game_odds_by_date_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/PreGameOddsByDate/{date}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_pre_game_and_period_game_odds_by_date_sportsbook_group(date: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `date` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoNbaApi], NbaV3OddsPreGameAndPeriodGameOddsByDateSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsPreGameAndPeriodGameOddsByDateSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoNbaApi` | `sports_data_io/models/game_info_nba_api.py` |
| `NbaV3OddsPreGameAndPeriodGameOddsByDateSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_pre_game_and_period_game_odds_by_date_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_pre_game_and_period_game_odds_line_movement_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/PreGameOddsLineMovement/{gameid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_pre_game_and_period_game_odds_line_movement_sportsbook_group(gameid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoNbaApi], NbaV3OddsPreGameAndPeriodGameOddsLineMovementSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsPreGameAndPeriodGameOddsLineMovementSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoNbaApi` | `sports_data_io/models/game_info_nba_api.py` |
| `NbaV3OddsPreGameAndPeriodGameOddsLineMovementSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_pre_game_and_period_game_odds_line_movement_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_pre_game_and_period_game_odds_line_movement_with_resulting_sportsbook_group

- **Route**: `GET /v3/nba/odds/{format}/PreGameOddsLineMovementWithResulting/{gameid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_pre_game_and_period_game_odds_line_movement_with_resulting_sportsbook_group(gameid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoResultNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoResultNbaApi], NbaV3OddsPreGameAndPeriodGameOddsLineMovementWithResultingSportsbookGroupErrorBody]`
- **Error**: `NbaV3OddsPreGameAndPeriodGameOddsLineMovementWithResultingSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoResultNbaApi` | `sports_data_io/models/game_info_result_nba_api.py` |
| `NbaV3OddsPreGameAndPeriodGameOddsLineMovementWithResultingSportsbookGroupErrorBody` | `sports_data_io/errors/nba_v3_odds_pre_game_and_period_game_odds_line_movement_with_resulting_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_pre_game_odds_by_date

- **Route**: `GET /v3/nba/odds/{format}/GameOddsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_pre_game_odds_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameInfoNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoNbaApi], NbaV3OddsPreGameOddsByDateErrorBody]`
- **Error**: `NbaV3OddsPreGameOddsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoNbaApi` | `sports_data_io/models/game_info_nba_api.py` |
| `NbaV3OddsPreGameOddsByDateErrorBody` | `sports_data_io/errors/nba_v3_odds_pre_game_odds_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_pre_game_odds_line_movement

- **Route**: `GET /v3/nba/odds/{format}/GameOddsLineMovement/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_pre_game_odds_line_movement(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `list[GameInfoNbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoNbaApi], NbaV3OddsPreGameOddsLineMovementErrorBody]`
- **Error**: `NbaV3OddsPreGameOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoNbaApi` | `sports_data_io/models/game_info_nba_api.py` |
| `NbaV3OddsPreGameOddsLineMovementErrorBody` | `sports_data_io/errors/nba_v3_odds_pre_game_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_odds.nba_v3_odds_sportsbooks_by_active

- **Route**: `GET /v3/nba/odds/{format}/ActiveSportsbooks`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_odds_sportsbooks_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[SportsbookNbaApi]`
- **Returns (raw)**: `ApiResult[list[SportsbookNbaApi], NbaV3OddsSportsbooksByActiveErrorBody]`
- **Error**: `NbaV3OddsSportsbooksByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `SportsbookNbaApi` | `sports_data_io/models/sportsbook_nba_api.py` |
| `NbaV3OddsSportsbooksByActiveErrorBody` | `sports_data_io/errors/nba_v3_odds_sportsbooks_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

