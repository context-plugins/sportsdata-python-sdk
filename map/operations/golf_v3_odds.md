<!-- Generated file — do not edit; regenerated with the SDK. -->

# GolfV3Odds — operations

Accessor: `client.golf_v3_odds` · Source: `sports_data_io/apis/golf_v3_odds.py` · 21 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.golf_v3_odds.golf_v3_odds_betting_events_by_date

- **Route**: `GET /v3/golf/odds/{format}/BettingEventsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_events_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[BettingEventGolfApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventGolfApi], GolfV3OddsBettingEventsByDateErrorBody]`
- **Error**: `GolfV3OddsBettingEventsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventGolfApi` | `sports_data_io/models/betting_event_golf_api.py` |
| `GolfV3OddsBettingEventsByDateErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_events_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_betting_events_by_season

- **Route**: `GET /v3/golf/odds/{format}/BettingEvents/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_events_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[BettingEventGolfApi]`
- **Returns (raw)**: `ApiResult[list[BettingEventGolfApi], GolfV3OddsBettingEventsBySeasonErrorBody]`
- **Error**: `GolfV3OddsBettingEventsBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEventGolfApi` | `sports_data_io/models/betting_event_golf_api.py` |
| `GolfV3OddsBettingEventsBySeasonErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_events_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_betting_market

- **Route**: `GET /v3/golf/odds/{format}/BettingMarket/{marketId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_market(market_id: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`
- **Params**: `format_` — path `format` · `market_id` — path `marketId`
- **Returns (parsed)**: `BettingMarketGolfApi`
- **Returns (raw)**: `ApiResult[BettingMarketGolfApi, GolfV3OddsBettingMarketErrorBody]`
- **Error**: `GolfV3OddsBettingMarketErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketGolfApi` | `sports_data_io/models/betting_market_golf_api.py` |
| `GolfV3OddsBettingMarketErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_market_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_betting_market_sportsbook_group

- **Route**: `GET /v3/golf/odds/{format}/BettingMarket/{marketId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_market_sportsbook_group(market_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `market_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `market_id` — path `marketId` · `sportsbookgroup` — path
- **Returns (parsed)**: `BettingMarketGolfApi`
- **Returns (raw)**: `ApiResult[BettingMarketGolfApi, GolfV3OddsBettingMarketSportsbookGroupErrorBody]`
- **Error**: `GolfV3OddsBettingMarketSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingMarketGolfApi` | `sports_data_io/models/betting_market_golf_api.py` |
| `GolfV3OddsBettingMarketSportsbookGroupErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_market_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_betting_markets_by_event

- **Route**: `GET /v3/golf/odds/{format}/BettingMarkets/{eventId}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_markets_by_event(event_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `include` — query
- **Returns (parsed)**: `list[BettingMarketGolfApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketGolfApi], GolfV3OddsBettingMarketsByEventErrorBody]`
- **Error**: `GolfV3OddsBettingMarketsByEventErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketGolfApi` | `sports_data_io/models/betting_market_golf_api.py` |
| `GolfV3OddsBettingMarketsByEventErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_markets_by_event_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_betting_markets_by_event_sportsbook_group

- **Route**: `GET /v3/golf/odds/{format}/BettingMarketsByEvent/{eventId}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_markets_by_event_sportsbook_group(event_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketGolfApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketGolfApi], GolfV3OddsBettingMarketsByEventSportsbookGroupErrorBody]`
- **Error**: `GolfV3OddsBettingMarketsByEventSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketGolfApi` | `sports_data_io/models/betting_market_golf_api.py` |
| `GolfV3OddsBettingMarketsByEventSportsbookGroupErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_markets_by_event_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_betting_markets_by_market_type

- **Route**: `GET /v3/golf/odds/{format}/BettingMarketsByMarketType/{eventId}/{marketTypeID}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_markets_by_market_type(event_id: str, market_type_id: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `market_type_id` — path `marketTypeID` · `include` — query
- **Returns (parsed)**: `list[BettingMarketGolfApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketGolfApi], GolfV3OddsBettingMarketsByMarketTypeErrorBody]`
- **Error**: `GolfV3OddsBettingMarketsByMarketTypeErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketGolfApi` | `sports_data_io/models/betting_market_golf_api.py` |
| `GolfV3OddsBettingMarketsByMarketTypeErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_markets_by_market_type_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_betting_markets_by_market_type_sportsbook_group

- **Route**: `GET /v3/golf/odds/{format}/BettingMarketsByMarketType/{eventId}/{marketTypeID}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_markets_by_market_type_sportsbook_group(event_id: str, market_type_id: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `market_type_id`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `event_id` — path `eventId` · `market_type_id` — path `marketTypeID` · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketGolfApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketGolfApi], GolfV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody]`
- **Error**: `GolfV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketGolfApi` | `sports_data_io/models/betting_market_golf_api.py` |
| `GolfV3OddsBettingMarketsByMarketTypeSportsbookGroupErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_markets_by_market_type_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_betting_markets_by_tournament

- **Route**: `GET /v3/golf/odds/{format}/BettingMarketsByTournamentID/{tournamentid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_markets_by_tournament(tournamentid: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tournamentid`
- **Params**: `format_` — path `format` · `tournamentid` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketGolfApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketGolfApi], GolfV3OddsBettingMarketsByTournamentErrorBody]`
- **Error**: `GolfV3OddsBettingMarketsByTournamentErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketGolfApi` | `sports_data_io/models/betting_market_golf_api.py` |
| `GolfV3OddsBettingMarketsByTournamentErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_markets_by_tournament_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_betting_markets_by_tournament_sportsbook_group

- **Route**: `GET /v3/golf/odds/{format}/BettingMarketsByTournamentID/{tournamentid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_markets_by_tournament_sportsbook_group(tournamentid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tournamentid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `tournamentid` — path · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketGolfApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketGolfApi], GolfV3OddsBettingMarketsByTournamentSportsbookGroupErrorBody]`
- **Error**: `GolfV3OddsBettingMarketsByTournamentSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketGolfApi` | `sports_data_io/models/betting_market_golf_api.py` |
| `GolfV3OddsBettingMarketsByTournamentSportsbookGroupErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_markets_by_tournament_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_betting_metadata

- **Route**: `GET /v3/golf/odds/{format}/BettingMetadata`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_metadata(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `BettingEntityMetadataCollectionGolfApi`
- **Returns (raw)**: `ApiResult[BettingEntityMetadataCollectionGolfApi, GolfV3OddsBettingMetadataErrorBody]`
- **Error**: `GolfV3OddsBettingMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BettingEntityMetadataCollectionGolfApi` | `sports_data_io/models/betting_entity_metadata_collection_golf_api.py` |
| `GolfV3OddsBettingMetadataErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_metadata_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_betting_player_props_by_tournament_sportsbook_group

- **Route**: `GET /v3/golf/odds/{format}/BettingPlayerPropsByTournamentID/{tournamentid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_betting_player_props_by_tournament_sportsbook_group(tournamentid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, include: IncludeOrStr | None = Include.AVAILABLE, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tournamentid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `tournamentid` — path · `sportsbookgroup` — path · `include` — query
- **Returns (parsed)**: `list[BettingMarketGolfApi]`
- **Returns (raw)**: `ApiResult[list[BettingMarketGolfApi], GolfV3OddsBettingPlayerPropsByTournamentSportsbookGroupErrorBody]`
- **Error**: `GolfV3OddsBettingPlayerPropsByTournamentSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `IncludeOrStr` | `sports_data_io/models/enums/include.py` |
| `BettingMarketGolfApi` | `sports_data_io/models/betting_market_golf_api.py` |
| `GolfV3OddsBettingPlayerPropsByTournamentSportsbookGroupErrorBody` | `sports_data_io/errors/golf_v3_odds_betting_player_props_by_tournament_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_in_play_tournament_odds

- **Route**: `GET /v3/golf/odds/{format}/InPlayTournamentOdds/{tournamentid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_in_play_tournament_odds(tournamentid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tournamentid`
- **Params**: `format_` — path `format` · `tournamentid` — path
- **Returns (parsed)**: `TournamentOdds`
- **Returns (raw)**: `ApiResult[TournamentOdds, GolfV3OddsInPlayTournamentOddsErrorBody]`
- **Error**: `GolfV3OddsInPlayTournamentOddsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TournamentOdds` | `sports_data_io/models/tournament_odds.py` |
| `GolfV3OddsInPlayTournamentOddsErrorBody` | `sports_data_io/errors/golf_v3_odds_in_play_tournament_odds_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_in_play_tournament_odds_sportsbook_group

- **Route**: `GET /v3/golf/odds/{format}/InPlayTournamentOdds/{tournamentid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_in_play_tournament_odds_sportsbook_group(tournamentid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tournamentid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `tournamentid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `TournamentOdds`
- **Returns (raw)**: `ApiResult[TournamentOdds, GolfV3OddsInPlayTournamentOddsSportsbookGroupErrorBody]`
- **Error**: `GolfV3OddsInPlayTournamentOddsSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TournamentOdds` | `sports_data_io/models/tournament_odds.py` |
| `GolfV3OddsInPlayTournamentOddsSportsbookGroupErrorBody` | `sports_data_io/errors/golf_v3_odds_in_play_tournament_odds_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_in_play_tournament_odds_line_movement

- **Route**: `GET /v3/golf/odds/{format}/InPlayTournamentOddsLineMovement/{tournamentid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_in_play_tournament_odds_line_movement(tournamentid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tournamentid`
- **Params**: `format_` — path `format` · `tournamentid` — path
- **Returns (parsed)**: `TournamentOdds`
- **Returns (raw)**: `ApiResult[TournamentOdds, GolfV3OddsInPlayTournamentOddsLineMovementErrorBody]`
- **Error**: `GolfV3OddsInPlayTournamentOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TournamentOdds` | `sports_data_io/models/tournament_odds.py` |
| `GolfV3OddsInPlayTournamentOddsLineMovementErrorBody` | `sports_data_io/errors/golf_v3_odds_in_play_tournament_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_in_play_tournament_odds_line_movement_sportsbook_group

- **Route**: `GET /v3/golf/odds/{format}/InPlayTournamentOddsLineMovement/{tournamentid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_in_play_tournament_odds_line_movement_sportsbook_group(tournamentid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tournamentid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `tournamentid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `TournamentOdds`
- **Returns (raw)**: `ApiResult[TournamentOdds, GolfV3OddsInPlayTournamentOddsLineMovementSportsbookGroupErrorBody]`
- **Error**: `GolfV3OddsInPlayTournamentOddsLineMovementSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TournamentOdds` | `sports_data_io/models/tournament_odds.py` |
| `GolfV3OddsInPlayTournamentOddsLineMovementSportsbookGroupErrorBody` | `sports_data_io/errors/golf_v3_odds_in_play_tournament_odds_line_movement_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_sportsbooks_by_active

- **Route**: `GET /v3/golf/odds/{format}/ActiveSportsbooks`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_sportsbooks_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[SportsbookGolfApi]`
- **Returns (raw)**: `ApiResult[list[SportsbookGolfApi], GolfV3OddsSportsbooksByActiveErrorBody]`
- **Error**: `GolfV3OddsSportsbooksByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `SportsbookGolfApi` | `sports_data_io/models/sportsbook_golf_api.py` |
| `GolfV3OddsSportsbooksByActiveErrorBody` | `sports_data_io/errors/golf_v3_odds_sportsbooks_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_tournament_odds

- **Route**: `GET /v3/golf/odds/{format}/TournamentOdds/{tournamentid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_tournament_odds(tournamentid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tournamentid`
- **Params**: `format_` — path `format` · `tournamentid` — path
- **Returns (parsed)**: `TournamentOdds`
- **Returns (raw)**: `ApiResult[TournamentOdds, GolfV3OddsTournamentOddsErrorBody]`
- **Error**: `GolfV3OddsTournamentOddsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TournamentOdds` | `sports_data_io/models/tournament_odds.py` |
| `GolfV3OddsTournamentOddsErrorBody` | `sports_data_io/errors/golf_v3_odds_tournament_odds_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_tournament_odds_sportsbook_group

- **Route**: `GET /v3/golf/odds/{format}/TournamentOdds/{tournamentid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_tournament_odds_sportsbook_group(tournamentid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tournamentid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `tournamentid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `TournamentOdds`
- **Returns (raw)**: `ApiResult[TournamentOdds, GolfV3OddsTournamentOddsSportsbookGroupErrorBody]`
- **Error**: `GolfV3OddsTournamentOddsSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TournamentOdds` | `sports_data_io/models/tournament_odds.py` |
| `GolfV3OddsTournamentOddsSportsbookGroupErrorBody` | `sports_data_io/errors/golf_v3_odds_tournament_odds_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_tournament_odds_line_movement

- **Route**: `GET /v3/golf/odds/{format}/TournamentOddsLineMovement/{tournamentid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_tournament_odds_line_movement(tournamentid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tournamentid`
- **Params**: `format_` — path `format` · `tournamentid` — path
- **Returns (parsed)**: `TournamentOdds`
- **Returns (raw)**: `ApiResult[TournamentOdds, GolfV3OddsTournamentOddsLineMovementErrorBody]`
- **Error**: `GolfV3OddsTournamentOddsLineMovementErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TournamentOdds` | `sports_data_io/models/tournament_odds.py` |
| `GolfV3OddsTournamentOddsLineMovementErrorBody` | `sports_data_io/errors/golf_v3_odds_tournament_odds_line_movement_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.golf_v3_odds.golf_v3_odds_tournament_odds_line_movement_sportsbook_group

- **Route**: `GET /v3/golf/odds/{format}/TournamentOddsLineMovement/{tournamentid}/{sportsbookgroup}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def golf_v3_odds_tournament_odds_line_movement_sportsbook_group(tournamentid: str, sportsbookgroup: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tournamentid`, `sportsbookgroup`
- **Params**: `format_` — path `format` · `tournamentid` — path · `sportsbookgroup` — path
- **Returns (parsed)**: `TournamentOdds`
- **Returns (raw)**: `ApiResult[TournamentOdds, GolfV3OddsTournamentOddsLineMovementSportsbookGroupErrorBody]`
- **Error**: `GolfV3OddsTournamentOddsLineMovementSportsbookGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TournamentOdds` | `sports_data_io/models/tournament_odds.py` |
| `GolfV3OddsTournamentOddsLineMovementSportsbookGroupErrorBody` | `sports_data_io/errors/golf_v3_odds_tournament_odds_line_movement_sportsbook_group_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

