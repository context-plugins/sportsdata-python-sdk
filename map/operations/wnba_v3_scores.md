<!-- Generated file — do not edit; regenerated with the SDK. -->

# WnbaV3Scores — operations

Accessor: `client.wnba_v3_scores` · Source: `sports_data_io/apis/wnba_v3_scores.py` · 40 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.wnba_v3_scores.wnba_v3_scores_are_games_in_progress

- **Route**: `GET /v3/wnba/scores/{format}/AreAnyGamesInProgress`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_are_games_in_progress(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `bool`
- **Returns (raw)**: `ApiResult[bool, WnbaV3ScoresAreGamesInProgressErrorBody]`
- **Error**: `WnbaV3ScoresAreGamesInProgressErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `WnbaV3ScoresAreGamesInProgressErrorBody` | `sports_data_io/errors/wnba_v3_scores_are_games_in_progress_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_events_by_date

- **Route**: `GET /v3/wnba/scores/{format}/BettingEventsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_events_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[BettingEventWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventWnbaApi], WnbaV3ScoresBettingEventsByDateErrorBody]`
- **Error**: `WnbaV3ScoresBettingEventsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventWnbaApi` | `sports_data_io/models/betting_event_wnba_api.py` |
| `WnbaV3ScoresBettingEventsByDateErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_events_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_events_by_season

- **Route**: `GET /v3/wnba/scores/{format}/BettingEvents/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_events_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[BettingEventWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventWnbaApi], WnbaV3ScoresBettingEventsBySeasonErrorBody]`
- **Error**: `WnbaV3ScoresBettingEventsBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventWnbaApi` | `sports_data_io/models/betting_event_wnba_api.py` |
| `WnbaV3ScoresBettingEventsBySeasonErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_events_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_futures_by_season

- **Route**: `GET /v3/wnba/scores/{format}/BettingFuturesBySeason/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_futures_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[BettingEventWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventWnbaApi], WnbaV3ScoresBettingFuturesBySeasonErrorBody]`
- **Error**: `WnbaV3ScoresBettingFuturesBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventWnbaApi` | `sports_data_io/models/betting_event_wnba_api.py` |
| `WnbaV3ScoresBettingFuturesBySeasonErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_futures_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_futures_by_season_sportsbook_group

- **Route**: `GET /v3/wnba/scores/{format}/BettingFuturesBySeason/{season}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_futures_by_season_sportsbook_group(season: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `season` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `list[BettingEventWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventWnbaApi], WnbaV3ScoresBettingFuturesBySeasonSportsbookGroupErrorBody]`
- **Error**: `WnbaV3ScoresBettingFuturesBySeasonSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventWnbaApi` | `sports_data_io/models/betting_event_wnba_api.py` |
| `WnbaV3ScoresBettingFuturesBySeasonSportsbookGroupErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_futures_by_season_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_market

- **Route**: `GET /v3/wnba/scores/{format}/BettingMarket/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketWnbaApi`
- **Returns (raw)**: `ApiResult[BettingMarketWnbaApi, WnbaV3ScoresBettingMarketErrorBody]`
- **Error**: `WnbaV3ScoresBettingMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketWnbaApi` | `sports_data_io/models/betting_market_wnba_api.py` |
| `WnbaV3ScoresBettingMarketErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_market_sportsbook_group

- **Route**: `GET /v3/wnba/scores/{format}/BettingMarket/{marketId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_market_sportsbook_group(market_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `market_id` — path `marketId` · `sportsbookgroup` — path
- **Returns (parsed)**: `BettingMarketWnbaApi`
- **Returns (raw)**: `ApiResult[BettingMarketWnbaApi, WnbaV3ScoresBettingMarketSportsbookGroupErrorBody]`
- **Error**: `WnbaV3ScoresBettingMarketSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketWnbaApi` | `sports_data_io/models/betting_market_wnba_api.py` |
| `WnbaV3ScoresBettingMarketSportsbookGroupErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_market_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_markets_by_event

- **Route**: `GET /v3/wnba/scores/{format}/BettingMarkets/{eventId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_markets_by_event(event_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId`
- **Returns (parsed)**: `list[BettingMarketWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketWnbaApi], WnbaV3ScoresBettingMarketsByEventErrorBody]`
- **Error**: `WnbaV3ScoresBettingMarketsByEventErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketWnbaApi` | `sports_data_io/models/betting_market_wnba_api.py` |
| `WnbaV3ScoresBettingMarketsByEventErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_markets_by_event_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_markets_by_event_sportsbook_group

- **Route**: `GET /v3/wnba/scores/{format}/BettingMarketsByEvent/{eventId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_markets_by_event_sportsbook_group(event_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `sportsbookgroup` — path
- **Returns (parsed)**: `list[BettingMarketWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketWnbaApi], WnbaV3ScoresBettingMarketsByEventSportsbookGroupErrorBody]`
- **Error**: `WnbaV3ScoresBettingMarketsByEventSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketWnbaApi` | `sports_data_io/models/betting_market_wnba_api.py` |
| `WnbaV3ScoresBettingMarketsByEventSportsbookGroupErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_markets_by_event_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_markets_by_game

- **Route**: `GET /v3/wnba/scores/{format}/BettingMarketsByGameID/{gameID}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_markets_by_game(game_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`
- **Params**: `format_` — path `format` · `game_id` — path `gameID`
- **Returns (parsed)**: `list[BettingMarketWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketWnbaApi], WnbaV3ScoresBettingMarketsByGameErrorBody]`
- **Error**: `WnbaV3ScoresBettingMarketsByGameErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketWnbaApi` | `sports_data_io/models/betting_market_wnba_api.py` |
| `WnbaV3ScoresBettingMarketsByGameErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_markets_by_game_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_markets_by_game_sportsbook_group

- **Route**: `GET /v3/wnba/scores/{format}/BettingMarketsByGameID/{gameID}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_markets_by_game_sportsbook_group(game_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `game_id` — path `gameID` · `sportsbookgroup` — path
- **Returns (parsed)**: `list[BettingMarketWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketWnbaApi], WnbaV3ScoresBettingMarketsByGameSportsbookGroupErrorBody]`
- **Error**: `WnbaV3ScoresBettingMarketsByGameSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketWnbaApi` | `sports_data_io/models/betting_market_wnba_api.py` |
| `WnbaV3ScoresBettingMarketsByGameSportsbookGroupErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_markets_by_game_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_markets_by_market_type

- **Route**: `GET /v3/wnba/scores/{format}/BettingMarketsByMarketType/{eventId}/{marketTypeID}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_markets_by_market_type(event_id: str, market_type_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `market_type_id` — path `marketTypeID`
- **Returns (parsed)**: `list[BettingMarketWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketWnbaApi], WnbaV3ScoresBettingMarketsByMarketTypeErrorBody]`
- **Error**: `WnbaV3ScoresBettingMarketsByMarketTypeErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketWnbaApi` | `sports_data_io/models/betting_market_wnba_api.py` |
| `WnbaV3ScoresBettingMarketsByMarketTypeErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_markets_by_market_type_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_markets_by_market_type_sportsbook_group

- **Route**: `GET /v3/wnba/scores/{format}/BettingMarketsByMarketType/{eventId}/{marketTypeID}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_markets_by_market_type_sportsbook_group(event_id: str, market_type_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `market_type_id` — path `marketTypeID` · `sportsbookgroup` — path
- **Returns (parsed)**: `list[BettingMarketWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketWnbaApi], WnbaV3ScoresBettingMarketsByMarketTypeSportsbookGroupErrorBody]`
- **Error**: `WnbaV3ScoresBettingMarketsByMarketTypeSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketWnbaApi` | `sports_data_io/models/betting_market_wnba_api.py` |
| `WnbaV3ScoresBettingMarketsByMarketTypeSportsbookGroupErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_markets_by_market_type_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_metadata

- **Route**: `GET /v3/wnba/scores/{format}/BettingMetadata`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_metadata(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `BettingEntityMetadataCollectionWnbaApi`
- **Returns (raw)**: `ApiResult[BettingEntityMetadataCollectionWnbaApi, WnbaV3ScoresBettingMetadataErrorBody]`
- **Error**: `WnbaV3ScoresBettingMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEntityMetadataCollectionWnbaApi` | `sports_data_io/models/betting_entity_metadata_collection_wnba_api.py` |
| `WnbaV3ScoresBettingMetadataErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_metadata_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_player_props_by_game

- **Route**: `GET /v3/wnba/scores/{format}/BettingPlayerPropsByGameID/{gameId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_player_props_by_game(game_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`
- **Params**: `format_` — path `format` · `game_id` — path `gameId`
- **Returns (parsed)**: `list[BettingMarketWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketWnbaApi], WnbaV3ScoresBettingPlayerPropsByGameErrorBody]`
- **Error**: `WnbaV3ScoresBettingPlayerPropsByGameErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketWnbaApi` | `sports_data_io/models/betting_market_wnba_api.py` |
| `WnbaV3ScoresBettingPlayerPropsByGameErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_player_props_by_game_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_betting_player_props_by_game_sportsbook_group

- **Route**: `GET /v3/wnba/scores/{format}/BettingPlayerPropsByGameID/{gameId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_betting_player_props_by_game_sportsbook_group(game_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `game_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `game_id` — path `gameId` · `sportsbookgroup` — path
- **Returns (parsed)**: `list[BettingMarketWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketWnbaApi], WnbaV3ScoresBettingPlayerPropsByGameSportsbookGroupErrorBody]`
- **Error**: `WnbaV3ScoresBettingPlayerPropsByGameSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketWnbaApi` | `sports_data_io/models/betting_market_wnba_api.py` |
| `WnbaV3ScoresBettingPlayerPropsByGameSportsbookGroupErrorBody` | `sports_data_io/errors/wnba_v3_scores_betting_player_props_by_game_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_box_score_final

- **Route**: `GET /v3/wnba/scores/{format}/BoxScoreFinal/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_box_score_final(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `BoxScoreWnbaApi`
- **Returns (raw)**: `ApiResult[BoxScoreWnbaApi, WnbaV3ScoresBoxScoreFinalErrorBody]`
- **Error**: `WnbaV3ScoresBoxScoreFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreWnbaApi` | `sports_data_io/models/box_score_wnba_api.py` |
| `WnbaV3ScoresBoxScoreFinalErrorBody` | `sports_data_io/errors/wnba_v3_scores_box_score_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_box_score_live_final

- **Route**: `GET /v3/wnba/scores/{format}/BoxScore/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_box_score_live_final(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `BoxScoreWnbaApi`
- **Returns (raw)**: `ApiResult[BoxScoreWnbaApi, WnbaV3ScoresBoxScoreLiveFinalErrorBody]`
- **Error**: `WnbaV3ScoresBoxScoreLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreWnbaApi` | `sports_data_io/models/box_score_wnba_api.py` |
| `WnbaV3ScoresBoxScoreLiveFinalErrorBody` | `sports_data_io/errors/wnba_v3_scores_box_score_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_box_scores_by_date_final

- **Route**: `GET /v3/wnba/scores/{format}/BoxScoresFinal/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_box_scores_by_date_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[BoxScoreWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BoxScoreWnbaApi], WnbaV3ScoresBoxScoresByDateFinalErrorBody]`
- **Error**: `WnbaV3ScoresBoxScoresByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreWnbaApi` | `sports_data_io/models/box_score_wnba_api.py` |
| `WnbaV3ScoresBoxScoresByDateFinalErrorBody` | `sports_data_io/errors/wnba_v3_scores_box_scores_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_box_scores_by_date_live_final

- **Route**: `GET /v3/wnba/scores/{format}/BoxScores/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_box_scores_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[BoxScoreWnbaApi]`
- **Returns (raw)**: `ApiResult[list[BoxScoreWnbaApi], WnbaV3ScoresBoxScoresByDateLiveFinalErrorBody]`
- **Error**: `WnbaV3ScoresBoxScoresByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreWnbaApi` | `sports_data_io/models/box_score_wnba_api.py` |
| `WnbaV3ScoresBoxScoresByDateLiveFinalErrorBody` | `sports_data_io/errors/wnba_v3_scores_box_scores_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_games_by_date_final

- **Route**: `GET /v3/wnba/scores/{format}/GamesByDateFinal/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_games_by_date_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameWnbaApi]`
- **Returns (raw)**: `ApiResult[list[GameWnbaApi], WnbaV3ScoresGamesByDateFinalErrorBody]`
- **Error**: `WnbaV3ScoresGamesByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameWnbaApi` | `sports_data_io/models/game_wnba_api.py` |
| `WnbaV3ScoresGamesByDateFinalErrorBody` | `sports_data_io/errors/wnba_v3_scores_games_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_games_by_date_live_final

- **Route**: `GET /v3/wnba/scores/{format}/GamesByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_games_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameWnbaApi]`
- **Returns (raw)**: `ApiResult[list[GameWnbaApi], WnbaV3ScoresGamesByDateLiveFinalErrorBody]`
- **Error**: `WnbaV3ScoresGamesByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameWnbaApi` | `sports_data_io/models/game_wnba_api.py` |
| `WnbaV3ScoresGamesByDateLiveFinalErrorBody` | `sports_data_io/errors/wnba_v3_scores_games_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_games_basic_by_date_final

- **Route**: `GET /v3/wnba/scores/{format}/ScoresBasicFinal/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_games_basic_by_date_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[ScoreBasicWnbaApi]`
- **Returns (raw)**: `ApiResult[list[ScoreBasicWnbaApi], WnbaV3ScoresGamesBasicByDateFinalErrorBody]`
- **Error**: `WnbaV3ScoresGamesBasicByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `ScoreBasicWnbaApi` | `sports_data_io/models/score_basic_wnba_api.py` |
| `WnbaV3ScoresGamesBasicByDateFinalErrorBody` | `sports_data_io/errors/wnba_v3_scores_games_basic_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_games_basic_by_date_live_final

- **Route**: `GET /v3/wnba/scores/{format}/ScoresBasic/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_games_basic_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[ScoreBasicWnbaApi]`
- **Returns (raw)**: `ApiResult[list[ScoreBasicWnbaApi], WnbaV3ScoresGamesBasicByDateLiveFinalErrorBody]`
- **Error**: `WnbaV3ScoresGamesBasicByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `ScoreBasicWnbaApi` | `sports_data_io/models/score_basic_wnba_api.py` |
| `WnbaV3ScoresGamesBasicByDateLiveFinalErrorBody` | `sports_data_io/errors/wnba_v3_scores_games_basic_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_player_details_by_active

- **Route**: `GET /v3/wnba/scores/{format}/Players`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_player_details_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[PlayerWnbaApi]`
- **Returns (raw)**: `ApiResult[list[PlayerWnbaApi], WnbaV3ScoresPlayerDetailsByActiveErrorBody]`
- **Error**: `WnbaV3ScoresPlayerDetailsByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerWnbaApi` | `sports_data_io/models/player_wnba_api.py` |
| `WnbaV3ScoresPlayerDetailsByActiveErrorBody` | `sports_data_io/errors/wnba_v3_scores_player_details_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_player_details_by_team

- **Route**: `GET /v3/wnba/scores/{format}/Players/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_player_details_by_team(team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team`
- **Params**: `format_` — path `format` · `team` — path
- **Returns (parsed)**: `list[PlayerWnbaApi]`
- **Returns (raw)**: `ApiResult[list[PlayerWnbaApi], WnbaV3ScoresPlayerDetailsByTeamErrorBody]`
- **Error**: `WnbaV3ScoresPlayerDetailsByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerWnbaApi` | `sports_data_io/models/player_wnba_api.py` |
| `WnbaV3ScoresPlayerDetailsByTeamErrorBody` | `sports_data_io/errors/wnba_v3_scores_player_details_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_player_season_stats

- **Route**: `GET /v3/wnba/scores/{format}/PlayerSeasonStats/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_player_season_stats(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[PlayerSeasonWnbaApi]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonWnbaApi], WnbaV3ScoresPlayerSeasonStatsErrorBody]`
- **Error**: `WnbaV3ScoresPlayerSeasonStatsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonWnbaApi` | `sports_data_io/models/player_season_wnba_api.py` |
| `WnbaV3ScoresPlayerSeasonStatsErrorBody` | `sports_data_io/errors/wnba_v3_scores_player_season_stats_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_player_season_stats_by_team

- **Route**: `GET /v3/wnba/scores/{format}/PlayerSeasonStatsByTeam/{season}/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_player_season_stats_by_team(season: str, team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `team`
- **Params**: `format_` — path `format` · `season` — path · `team` — path
- **Returns (parsed)**: `list[PlayerSeasonWnbaApi]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonWnbaApi], WnbaV3ScoresPlayerSeasonStatsByTeamErrorBody]`
- **Error**: `WnbaV3ScoresPlayerSeasonStatsByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonWnbaApi` | `sports_data_io/models/player_season_wnba_api.py` |
| `WnbaV3ScoresPlayerSeasonStatsByTeamErrorBody` | `sports_data_io/errors/wnba_v3_scores_player_season_stats_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_pre_game_odds_by_date

- **Route**: `GET /v3/wnba/scores/{format}/GameOddsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_pre_game_odds_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameInfoWnbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoWnbaApi], WnbaV3ScoresPreGameOddsByDateErrorBody]`
- **Error**: `WnbaV3ScoresPreGameOddsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoWnbaApi` | `sports_data_io/models/game_info_wnba_api.py` |
| `WnbaV3ScoresPreGameOddsByDateErrorBody` | `sports_data_io/errors/wnba_v3_scores_pre_game_odds_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_pre_game_odds_line_movement

- **Route**: `GET /v3/wnba/scores/{format}/GameOddsLineMovement/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_pre_game_odds_line_movement(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `list[GameInfoWnbaApi]`
- **Returns (raw)**: `ApiResult[list[GameInfoWnbaApi], WnbaV3ScoresPreGameOddsLineMovementErrorBody]`
- **Error**: `WnbaV3ScoresPreGameOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameInfoWnbaApi` | `sports_data_io/models/game_info_wnba_api.py` |
| `WnbaV3ScoresPreGameOddsLineMovementErrorBody` | `sports_data_io/errors/wnba_v3_scores_pre_game_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_schedules

- **Route**: `GET /v3/wnba/scores/{format}/Games/{Season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_schedules(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path `Season`
- **Returns (parsed)**: `list[GameWnbaApi]`
- **Returns (raw)**: `ApiResult[list[GameWnbaApi], WnbaV3ScoresSchedulesErrorBody]`
- **Error**: `WnbaV3ScoresSchedulesErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameWnbaApi` | `sports_data_io/models/game_wnba_api.py` |
| `WnbaV3ScoresSchedulesErrorBody` | `sports_data_io/errors/wnba_v3_scores_schedules_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_schedules_basic

- **Route**: `GET /v3/wnba/scores/{format}/SchedulesBasic/{Season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_schedules_basic(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path `Season`
- **Returns (parsed)**: `list[SchedulesBasic]`
- **Returns (raw)**: `ApiResult[list[SchedulesBasic], WnbaV3ScoresSchedulesBasicErrorBody]`
- **Error**: `WnbaV3ScoresSchedulesBasicErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `SchedulesBasic` | `sports_data_io/models/schedules_basic.py` |
| `WnbaV3ScoresSchedulesBasicErrorBody` | `sports_data_io/errors/wnba_v3_scores_schedules_basic_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_season_current

- **Route**: `GET /v3/wnba/scores/{format}/CurrentSeason`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_season_current(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `SeasonWnbaApi`
- **Returns (raw)**: `ApiResult[SeasonWnbaApi, WnbaV3ScoresSeasonCurrentErrorBody]`
- **Error**: `WnbaV3ScoresSeasonCurrentErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `SeasonWnbaApi` | `sports_data_io/models/season_wnba_api.py` |
| `WnbaV3ScoresSeasonCurrentErrorBody` | `sports_data_io/errors/wnba_v3_scores_season_current_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_sportsbooks_by_active

- **Route**: `GET /v3/wnba/scores/{format}/ActiveSportsbooks`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_sportsbooks_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[SportsbookWnbaApi]`
- **Returns (raw)**: `ApiResult[list[SportsbookWnbaApi], WnbaV3ScoresSportsbooksByActiveErrorBody]`
- **Error**: `WnbaV3ScoresSportsbooksByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `SportsbookWnbaApi` | `sports_data_io/models/sportsbook_wnba_api.py` |
| `WnbaV3ScoresSportsbooksByActiveErrorBody` | `sports_data_io/errors/wnba_v3_scores_sportsbooks_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_stadiums

- **Route**: `GET /v3/wnba/scores/{format}/Stadiums`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_stadiums(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[StadiumWnbaApi]`
- **Returns (raw)**: `ApiResult[list[StadiumWnbaApi], WnbaV3ScoresStadiumsErrorBody]`
- **Error**: `WnbaV3ScoresStadiumsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `StadiumWnbaApi` | `sports_data_io/models/stadium_wnba_api.py` |
| `WnbaV3ScoresStadiumsErrorBody` | `sports_data_io/errors/wnba_v3_scores_stadiums_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_standings

- **Route**: `GET /v3/wnba/scores/{format}/Standings/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_standings(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, WnbaV3ScoresStandingsErrorBody]`
- **Error**: `WnbaV3ScoresStandingsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `WnbaV3ScoresStandingsErrorBody` | `sports_data_io/errors/wnba_v3_scores_standings_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_team_game_stats_by_date_final

- **Route**: `GET /v3/wnba/scores/{format}/TeamGameStatsByDateFinal/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_team_game_stats_by_date_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[TeamGameWnbaApi]`
- **Returns (raw)**: `ApiResult[list[TeamGameWnbaApi], WnbaV3ScoresTeamGameStatsByDateFinalErrorBody]`
- **Error**: `WnbaV3ScoresTeamGameStatsByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamGameWnbaApi` | `sports_data_io/models/team_game_wnba_api.py` |
| `WnbaV3ScoresTeamGameStatsByDateFinalErrorBody` | `sports_data_io/errors/wnba_v3_scores_team_game_stats_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_team_game_stats_by_date_live_final

- **Route**: `GET /v3/wnba/scores/{format}/TeamGameStatsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_team_game_stats_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[TeamGameWnbaApi]`
- **Returns (raw)**: `ApiResult[list[TeamGameWnbaApi], WnbaV3ScoresTeamGameStatsByDateLiveFinalErrorBody]`
- **Error**: `WnbaV3ScoresTeamGameStatsByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamGameWnbaApi` | `sports_data_io/models/team_game_wnba_api.py` |
| `WnbaV3ScoresTeamGameStatsByDateLiveFinalErrorBody` | `sports_data_io/errors/wnba_v3_scores_team_game_stats_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_team_profiles_all

- **Route**: `GET /v3/wnba/scores/{format}/Teams`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_team_profiles_all(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[TeamWnbaApi]`
- **Returns (raw)**: `ApiResult[list[TeamWnbaApi], WnbaV3ScoresTeamProfilesAllErrorBody]`
- **Error**: `WnbaV3ScoresTeamProfilesAllErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamWnbaApi` | `sports_data_io/models/team_wnba_api.py` |
| `WnbaV3ScoresTeamProfilesAllErrorBody` | `sports_data_io/errors/wnba_v3_scores_team_profiles_all_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.wnba_v3_scores.wnba_v3_scores_team_season_stats

- **Route**: `GET /v3/wnba/scores/{format}/TeamSeasonStats/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def wnba_v3_scores_team_season_stats(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[TeamSeasonWnbaApi]`
- **Returns (raw)**: `ApiResult[list[TeamSeasonWnbaApi], WnbaV3ScoresTeamSeasonStatsErrorBody]`
- **Error**: `WnbaV3ScoresTeamSeasonStatsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamSeasonWnbaApi` | `sports_data_io/models/team_season_wnba_api.py` |
| `WnbaV3ScoresTeamSeasonStatsErrorBody` | `sports_data_io/errors/wnba_v3_scores_team_season_stats_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

