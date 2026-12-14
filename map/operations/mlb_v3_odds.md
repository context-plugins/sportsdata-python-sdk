<!-- Generated file — do not edit; regenerated with the SDK. -->

# MlbV3Odds — operations

Accessor: `client.mlb_v3_odds` · Source: `sports_data_io/apis/mlb_v3_odds.py` · 34 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mlb_v3_odds.mlb_v3_odds_betting_events_by_date

- **Route**: `GET /v3/mlb/odds/{format}/BettingEventsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_events_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[BettingEventMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventMlbApi], MlbV3OddsBettingEventsByDateErrorBody]`
- **Error**: `MlbV3OddsBettingEventsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventMlbApi` | `sports_data_io/models/betting_event_mlb_api.py` |
| `MlbV3OddsBettingEventsByDateErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_events_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_events_by_season

- **Route**: `GET /v3/mlb/odds/{format}/BettingEvents/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_events_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[BettingEventMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventMlbApi], MlbV3OddsBettingEventsBySeasonErrorBody]`
- **Error**: `MlbV3OddsBettingEventsBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventMlbApi` | `sports_data_io/models/betting_event_mlb_api.py` |
| `MlbV3OddsBettingEventsBySeasonErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_events_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_futures_by_season

- **Route**: `GET /v3/mlb/odds/{format}/BettingFuturesBySeason/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_futures_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[BettingEventMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventMlbApi], MlbV3OddsBettingFuturesBySeasonErrorBody]`
- **Error**: `MlbV3OddsBettingFuturesBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventMlbApi` | `sports_data_io/models/betting_event_mlb_api.py` |
| `MlbV3OddsBettingFuturesBySeasonErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_futures_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_futures_by_season_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/BettingFuturesBySeason/{season}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_futures_by_season_sportsbook_group(season: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `sportsbook_group`
- **Params**: `format_` — path `format` · `season` — path · `sportsbook_group` — path `sportsbookGroup`
- **Returns (parsed)**: `list[BettingEventMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventMlbApi], MlbV3OddsBettingFuturesBySeasonSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsBettingFuturesBySeasonSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventMlbApi` | `sports_data_io/models/betting_event_mlb_api.py` |
| `MlbV3OddsBettingFuturesBySeasonSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_futures_by_season_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_market

- **Route**: `GET /v3/mlb/odds/{format}/BettingMarket/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketMlbApi`
- **Returns (raw)**: `ApiResult[BettingMarketMlbApi, MlbV3OddsBettingMarketErrorBody]`
- **Error**: `MlbV3OddsBettingMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketMlbApi` | `sports_data_io/models/betting_market_mlb_api.py` |
| `MlbV3OddsBettingMarketErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_market_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/BettingMarket/{marketId}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_market_sportsbook_group(market_id: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`, `sportsbook_group`
- **Params**: `format_` — path `format` · `market_id` — path `marketId` · `sportsbook_group` — path `sportsbookGroup` · `include` — query
- **Returns (parsed)**: `BettingMarketMlbApi`
- **Returns (raw)**: `ApiResult[BettingMarketMlbApi, MlbV3OddsBettingMarketSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsBettingMarketSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMlbApi` | `sports_data_io/models/betting_market_mlb_api.py` |
| `MlbV3OddsBettingMarketSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_market_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_markets_by_event

- **Route**: `GET /v3/mlb/odds/{format}/BettingMarkets/{eventId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_markets_by_event(event_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `include` — query
- **Returns (parsed)**: `list[BettingMarketMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketMlbApi], MlbV3OddsBettingMarketsByEventErrorBody]`
- **Error**: `MlbV3OddsBettingMarketsByEventErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMlbApi` | `sports_data_io/models/betting_market_mlb_api.py` |
| `MlbV3OddsBettingMarketsByEventErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_markets_by_event_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_markets_by_event_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/BettingMarketsByEvent/{eventId}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_markets_by_event_sportsbook_group(event_id: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `sportsbook_group`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `sportsbook_group` — path `sportsbookGroup` · `include` — query
- **Returns (parsed)**: `list[BettingMarketMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketMlbApi], MlbV3OddsBettingMarketsByEventSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsBettingMarketsByEventSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMlbApi` | `sports_data_io/models/betting_market_mlb_api.py` |
| `MlbV3OddsBettingMarketsByEventSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_markets_by_event_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_markets_by_game

- **Route**: `GET /v3/mlb/odds/{format}/BettingMarketsByGameID/{gameID}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_markets_by_game(game_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`
- **Params**: `format_` — path `format` · `game_id` — path `gameID` · `include` — query
- **Returns (parsed)**: `list[BettingMarketMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketMlbApi], MlbV3OddsBettingMarketsByGameErrorBody]`
- **Error**: `MlbV3OddsBettingMarketsByGameErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMlbApi` | `sports_data_io/models/betting_market_mlb_api.py` |
| `MlbV3OddsBettingMarketsByGameErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_markets_by_game_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_markets_by_game_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/BettingMarketsByGameID/{gameID}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_markets_by_game_sportsbook_group(game_id: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`, `sportsbook_group`
- **Params**: `format_` — path `format` · `game_id` — path `gameID` · `sportsbook_group` — path `sportsbookGroup` · `include` — query
- **Returns (parsed)**: `list[BettingMarketMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketMlbApi], MlbV3OddsBettingMarketsByGameSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsBettingMarketsByGameSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMlbApi` | `sports_data_io/models/betting_market_mlb_api.py` |
| `MlbV3OddsBettingMarketsByGameSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_markets_by_game_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_markets_by_market_type

- **Route**: `GET /v3/mlb/odds/{format}/BettingMarketsByMarketType/{eventId}/{marketTypeID}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_markets_by_market_type(event_id: str, market_type_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `market_type_id` — path `marketTypeID` · `include` — query
- **Returns (parsed)**: `list[BettingMarketMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketMlbApi], MlbV3OddsBettingMarketsByMarketTypeErrorBody]`
- **Error**: `MlbV3OddsBettingMarketsByMarketTypeErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMlbApi` | `sports_data_io/models/betting_market_mlb_api.py` |
| `MlbV3OddsBettingMarketsByMarketTypeErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_markets_by_market_type_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_markets_by_market_type_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/BettingMarketsByMarketType/{eventID}/{marketTypeID}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_markets_by_market_type_sportsbook_group(event_id: str, market_type_id: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`, `sportsbook_group`
- **Params**: `format_` — path `format` · `event_id` — path `eventID` · `market_type_id` — path `marketTypeID` · `sportsbook_group` — path `sportsbookGroup` · `include` — query
- **Returns (parsed)**: `list[BettingMarketMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketMlbApi], MlbV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMlbApi` | `sports_data_io/models/betting_market_mlb_api.py` |
| `MlbV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_markets_by_market_type_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_metadata

- **Route**: `GET /v3/mlb/odds/{format}/BettingMetadata`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_metadata(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `BettingEntityMetadataCollectionMlbApi`
- **Returns (raw)**: `ApiResult[BettingEntityMetadataCollectionMlbApi, MlbV3OddsBettingMetadataErrorBody]`
- **Error**: `MlbV3OddsBettingMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEntityMetadataCollectionMlbApi` | `sports_data_io/models/betting_entity_metadata_collection_mlb_api.py` |
| `MlbV3OddsBettingMetadataErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_metadata_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_player_props_by_game

- **Route**: `GET /v3/mlb/odds/{format}/BettingPlayerPropsByGameID/{gameId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_player_props_by_game(game_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`
- **Params**: `format_` — path `format` · `game_id` — path `gameId` · `include` — query
- **Returns (parsed)**: `list[BettingMarketMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketMlbApi], MlbV3OddsBettingPlayerPropsByGameErrorBody]`
- **Error**: `MlbV3OddsBettingPlayerPropsByGameErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMlbApi` | `sports_data_io/models/betting_market_mlb_api.py` |
| `MlbV3OddsBettingPlayerPropsByGameErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_player_props_by_game_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_player_props_by_game_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/BettingPlayerPropsByGameID/{gameId}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_player_props_by_game_sportsbook_group(game_id: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`, `sportsbook_group`
- **Params**: `format_` — path `format` · `game_id` — path `gameId` · `sportsbook_group` — path `sportsbookGroup` · `include` — query
- **Returns (parsed)**: `list[BettingMarketMlbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketMlbApi], MlbV3OddsBettingPlayerPropsByGameSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsBettingPlayerPropsByGameSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketMlbApi` | `sports_data_io/models/betting_market_mlb_api.py` |
| `MlbV3OddsBettingPlayerPropsByGameSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_player_props_by_game_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_results_by_market

- **Route**: `GET /v3/mlb/odds/{format}/BettingMarketResults/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_results_by_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketResultMlbApi`
- **Returns (raw)**: `ApiResult[BettingMarketResultMlbApi, MlbV3OddsBettingResultsByMarketErrorBody]`
- **Error**: `MlbV3OddsBettingResultsByMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketResultMlbApi` | `sports_data_io/models/betting_market_result_mlb_api.py` |
| `MlbV3OddsBettingResultsByMarketErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_results_by_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_results_by_market_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/BettingResultsByMarket/{marketID}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_results_by_market_sportsbook_group(market_id: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`, `sportsbook_group`
- **Params**: `format_` — path `format` · `market_id` — path `marketID` · `sportsbook_group` — path `sportsbookGroup`
- **Returns (parsed)**: `BettingMarketResultMlbApi`
- **Returns (raw)**: `ApiResult[BettingMarketResultMlbApi, MlbV3OddsBettingResultsByMarketSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsBettingResultsByMarketSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketResultMlbApi` | `sports_data_io/models/betting_market_result_mlb_api.py` |
| `MlbV3OddsBettingResultsByMarketSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_results_by_market_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_splits_by_game

- **Route**: `GET /v3/mlb/odds/{format}/BettingSplitsByGameId/{gameId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_splits_by_game(game_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`
- **Params**: `format_` — path `format` · `game_id` — path `gameId`
- **Returns (parsed)**: `GameBettingSplitMlbApi`
- **Returns (raw)**: `ApiResult[GameBettingSplitMlbApi, MlbV3OddsBettingSplitsByGameErrorBody]`
- **Error**: `MlbV3OddsBettingSplitsByGameErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameBettingSplitMlbApi` | `sports_data_io/models/game_betting_split_mlb_api.py` |
| `MlbV3OddsBettingSplitsByGameErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_splits_by_game_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_splits_by_betting_market

- **Route**: `GET /v3/mlb/odds/{format}/BettingSplitsByMarketId/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_splits_by_betting_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketSplitMlbApi`
- **Returns (raw)**: `ApiResult[BettingMarketSplitMlbApi, MlbV3OddsBettingSplitsByBettingMarketErrorBody]`
- **Error**: `MlbV3OddsBettingSplitsByBettingMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketSplitMlbApi` | `sports_data_io/models/betting_market_split_mlb_api.py` |
| `MlbV3OddsBettingSplitsByBettingMarketErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_splits_by_betting_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_trends_by_matchup

- **Route**: `GET /v3/mlb/odds/{format}/MatchupTrends/{team}/{opponent}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_trends_by_matchup(team: str, opponent: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team`, `opponent`
- **Params**: `format_` — path `format` · `team` — path · `opponent` — path
- **Returns (parsed)**: `MatchupTrendsMlbApi`
- **Returns (raw)**: `ApiResult[MatchupTrendsMlbApi, MlbV3OddsBettingTrendsByMatchupErrorBody]`
- **Error**: `MlbV3OddsBettingTrendsByMatchupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `MatchupTrendsMlbApi` | `sports_data_io/models/matchup_trends_mlb_api.py` |
| `MlbV3OddsBettingTrendsByMatchupErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_trends_by_matchup_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_betting_trends_by_team

- **Route**: `GET /v3/mlb/odds/{format}/TeamTrends/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_betting_trends_by_team(team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team`
- **Params**: `format_` — path `format` · `team` — path
- **Returns (parsed)**: `TeamTrendsMlbApi`
- **Returns (raw)**: `ApiResult[TeamTrendsMlbApi, MlbV3OddsBettingTrendsByTeamErrorBody]`
- **Error**: `MlbV3OddsBettingTrendsByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamTrendsMlbApi` | `sports_data_io/models/team_trends_mlb_api.py` |
| `MlbV3OddsBettingTrendsByTeamErrorBody` | `sports_data_io/errors/mlb_v3_odds_betting_trends_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_in_game_odds_by_date

- **Route**: `GET /v3/mlb/odds/{format}/LiveGameOddsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_in_game_odds_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameInfoMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoMlbApi], MlbV3OddsInGameOddsByDateErrorBody]`
- **Error**: `MlbV3OddsInGameOddsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoMlbApi` | `sports_data_io/models/game_info_mlb_api.py` |
| `MlbV3OddsInGameOddsByDateErrorBody` | `sports_data_io/errors/mlb_v3_odds_in_game_odds_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_in_game_odds_by_date_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/InGameOddsByDate/{date}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_in_game_odds_by_date_sportsbook_group(date: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`, `sportsbook_group`
- **Params**: `format_` — path `format` · `date` — path · `sportsbook_group` — path `sportsbookGroup`
- **Returns (parsed)**: `list[GameInfoMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoMlbApi], MlbV3OddsInGameOddsByDateSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsInGameOddsByDateSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoMlbApi` | `sports_data_io/models/game_info_mlb_api.py` |
| `MlbV3OddsInGameOddsByDateSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_in_game_odds_by_date_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_in_game_odds_line_movement

- **Route**: `GET /v3/mlb/odds/{format}/LiveGameOddsLineMovement/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_in_game_odds_line_movement(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `list[GameInfoMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoMlbApi], MlbV3OddsInGameOddsLineMovementErrorBody]`
- **Error**: `MlbV3OddsInGameOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoMlbApi` | `sports_data_io/models/game_info_mlb_api.py` |
| `MlbV3OddsInGameOddsLineMovementErrorBody` | `sports_data_io/errors/mlb_v3_odds_in_game_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_in_game_odds_line_movement_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/InGameOddsLineMovement/{gameid}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_in_game_odds_line_movement_sportsbook_group(gameid: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbook_group`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbook_group` — path `sportsbookGroup`
- **Returns (parsed)**: `list[GameInfoMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoMlbApi], MlbV3OddsInGameOddsLineMovementSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsInGameOddsLineMovementSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoMlbApi` | `sports_data_io/models/game_info_mlb_api.py` |
| `MlbV3OddsInGameOddsLineMovementSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_in_game_odds_line_movement_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_in_game_odds_line_movement_with_resulting_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/InGameOddsLineMovementWithResulting/{gameid}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_in_game_odds_line_movement_with_resulting_sportsbook_group(gameid: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbook_group`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbook_group` — path `sportsbookGroup`
- **Returns (parsed)**: `list[GameInfoResultMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoResultMlbApi], MlbV3OddsInGameOddsLineMovementWithResultingSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsInGameOddsLineMovementWithResultingSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoResultMlbApi` | `sports_data_io/models/game_info_result_mlb_api.py` |
| `MlbV3OddsInGameOddsLineMovementWithResultingSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_in_game_odds_line_movement_with_resulting_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_period_game_odds_by_date

- **Route**: `GET /v3/mlb/odds/{format}/AlternateMarketGameOddsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_period_game_odds_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameInfoMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoMlbApi], MlbV3OddsPeriodGameOddsByDateErrorBody]`
- **Error**: `MlbV3OddsPeriodGameOddsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoMlbApi` | `sports_data_io/models/game_info_mlb_api.py` |
| `MlbV3OddsPeriodGameOddsByDateErrorBody` | `sports_data_io/errors/mlb_v3_odds_period_game_odds_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_period_game_odds_line_movement

- **Route**: `GET /v3/mlb/odds/{format}/AlternateMarketGameOddsLineMovement/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_period_game_odds_line_movement(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `list[GameInfoMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoMlbApi], MlbV3OddsPeriodGameOddsLineMovementErrorBody]`
- **Error**: `MlbV3OddsPeriodGameOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoMlbApi` | `sports_data_io/models/game_info_mlb_api.py` |
| `MlbV3OddsPeriodGameOddsLineMovementErrorBody` | `sports_data_io/errors/mlb_v3_odds_period_game_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_pre_game_and_period_game_odds_by_date_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/PreGameOddsByDate/{date}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_pre_game_and_period_game_odds_by_date_sportsbook_group(date: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`, `sportsbook_group`
- **Params**: `format_` — path `format` · `date` — path · `sportsbook_group` — path `sportsbookGroup`
- **Returns (parsed)**: `list[GameInfoMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoMlbApi], MlbV3OddsPreGameAndPeriodGameOddsByDateSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsPreGameAndPeriodGameOddsByDateSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoMlbApi` | `sports_data_io/models/game_info_mlb_api.py` |
| `MlbV3OddsPreGameAndPeriodGameOddsByDateSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_pre_game_and_period_game_odds_by_date_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_pre_game_and_period_game_odds_line_movement_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/PreGameOddsLineMovement/{gameid}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_pre_game_and_period_game_odds_line_movement_sportsbook_group(gameid: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbook_group`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbook_group` — path `sportsbookGroup`
- **Returns (parsed)**: `list[GameInfoMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoMlbApi], MlbV3OddsPreGameAndPeriodGameOddsLineMovementSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsPreGameAndPeriodGameOddsLineMovementSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoMlbApi` | `sports_data_io/models/game_info_mlb_api.py` |
| `MlbV3OddsPreGameAndPeriodGameOddsLineMovementSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_pre_game_and_period_game_odds_line_movement_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_pre_game_and_period_game_odds_line_movement_with_resulting_sportsbook_group

- **Route**: `GET /v3/mlb/odds/{format}/PreGameOddsLineMovementWithResulting/{gameid}/{sportsbookGroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_pre_game_and_period_game_odds_line_movement_with_resulting_sportsbook_group(gameid: str, sportsbook_group: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbook_group`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbook_group` — path `sportsbookGroup`
- **Returns (parsed)**: `list[GameInfoResultMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoResultMlbApi], MlbV3OddsPreGameAndPeriodGameOddsLineMovementWithResultingSportsbookGroupErrorBody]`
- **Error**: `MlbV3OddsPreGameAndPeriodGameOddsLineMovementWithResultingSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoResultMlbApi` | `sports_data_io/models/game_info_result_mlb_api.py` |
| `MlbV3OddsPreGameAndPeriodGameOddsLineMovementWithResultingSportsbookGroupErrorBody` | `sports_data_io/errors/mlb_v3_odds_pre_game_and_period_game_odds_line_movement_with_resulting_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_pre_game_odds_by_date

- **Route**: `GET /v3/mlb/odds/{format}/GameOddsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_pre_game_odds_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameInfoMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoMlbApi], MlbV3OddsPreGameOddsByDateErrorBody]`
- **Error**: `MlbV3OddsPreGameOddsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoMlbApi` | `sports_data_io/models/game_info_mlb_api.py` |
| `MlbV3OddsPreGameOddsByDateErrorBody` | `sports_data_io/errors/mlb_v3_odds_pre_game_odds_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_pre_game_odds_line_movement

- **Route**: `GET /v3/mlb/odds/{format}/GameOddsLineMovement/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_pre_game_odds_line_movement(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `list[GameInfoMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoMlbApi], MlbV3OddsPreGameOddsLineMovementErrorBody]`
- **Error**: `MlbV3OddsPreGameOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoMlbApi` | `sports_data_io/models/game_info_mlb_api.py` |
| `MlbV3OddsPreGameOddsLineMovementErrorBody` | `sports_data_io/errors/mlb_v3_odds_pre_game_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_odds.mlb_v3_odds_sportsbooks_by_active

- **Route**: `GET /v3/mlb/odds/{format}/ActiveSportsbooks`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_odds_sportsbooks_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[Sportsbook]`
- **Returns (raw)**: `ApiResult[list[Sportsbook], MlbV3OddsSportsbooksByActiveErrorBody]`
- **Error**: `MlbV3OddsSportsbooksByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `Sportsbook` | `sports_data_io/models/sportsbook.py` |
| `MlbV3OddsSportsbooksByActiveErrorBody` | `sports_data_io/errors/mlb_v3_odds_sportsbooks_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

