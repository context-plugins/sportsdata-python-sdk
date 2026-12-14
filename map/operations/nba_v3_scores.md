<!-- Generated file — do not edit; regenerated with the SDK. -->

# NbaV3Scores — operations

Accessor: `client.nba_v3_scores` · Source: `sports_data_io/apis/nba_v3_scores.py` · 27 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.nba_v3_scores.nba_v3_scores_are_games_in_progress

- **Route**: `GET /v3/nba/scores/{format}/AreAnyGamesInProgress`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_are_games_in_progress(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `bool`
- **Returns (raw)**: `ApiResult[bool, NbaV3ScoresAreGamesInProgressErrorBody]`
- **Error**: `NbaV3ScoresAreGamesInProgressErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `NbaV3ScoresAreGamesInProgressErrorBody` | `sports_data_io/errors/nba_v3_scores_are_games_in_progress_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_depth_charts

- **Route**: `GET /v3/nba/scores/{format}/DepthCharts`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_depth_charts(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[TeamDepthChartNbaApi]`
- **Returns (raw)**: `ApiResult[list[TeamDepthChartNbaApi], NbaV3ScoresDepthChartsErrorBody]`
- **Error**: `NbaV3ScoresDepthChartsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamDepthChartNbaApi` | `sports_data_io/models/team_depth_chart_nba_api.py` |
| `NbaV3ScoresDepthChartsErrorBody` | `sports_data_io/errors/nba_v3_scores_depth_charts_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_games_by_date_final

- **Route**: `GET /v3/nba/scores/{format}/GamesByDateFinal/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_games_by_date_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[Game]`
- **Returns (raw)**: `ApiResult[list[Game], NbaV3ScoresGamesByDateFinalErrorBody]`
- **Error**: `NbaV3ScoresGamesByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `Game` | `sports_data_io/models/game.py` |
| `NbaV3ScoresGamesByDateFinalErrorBody` | `sports_data_io/errors/nba_v3_scores_games_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_games_by_date_live_final

- **Route**: `GET /v3/nba/scores/{format}/GamesByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_games_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[Game]`
- **Returns (raw)**: `ApiResult[list[Game], NbaV3ScoresGamesByDateLiveFinalErrorBody]`
- **Error**: `NbaV3ScoresGamesByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `Game` | `sports_data_io/models/game.py` |
| `NbaV3ScoresGamesByDateLiveFinalErrorBody` | `sports_data_io/errors/nba_v3_scores_games_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_games_basic_by_date_final

- **Route**: `GET /v3/nba/scores/{format}/ScoresBasicFinal/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_games_basic_by_date_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[ScoreBasicNbaApi]`
- **Returns (raw)**: `ApiResult[list[ScoreBasicNbaApi], NbaV3ScoresGamesBasicByDateFinalErrorBody]`
- **Error**: `NbaV3ScoresGamesBasicByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `ScoreBasicNbaApi` | `sports_data_io/models/score_basic_nba_api.py` |
| `NbaV3ScoresGamesBasicByDateFinalErrorBody` | `sports_data_io/errors/nba_v3_scores_games_basic_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_games_basic_by_date_live_final

- **Route**: `GET /v3/nba/scores/{format}/ScoresBasic/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_games_basic_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[ScoreBasicNbaApi]`
- **Returns (raw)**: `ApiResult[list[ScoreBasicNbaApi], NbaV3ScoresGamesBasicByDateLiveFinalErrorBody]`
- **Error**: `NbaV3ScoresGamesBasicByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `ScoreBasicNbaApi` | `sports_data_io/models/score_basic_nba_api.py` |
| `NbaV3ScoresGamesBasicByDateLiveFinalErrorBody` | `sports_data_io/errors/nba_v3_scores_games_basic_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_news

- **Route**: `GET /v3/nba/scores/{format}/News`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_news(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[NewsNbaApi]`
- **Returns (raw)**: `ApiResult[list[NewsNbaApi], NbaV3ScoresNewsErrorBody]`
- **Error**: `NbaV3ScoresNewsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `NewsNbaApi` | `sports_data_io/models/news_nba_api.py` |
| `NbaV3ScoresNewsErrorBody` | `sports_data_io/errors/nba_v3_scores_news_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_news_by_date

- **Route**: `GET /v3/nba/scores/{format}/NewsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_news_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[NewsNbaApi]`
- **Returns (raw)**: `ApiResult[list[NewsNbaApi], NbaV3ScoresNewsByDateErrorBody]`
- **Error**: `NbaV3ScoresNewsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `NewsNbaApi` | `sports_data_io/models/news_nba_api.py` |
| `NbaV3ScoresNewsByDateErrorBody` | `sports_data_io/errors/nba_v3_scores_news_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_player_details_by_active

- **Route**: `GET /v3/nba/scores/{format}/Players`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_player_details_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[PlayerNbaApi]`
- **Returns (raw)**: `ApiResult[list[PlayerNbaApi], NbaV3ScoresPlayerDetailsByActiveErrorBody]`
- **Error**: `NbaV3ScoresPlayerDetailsByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerNbaApi` | `sports_data_io/models/player_nba_api.py` |
| `NbaV3ScoresPlayerDetailsByActiveErrorBody` | `sports_data_io/errors/nba_v3_scores_player_details_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_player_details_by_free_agent

- **Route**: `GET /v3/nba/scores/{format}/FreeAgents`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_player_details_by_free_agent(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[PlayerNbaApi]`
- **Returns (raw)**: `ApiResult[list[PlayerNbaApi], NbaV3ScoresPlayerDetailsByFreeAgentErrorBody]`
- **Error**: `NbaV3ScoresPlayerDetailsByFreeAgentErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerNbaApi` | `sports_data_io/models/player_nba_api.py` |
| `NbaV3ScoresPlayerDetailsByFreeAgentErrorBody` | `sports_data_io/errors/nba_v3_scores_player_details_by_free_agent_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_player_details_by_team

- **Route**: `GET /v3/nba/scores/{format}/Players/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_player_details_by_team(team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team`
- **Params**: `format_` — path `format` · `team` — path
- **Returns (parsed)**: `list[PlayerNbaApi]`
- **Returns (raw)**: `ApiResult[list[PlayerNbaApi], NbaV3ScoresPlayerDetailsByTeamErrorBody]`
- **Error**: `NbaV3ScoresPlayerDetailsByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerNbaApi` | `sports_data_io/models/player_nba_api.py` |
| `NbaV3ScoresPlayerDetailsByTeamErrorBody` | `sports_data_io/errors/nba_v3_scores_player_details_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_player_profiles_by_active

- **Route**: `GET /v3/nba/scores/{format}/PlayersActiveBasic`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_player_profiles_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[PlayerBasicNbaApi]`
- **Returns (raw)**: `ApiResult[list[PlayerBasicNbaApi], NbaV3ScoresPlayerProfilesByActiveErrorBody]`
- **Error**: `NbaV3ScoresPlayerProfilesByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerBasicNbaApi` | `sports_data_io/models/player_basic_nba_api.py` |
| `NbaV3ScoresPlayerProfilesByActiveErrorBody` | `sports_data_io/errors/nba_v3_scores_player_profiles_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_player_profiles_by_free_agent

- **Route**: `GET /v3/nba/scores/{format}/PlayersByFreeAgents`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_player_profiles_by_free_agent(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[PlayerBasicNbaApi]`
- **Returns (raw)**: `ApiResult[list[PlayerBasicNbaApi], NbaV3ScoresPlayerProfilesByFreeAgentErrorBody]`
- **Error**: `NbaV3ScoresPlayerProfilesByFreeAgentErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerBasicNbaApi` | `sports_data_io/models/player_basic_nba_api.py` |
| `NbaV3ScoresPlayerProfilesByFreeAgentErrorBody` | `sports_data_io/errors/nba_v3_scores_player_profiles_by_free_agent_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_players_profiles_by_team

- **Route**: `GET /v3/nba/scores/{format}/PlayersBasic/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_players_profiles_by_team(team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team`
- **Params**: `format_` — path `format` · `team` — path
- **Returns (parsed)**: `list[PlayerBasicNbaApi]`
- **Returns (raw)**: `ApiResult[list[PlayerBasicNbaApi], NbaV3ScoresPlayersProfilesByTeamErrorBody]`
- **Error**: `NbaV3ScoresPlayersProfilesByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerBasicNbaApi` | `sports_data_io/models/player_basic_nba_api.py` |
| `NbaV3ScoresPlayersProfilesByTeamErrorBody` | `sports_data_io/errors/nba_v3_scores_players_profiles_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_referees

- **Route**: `GET /v3/nba/scores/{format}/Referees`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_referees(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[RefereeNbaApi]`
- **Returns (raw)**: `ApiResult[list[RefereeNbaApi], NbaV3ScoresRefereesErrorBody]`
- **Error**: `NbaV3ScoresRefereesErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `RefereeNbaApi` | `sports_data_io/models/referee_nba_api.py` |
| `NbaV3ScoresRefereesErrorBody` | `sports_data_io/errors/nba_v3_scores_referees_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_schedules

- **Route**: `GET /v3/nba/scores/{format}/Games/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_schedules(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[Game]`
- **Returns (raw)**: `ApiResult[list[Game], NbaV3ScoresSchedulesErrorBody]`
- **Error**: `NbaV3ScoresSchedulesErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `Game` | `sports_data_io/models/game.py` |
| `NbaV3ScoresSchedulesErrorBody` | `sports_data_io/errors/nba_v3_scores_schedules_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_schedules_basic

- **Route**: `GET /v3/nba/scores/{format}/SchedulesBasic/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_schedules_basic(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[ScheduleBasicNbaApi]`
- **Returns (raw)**: `ApiResult[list[ScheduleBasicNbaApi], NbaV3ScoresSchedulesBasicErrorBody]`
- **Error**: `NbaV3ScoresSchedulesBasicErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `ScheduleBasicNbaApi` | `sports_data_io/models/schedule_basic_nba_api.py` |
| `NbaV3ScoresSchedulesBasicErrorBody` | `sports_data_io/errors/nba_v3_scores_schedules_basic_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_season_current

- **Route**: `GET /v3/nba/scores/{format}/CurrentSeason`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_season_current(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `Season`
- **Returns (raw)**: `ApiResult[Season, NbaV3ScoresSeasonCurrentErrorBody]`
- **Error**: `NbaV3ScoresSeasonCurrentErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `Season` | `sports_data_io/models/season.py` |
| `NbaV3ScoresSeasonCurrentErrorBody` | `sports_data_io/errors/nba_v3_scores_season_current_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_stadiums

- **Route**: `GET /v3/nba/scores/{format}/Stadiums`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_stadiums(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[StadiumNbaApi]`
- **Returns (raw)**: `ApiResult[list[StadiumNbaApi], NbaV3ScoresStadiumsErrorBody]`
- **Error**: `NbaV3ScoresStadiumsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `StadiumNbaApi` | `sports_data_io/models/stadium_nba_api.py` |
| `NbaV3ScoresStadiumsErrorBody` | `sports_data_io/errors/nba_v3_scores_stadiums_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_standings

- **Route**: `GET /v3/nba/scores/{format}/Standings/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_standings(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[StandingNbaApi]`
- **Returns (raw)**: `ApiResult[list[StandingNbaApi], NbaV3ScoresStandingsErrorBody]`
- **Error**: `NbaV3ScoresStandingsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `StandingNbaApi` | `sports_data_io/models/standing_nba_api.py` |
| `NbaV3ScoresStandingsErrorBody` | `sports_data_io/errors/nba_v3_scores_standings_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_team_game_logs_by_season

- **Route**: `GET /v3/nba/scores/{format}/TeamGameStatsBySeason/{season}/{teamid}/{numberofgames}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_team_game_logs_by_season(season: str, teamid: str, numberofgames: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `teamid`, `numberofgames`
- **Params**: `format_` — path `format` · `season` — path · `teamid` — path · `numberofgames` — path
- **Returns (parsed)**: `list[TeamGameNbaApi]`
- **Returns (raw)**: `ApiResult[list[TeamGameNbaApi], NbaV3ScoresTeamGameLogsBySeasonErrorBody]`
- **Error**: `NbaV3ScoresTeamGameLogsBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamGameNbaApi` | `sports_data_io/models/team_game_nba_api.py` |
| `NbaV3ScoresTeamGameLogsBySeasonErrorBody` | `sports_data_io/errors/nba_v3_scores_team_game_logs_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_team_game_stats_by_date_live_final

- **Route**: `GET /v3/nba/scores/{format}/TeamGameStatsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_team_game_stats_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[TeamGameNbaApi]`
- **Returns (raw)**: `ApiResult[list[TeamGameNbaApi], NbaV3ScoresTeamGameStatsByDateLiveFinalErrorBody]`
- **Error**: `NbaV3ScoresTeamGameStatsByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamGameNbaApi` | `sports_data_io/models/team_game_nba_api.py` |
| `NbaV3ScoresTeamGameStatsByDateLiveFinalErrorBody` | `sports_data_io/errors/nba_v3_scores_team_game_stats_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_team_profiles_all

- **Route**: `GET /v3/nba/scores/{format}/AllTeams`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_team_profiles_all(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[TeamNbaApi]`
- **Returns (raw)**: `ApiResult[list[TeamNbaApi], NbaV3ScoresTeamProfilesAllErrorBody]`
- **Error**: `NbaV3ScoresTeamProfilesAllErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamNbaApi` | `sports_data_io/models/team_nba_api.py` |
| `NbaV3ScoresTeamProfilesAllErrorBody` | `sports_data_io/errors/nba_v3_scores_team_profiles_all_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_team_profiles_by_active

- **Route**: `GET /v3/nba/scores/{format}/teams`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_team_profiles_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[TeamNbaApi]`
- **Returns (raw)**: `ApiResult[list[TeamNbaApi], NbaV3ScoresTeamProfilesByActiveErrorBody]`
- **Error**: `NbaV3ScoresTeamProfilesByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamNbaApi` | `sports_data_io/models/team_nba_api.py` |
| `NbaV3ScoresTeamProfilesByActiveErrorBody` | `sports_data_io/errors/nba_v3_scores_team_profiles_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_team_profiles_by_season

- **Route**: `GET /v3/nba/scores/{format}/teams/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_team_profiles_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[TeamNbaApi]`
- **Returns (raw)**: `ApiResult[list[TeamNbaApi], NbaV3ScoresTeamProfilesBySeasonErrorBody]`
- **Error**: `NbaV3ScoresTeamProfilesBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamNbaApi` | `sports_data_io/models/team_nba_api.py` |
| `NbaV3ScoresTeamProfilesBySeasonErrorBody` | `sports_data_io/errors/nba_v3_scores_team_profiles_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_team_season_stats

- **Route**: `GET /v3/nba/scores/{format}/TeamSeasonStats/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_team_season_stats(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[TeamSeasonNbaApi]`
- **Returns (raw)**: `ApiResult[list[TeamSeasonNbaApi], NbaV3ScoresTeamSeasonStatsErrorBody]`
- **Error**: `NbaV3ScoresTeamSeasonStatsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamSeasonNbaApi` | `sports_data_io/models/team_season_nba_api.py` |
| `NbaV3ScoresTeamSeasonStatsErrorBody` | `sports_data_io/errors/nba_v3_scores_team_season_stats_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.nba_v3_scores.nba_v3_scores_transactions

- **Route**: `GET /v3/nba/scores/{format}/TransactionsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def nba_v3_scores_transactions(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[TransactionNbaApi]`
- **Returns (raw)**: `ApiResult[list[TransactionNbaApi], NbaV3ScoresTransactionsErrorBody]`
- **Error**: `NbaV3ScoresTransactionsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TransactionNbaApi` | `sports_data_io/models/transaction_nba_api.py` |
| `NbaV3ScoresTransactionsErrorBody` | `sports_data_io/errors/nba_v3_scores_transactions_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

