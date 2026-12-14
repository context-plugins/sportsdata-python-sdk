<!-- Generated file — do not edit; regenerated with the SDK. -->

# CbbV3Odds — operations

Accessor: `client.cbb_v3_odds` · Source: `sports_data_io/apis/cbb_v3_odds.py` · 34 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cbb_v3_odds.cbb_v3_odds_alternate_market_pre_game_odds_by_date

- **Route**: `GET /v3/cbb/odds/{format}/AlternateMarketGameOddsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_alternate_market_pre_game_odds_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameInfoCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoCbbApi], CbbV3OddsAlternateMarketPreGameOddsByDateErrorBody]`
- **Error**: `CbbV3OddsAlternateMarketPreGameOddsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoCbbApi` | `sports_data_io/models/game_info_cbb_api.py` |
| `CbbV3OddsAlternateMarketPreGameOddsByDateErrorBody` | `sports_data_io/errors/cbb_v3_odds_alternate_market_pre_game_odds_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_alternate_market_pre_game_odds_line_movement

- **Route**: `GET /v3/cbb/odds/{format}/AlternateMarketGameOddsLineMovement/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_alternate_market_pre_game_odds_line_movement(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `list[GameInfoCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoCbbApi], CbbV3OddsAlternateMarketPreGameOddsLineMovementErrorBody]`
- **Error**: `CbbV3OddsAlternateMarketPreGameOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoCbbApi` | `sports_data_io/models/game_info_cbb_api.py` |
| `CbbV3OddsAlternateMarketPreGameOddsLineMovementErrorBody` | `sports_data_io/errors/cbb_v3_odds_alternate_market_pre_game_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_events_by_date

- **Route**: `GET /v3/cbb/odds/{format}/BettingEventsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_events_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[BettingEventCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventCbbApi], CbbV3OddsBettingEventsByDateErrorBody]`
- **Error**: `CbbV3OddsBettingEventsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventCbbApi` | `sports_data_io/models/betting_event_cbb_api.py` |
| `CbbV3OddsBettingEventsByDateErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_events_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_events_by_season

- **Route**: `GET /v3/cbb/odds/{format}/BettingEvents/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_events_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[BettingEventCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventCbbApi], CbbV3OddsBettingEventsBySeasonErrorBody]`
- **Error**: `CbbV3OddsBettingEventsBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventCbbApi` | `sports_data_io/models/betting_event_cbb_api.py` |
| `CbbV3OddsBettingEventsBySeasonErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_events_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_futures_by_season

- **Route**: `GET /v3/cbb/odds/{format}/BettingFuturesBySeason/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_futures_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[BettingEventCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventCbbApi], CbbV3OddsBettingFuturesBySeasonErrorBody]`
- **Error**: `CbbV3OddsBettingFuturesBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventCbbApi` | `sports_data_io/models/betting_event_cbb_api.py` |
| `CbbV3OddsBettingFuturesBySeasonErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_futures_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_futures_by_season_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/BettingFuturesBySeason/{season}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_futures_by_season_sportsbook_group(season: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `season` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[BettingEventCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventCbbApi], CbbV3OddsBettingFuturesBySeasonSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsBettingFuturesBySeasonSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventCbbApi` | `sports_data_io/models/betting_event_cbb_api.py` |
| `CbbV3OddsBettingFuturesBySeasonSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_futures_by_season_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_market

- **Route**: `GET /v3/cbb/odds/{format}/BettingMarket/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketCbbApi`
- **Returns (raw)**: `ApiResult[BettingMarketCbbApi, CbbV3OddsBettingMarketErrorBody]`
- **Error**: `CbbV3OddsBettingMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketCbbApi` | `sports_data_io/models/betting_market_cbb_api.py` |
| `CbbV3OddsBettingMarketErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_market_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/BettingMarket/{marketId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_market_sportsbook_group(market_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `market_id` — path `marketId` · `sportsbookgroup` — path
- **Returns (parsed)**: `BettingMarketCbbApi`
- **Returns (raw)**: `ApiResult[BettingMarketCbbApi, CbbV3OddsBettingMarketSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsBettingMarketSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketCbbApi` | `sports_data_io/models/betting_market_cbb_api.py` |
| `CbbV3OddsBettingMarketSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_market_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_markets_by_event

- **Route**: `GET /v3/cbb/odds/{format}/BettingMarkets/{eventId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_markets_by_event(event_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `include` — query
- **Returns (parsed)**: `list[BettingMarketCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketCbbApi], CbbV3OddsBettingMarketsByEventErrorBody]`
- **Error**: `CbbV3OddsBettingMarketsByEventErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketCbbApi` | `sports_data_io/models/betting_market_cbb_api.py` |
| `CbbV3OddsBettingMarketsByEventErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_markets_by_event_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_markets_by_event_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/BettingMarketsByEvent/{eventId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_markets_by_event_sportsbook_group(event_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketCbbApi], CbbV3OddsBettingMarketsByEventSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsBettingMarketsByEventSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketCbbApi` | `sports_data_io/models/betting_market_cbb_api.py` |
| `CbbV3OddsBettingMarketsByEventSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_markets_by_event_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_markets_by_game

- **Route**: `GET /v3/cbb/odds/{format}/BettingMarketsByGameID/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_markets_by_game(gameid: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketCbbApi], CbbV3OddsBettingMarketsByGameErrorBody]`
- **Error**: `CbbV3OddsBettingMarketsByGameErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketCbbApi` | `sports_data_io/models/betting_market_cbb_api.py` |
| `CbbV3OddsBettingMarketsByGameErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_markets_by_game_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_markets_by_game_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/BettingMarketsByGameID/{gameid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_markets_by_game_sportsbook_group(gameid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketCbbApi], CbbV3OddsBettingMarketsByGameSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsBettingMarketsByGameSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketCbbApi` | `sports_data_io/models/betting_market_cbb_api.py` |
| `CbbV3OddsBettingMarketsByGameSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_markets_by_game_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_markets_by_market_type

- **Route**: `GET /v3/cbb/odds/{format}/BettingMarketsByMarketType/{eventId}/{marketTypeID}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_markets_by_market_type(event_id: str, market_type_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `market_type_id` — path `marketTypeID` · `include` — query
- **Returns (parsed)**: `list[BettingMarketCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketCbbApi], CbbV3OddsBettingMarketsByMarketTypeErrorBody]`
- **Error**: `CbbV3OddsBettingMarketsByMarketTypeErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketCbbApi` | `sports_data_io/models/betting_market_cbb_api.py` |
| `CbbV3OddsBettingMarketsByMarketTypeErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_markets_by_market_type_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_markets_by_market_type_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/BettingMarketsByMarketType/{eventId}/{marketTypeID}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_markets_by_market_type_sportsbook_group(event_id: str, market_type_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `market_type_id` — path `marketTypeID` · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketCbbApi], CbbV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketCbbApi` | `sports_data_io/models/betting_market_cbb_api.py` |
| `CbbV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_markets_by_market_type_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_metadata

- **Route**: `GET /v3/cbb/odds/{format}/BettingMetadata`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_metadata(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `BettingEntityMetadataCollectionCbbApi`
- **Returns (raw)**: `ApiResult[BettingEntityMetadataCollectionCbbApi, CbbV3OddsBettingMetadataErrorBody]`
- **Error**: `CbbV3OddsBettingMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEntityMetadataCollectionCbbApi` | `sports_data_io/models/betting_entity_metadata_collection_cbb_api.py` |
| `CbbV3OddsBettingMetadataErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_metadata_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_player_props_by_game

- **Route**: `GET /v3/cbb/odds/{format}/BettingPlayerPropsByGameID/{gameId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_player_props_by_game(game_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`
- **Params**: `format_` — path `format` · `game_id` — path `gameId` · `include` — query
- **Returns (parsed)**: `list[BettingMarketCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketCbbApi], CbbV3OddsBettingPlayerPropsByGameErrorBody]`
- **Error**: `CbbV3OddsBettingPlayerPropsByGameErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketCbbApi` | `sports_data_io/models/betting_market_cbb_api.py` |
| `CbbV3OddsBettingPlayerPropsByGameErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_player_props_by_game_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_player_props_by_game_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/BettingPlayerPropsByGameID/{gameId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_player_props_by_game_sportsbook_group(game_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `game_id` — path `gameId` · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketCbbApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketCbbApi], CbbV3OddsBettingPlayerPropsByGameSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsBettingPlayerPropsByGameSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketCbbApi` | `sports_data_io/models/betting_market_cbb_api.py` |
| `CbbV3OddsBettingPlayerPropsByGameSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_player_props_by_game_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_results_by_market

- **Route**: `GET /v3/cbb/odds/{format}/BettingMarketResults/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_results_by_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketResultCbbApi`
- **Returns (raw)**: `ApiResult[BettingMarketResultCbbApi, CbbV3OddsBettingResultsByMarketErrorBody]`
- **Error**: `CbbV3OddsBettingResultsByMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketResultCbbApi` | `sports_data_io/models/betting_market_result_cbb_api.py` |
| `CbbV3OddsBettingResultsByMarketErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_results_by_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_results_by_market_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/BettingResultsByMarket/{marketId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_results_by_market_sportsbook_group(market_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `market_id` — path `marketId` · `sportsbookgroup` — path
- **Returns (parsed)**: `BettingMarketResultCbbApi`
- **Returns (raw)**: `ApiResult[BettingMarketResultCbbApi, CbbV3OddsBettingResultsByMarketSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsBettingResultsByMarketSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketResultCbbApi` | `sports_data_io/models/betting_market_result_cbb_api.py` |
| `CbbV3OddsBettingResultsByMarketSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_results_by_market_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_splits_by_betting_market

- **Route**: `GET /v3/cbb/odds/{format}/BettingSplitsByMarketId/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_splits_by_betting_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketSplitCbbApi`
- **Returns (raw)**: `ApiResult[BettingMarketSplitCbbApi, CbbV3OddsBettingSplitsByBettingMarketErrorBody]`
- **Error**: `CbbV3OddsBettingSplitsByBettingMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketSplitCbbApi` | `sports_data_io/models/betting_market_split_cbb_api.py` |
| `CbbV3OddsBettingSplitsByBettingMarketErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_splits_by_betting_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_splits_by_game

- **Route**: `GET /v3/cbb/odds/{format}/BettingSplitsByGameId/{gameId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_splits_by_game(game_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`
- **Params**: `format_` — path `format` · `game_id` — path `gameId`
- **Returns (parsed)**: `GameBettingSplitCbbApi`
- **Returns (raw)**: `ApiResult[GameBettingSplitCbbApi, CbbV3OddsBettingSplitsByGameErrorBody]`
- **Error**: `CbbV3OddsBettingSplitsByGameErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameBettingSplitCbbApi` | `sports_data_io/models/game_betting_split_cbb_api.py` |
| `CbbV3OddsBettingSplitsByGameErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_splits_by_game_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_trends_by_matchup

- **Route**: `GET /v3/cbb/odds/{format}/MatchupTrends/{team}/{opponent}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_trends_by_matchup(team: str, opponent: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team`, `opponent`
- **Params**: `format_` — path `format` · `team` — path · `opponent` — path
- **Returns (parsed)**: `MatchupTrendsCbbApi`
- **Returns (raw)**: `ApiResult[MatchupTrendsCbbApi, CbbV3OddsBettingTrendsByMatchupErrorBody]`
- **Error**: `CbbV3OddsBettingTrendsByMatchupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `MatchupTrendsCbbApi` | `sports_data_io/models/matchup_trends_cbb_api.py` |
| `CbbV3OddsBettingTrendsByMatchupErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_trends_by_matchup_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_betting_trends_by_team

- **Route**: `GET /v3/cbb/odds/{format}/TeamTrends/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_betting_trends_by_team(team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team`
- **Params**: `format_` — path `format` · `team` — path
- **Returns (parsed)**: `TeamTrendsCbbApi`
- **Returns (raw)**: `ApiResult[TeamTrendsCbbApi, CbbV3OddsBettingTrendsByTeamErrorBody]`
- **Error**: `CbbV3OddsBettingTrendsByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamTrendsCbbApi` | `sports_data_io/models/team_trends_cbb_api.py` |
| `CbbV3OddsBettingTrendsByTeamErrorBody` | `sports_data_io/errors/cbb_v3_odds_betting_trends_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_in_game_odds_by_date

- **Route**: `GET /v3/cbb/odds/{format}/LiveGameOddsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_in_game_odds_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameInfoCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoCbbApi], CbbV3OddsInGameOddsByDateErrorBody]`
- **Error**: `CbbV3OddsInGameOddsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoCbbApi` | `sports_data_io/models/game_info_cbb_api.py` |
| `CbbV3OddsInGameOddsByDateErrorBody` | `sports_data_io/errors/cbb_v3_odds_in_game_odds_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_in_game_odds_by_date_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/InGameOddsByDate/{date}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_in_game_odds_by_date_sportsbook_group(date: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `date` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoCbbApi], CbbV3OddsInGameOddsByDateSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsInGameOddsByDateSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoCbbApi` | `sports_data_io/models/game_info_cbb_api.py` |
| `CbbV3OddsInGameOddsByDateSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_in_game_odds_by_date_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_in_game_odds_line_movement

- **Route**: `GET /v3/cbb/odds/{format}/LiveGameOddsLineMovement/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_in_game_odds_line_movement(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `list[GameInfoCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoCbbApi], CbbV3OddsInGameOddsLineMovementErrorBody]`
- **Error**: `CbbV3OddsInGameOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoCbbApi` | `sports_data_io/models/game_info_cbb_api.py` |
| `CbbV3OddsInGameOddsLineMovementErrorBody` | `sports_data_io/errors/cbb_v3_odds_in_game_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_in_game_odds_line_movement_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/InGameLineMovement/{gameid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_in_game_odds_line_movement_sportsbook_group(gameid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoCbbApi], CbbV3OddsInGameOddsLineMovementSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsInGameOddsLineMovementSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoCbbApi` | `sports_data_io/models/game_info_cbb_api.py` |
| `CbbV3OddsInGameOddsLineMovementSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_in_game_odds_line_movement_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_in_game_odds_line_movement_with_resulting_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/InGameLineMovementWithResulting/{gameid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_in_game_odds_line_movement_with_resulting_sportsbook_group(gameid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoResultCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoResultCbbApi], CbbV3OddsInGameOddsLineMovementWithResultingSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsInGameOddsLineMovementWithResultingSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoResultCbbApi` | `sports_data_io/models/game_info_result_cbb_api.py` |
| `CbbV3OddsInGameOddsLineMovementWithResultingSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_in_game_odds_line_movement_with_resulting_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_pre_game_and_period_game_odds_by_date_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/PreGameOddsByDate/{date}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_pre_game_and_period_game_odds_by_date_sportsbook_group(date: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `date` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoCbbApi], CbbV3OddsPreGameAndPeriodGameOddsByDateSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsPreGameAndPeriodGameOddsByDateSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoCbbApi` | `sports_data_io/models/game_info_cbb_api.py` |
| `CbbV3OddsPreGameAndPeriodGameOddsByDateSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_pre_game_and_period_game_odds_by_date_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_pre_game_and_period_game_odds_line_movement_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/PreGameOddsLineMovement/{gameid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_pre_game_and_period_game_odds_line_movement_sportsbook_group(gameid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoCbbApi], CbbV3OddsPreGameAndPeriodGameOddsLineMovementSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsPreGameAndPeriodGameOddsLineMovementSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoCbbApi` | `sports_data_io/models/game_info_cbb_api.py` |
| `CbbV3OddsPreGameAndPeriodGameOddsLineMovementSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_pre_game_and_period_game_odds_line_movement_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_pre_game_and_period_game_odds_line_movement_with_resulting_sportsbook_group

- **Route**: `GET /v3/cbb/odds/{format}/PreGameOddsLineMovementWithResulting/{gameid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_pre_game_and_period_game_odds_line_movement_with_resulting_sportsbook_group(gameid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `gameid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[GameInfoResultCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoResultCbbApi], CbbV3OddsPreGameAndPeriodGameOddsLineMovementWithResultingSportsbookGroupErrorBody]`
- **Error**: `CbbV3OddsPreGameAndPeriodGameOddsLineMovementWithResultingSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoResultCbbApi` | `sports_data_io/models/game_info_result_cbb_api.py` |
| `CbbV3OddsPreGameAndPeriodGameOddsLineMovementWithResultingSportsbookGroupErrorBody` | `sports_data_io/errors/cbb_v3_odds_pre_game_and_period_game_odds_line_movement_with_resulting_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_pre_game_odds_by_date

- **Route**: `GET /v3/cbb/odds/{format}/GameOddsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_pre_game_odds_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameInfoCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoCbbApi], CbbV3OddsPreGameOddsByDateErrorBody]`
- **Error**: `CbbV3OddsPreGameOddsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoCbbApi` | `sports_data_io/models/game_info_cbb_api.py` |
| `CbbV3OddsPreGameOddsByDateErrorBody` | `sports_data_io/errors/cbb_v3_odds_pre_game_odds_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_pre_game_odds_line_movement

- **Route**: `GET /v3/cbb/odds/{format}/GameOddsLineMovement/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_pre_game_odds_line_movement(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `list[GameInfoCbbApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoCbbApi], CbbV3OddsPreGameOddsLineMovementErrorBody]`
- **Error**: `CbbV3OddsPreGameOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoCbbApi` | `sports_data_io/models/game_info_cbb_api.py` |
| `CbbV3OddsPreGameOddsLineMovementErrorBody` | `sports_data_io/errors/cbb_v3_odds_pre_game_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.cbb_v3_odds.cbb_v3_odds_sportsbooks_by_active

- **Route**: `GET /v3/cbb/odds/{format}/ActiveSportsbooks`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def cbb_v3_odds_sportsbooks_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[SportsbookCbbApi]`
- **Returns (raw)**: `ApiResult[list[SportsbookCbbApi], CbbV3OddsSportsbooksByActiveErrorBody]`
- **Error**: `CbbV3OddsSportsbooksByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `SportsbookCbbApi` | `sports_data_io/models/sportsbook_cbb_api.py` |
| `CbbV3OddsSportsbooksByActiveErrorBody` | `sports_data_io/errors/cbb_v3_odds_sportsbooks_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

