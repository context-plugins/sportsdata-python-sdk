<!-- Generated file — do not edit; regenerated with the SDK. -->

# MlbV3Scores — operations

Accessor: `client.mlb_v3_scores` · Source: `sports_data_io/apis/mlb_v3_scores.py` · 26 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mlb_v3_scores.mlb_v3_scores_are_games_in_progress

- **Route**: `GET /v3/mlb/scores/{format}/AreAnyGamesInProgress`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_are_games_in_progress(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `bool`
- **Returns (raw)**: `ApiResult[bool, MlbV3ScoresAreGamesInProgressErrorBody]`
- **Error**: `MlbV3ScoresAreGamesInProgressErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `MlbV3ScoresAreGamesInProgressErrorBody` | `sports_data_io/errors/mlb_v3_scores_are_games_in_progress_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_games_by_date_final

- **Route**: `GET /v3/mlb/scores/{format}/GamesByDateFinal/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_games_by_date_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameMlbApi], MlbV3ScoresGamesByDateFinalErrorBody]`
- **Error**: `MlbV3ScoresGamesByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameMlbApi` | `sports_data_io/models/game_mlb_api.py` |
| `MlbV3ScoresGamesByDateFinalErrorBody` | `sports_data_io/errors/mlb_v3_scores_games_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_games_by_date_live_final

- **Route**: `GET /v3/mlb/scores/{format}/GamesByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_games_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[GameMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameMlbApi], MlbV3ScoresGamesByDateLiveFinalErrorBody]`
- **Error**: `MlbV3ScoresGamesByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameMlbApi` | `sports_data_io/models/game_mlb_api.py` |
| `MlbV3ScoresGamesByDateLiveFinalErrorBody` | `sports_data_io/errors/mlb_v3_scores_games_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_games_basic_by_date_final

- **Route**: `GET /v3/mlb/scores/{format}/ScoresBasicFinal/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_games_basic_by_date_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[ScoreBasicMlbApi]`
- **Returns (raw)**: `ApiResult[list[ScoreBasicMlbApi], MlbV3ScoresGamesBasicByDateFinalErrorBody]`
- **Error**: `MlbV3ScoresGamesBasicByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `ScoreBasicMlbApi` | `sports_data_io/models/score_basic_mlb_api.py` |
| `MlbV3ScoresGamesBasicByDateFinalErrorBody` | `sports_data_io/errors/mlb_v3_scores_games_basic_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_games_basic_by_date_live_final

- **Route**: `GET /v3/mlb/scores/{format}/ScoresBasic/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_games_basic_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[ScoreBasicMlbApi]`
- **Returns (raw)**: `ApiResult[list[ScoreBasicMlbApi], MlbV3ScoresGamesBasicByDateLiveFinalErrorBody]`
- **Error**: `MlbV3ScoresGamesBasicByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `ScoreBasicMlbApi` | `sports_data_io/models/score_basic_mlb_api.py` |
| `MlbV3ScoresGamesBasicByDateLiveFinalErrorBody` | `sports_data_io/errors/mlb_v3_scores_games_basic_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_news

- **Route**: `GET /v3/mlb/scores/{format}/News`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_news(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[NewsMlbApi]`
- **Returns (raw)**: `ApiResult[list[NewsMlbApi], MlbV3ScoresNewsErrorBody]`
- **Error**: `MlbV3ScoresNewsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `NewsMlbApi` | `sports_data_io/models/news_mlb_api.py` |
| `MlbV3ScoresNewsErrorBody` | `sports_data_io/errors/mlb_v3_scores_news_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_news_by_date

- **Route**: `GET /v3/mlb/scores/{format}/NewsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_news_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[NewsMlbApi]`
- **Returns (raw)**: `ApiResult[list[NewsMlbApi], MlbV3ScoresNewsByDateErrorBody]`
- **Error**: `MlbV3ScoresNewsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `NewsMlbApi` | `sports_data_io/models/news_mlb_api.py` |
| `MlbV3ScoresNewsByDateErrorBody` | `sports_data_io/errors/mlb_v3_scores_news_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_player_details_by_active

- **Route**: `GET /v3/mlb/scores/{format}/Players`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_player_details_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[PlayerMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerMlbApi], MlbV3ScoresPlayerDetailsByActiveErrorBody]`
- **Error**: `MlbV3ScoresPlayerDetailsByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerMlbApi` | `sports_data_io/models/player_mlb_api.py` |
| `MlbV3ScoresPlayerDetailsByActiveErrorBody` | `sports_data_io/errors/mlb_v3_scores_player_details_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_player_details_by_free_agents

- **Route**: `GET /v3/mlb/scores/{format}/FreeAgents`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_player_details_by_free_agents(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[PlayerMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerMlbApi], MlbV3ScoresPlayerDetailsByFreeAgentsErrorBody]`
- **Error**: `MlbV3ScoresPlayerDetailsByFreeAgentsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerMlbApi` | `sports_data_io/models/player_mlb_api.py` |
| `MlbV3ScoresPlayerDetailsByFreeAgentsErrorBody` | `sports_data_io/errors/mlb_v3_scores_player_details_by_free_agents_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_player_profiles_by_active

- **Route**: `GET /v3/mlb/scores/{format}/PlayersByActive`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_player_profiles_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[PlayerBasicMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerBasicMlbApi], MlbV3ScoresPlayerProfilesByActiveErrorBody]`
- **Error**: `MlbV3ScoresPlayerProfilesByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerBasicMlbApi` | `sports_data_io/models/player_basic_mlb_api.py` |
| `MlbV3ScoresPlayerProfilesByActiveErrorBody` | `sports_data_io/errors/mlb_v3_scores_player_profiles_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_player_profiles_by_free_agents

- **Route**: `GET /v3/mlb/scores/{format}/PlayersByFreeAgents`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_player_profiles_by_free_agents(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[PlayerBasicMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerBasicMlbApi], MlbV3ScoresPlayerProfilesByFreeAgentsErrorBody]`
- **Error**: `MlbV3ScoresPlayerProfilesByFreeAgentsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerBasicMlbApi` | `sports_data_io/models/player_basic_mlb_api.py` |
| `MlbV3ScoresPlayerProfilesByFreeAgentsErrorBody` | `sports_data_io/errors/mlb_v3_scores_player_profiles_by_free_agents_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_player_profiles_by_team

- **Route**: `GET /v3/mlb/scores/{format}/PlayersBasic/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_player_profiles_by_team(team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team`
- **Params**: `format_` — path `format` · `team` — path
- **Returns (parsed)**: `list[PlayerBasicMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerBasicMlbApi], MlbV3ScoresPlayerProfilesByTeamErrorBody]`
- **Error**: `MlbV3ScoresPlayerProfilesByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerBasicMlbApi` | `sports_data_io/models/player_basic_mlb_api.py` |
| `MlbV3ScoresPlayerProfilesByTeamErrorBody` | `sports_data_io/errors/mlb_v3_scores_player_profiles_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_players_details_by_team

- **Route**: `GET /v3/mlb/scores/{format}/Players/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_players_details_by_team(team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team`
- **Params**: `format_` — path `format` · `team` — path
- **Returns (parsed)**: `list[PlayerMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerMlbApi], MlbV3ScoresPlayersDetailsByTeamErrorBody]`
- **Error**: `MlbV3ScoresPlayersDetailsByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerMlbApi` | `sports_data_io/models/player_mlb_api.py` |
| `MlbV3ScoresPlayersDetailsByTeamErrorBody` | `sports_data_io/errors/mlb_v3_scores_players_details_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_schedules

- **Route**: `GET /v3/mlb/scores/{format}/Games/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_schedules(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[GameMlbApi]`
- **Returns (raw)**: `ApiResult[list[GameMlbApi], MlbV3ScoresSchedulesErrorBody]`
- **Error**: `MlbV3ScoresSchedulesErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `GameMlbApi` | `sports_data_io/models/game_mlb_api.py` |
| `MlbV3ScoresSchedulesErrorBody` | `sports_data_io/errors/mlb_v3_scores_schedules_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_schedules_basic

- **Route**: `GET /v3/mlb/scores/{format}/SchedulesBasic/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_schedules_basic(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[ScheduleBasicMlbApi]`
- **Returns (raw)**: `ApiResult[list[ScheduleBasicMlbApi], MlbV3ScoresSchedulesBasicErrorBody]`
- **Error**: `MlbV3ScoresSchedulesBasicErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `ScheduleBasicMlbApi` | `sports_data_io/models/schedule_basic_mlb_api.py` |
| `MlbV3ScoresSchedulesBasicErrorBody` | `sports_data_io/errors/mlb_v3_scores_schedules_basic_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_season_current

- **Route**: `GET /v3/mlb/scores/{format}/CurrentSeason`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_season_current(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `SeasonMlbApi`
- **Returns (raw)**: `ApiResult[SeasonMlbApi, MlbV3ScoresSeasonCurrentErrorBody]`
- **Error**: `MlbV3ScoresSeasonCurrentErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `SeasonMlbApi` | `sports_data_io/models/season_mlb_api.py` |
| `MlbV3ScoresSeasonCurrentErrorBody` | `sports_data_io/errors/mlb_v3_scores_season_current_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_stadiums

- **Route**: `GET /v3/mlb/scores/{format}/Stadiums`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_stadiums(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[StadiumMlbApi]`
- **Returns (raw)**: `ApiResult[list[StadiumMlbApi], MlbV3ScoresStadiumsErrorBody]`
- **Error**: `MlbV3ScoresStadiumsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `StadiumMlbApi` | `sports_data_io/models/stadium_mlb_api.py` |
| `MlbV3ScoresStadiumsErrorBody` | `sports_data_io/errors/mlb_v3_scores_stadiums_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_standings

- **Route**: `GET /v3/mlb/scores/{format}/Standings/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_standings(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[StandingMlbApi]`
- **Returns (raw)**: `ApiResult[list[StandingMlbApi], MlbV3ScoresStandingsErrorBody]`
- **Error**: `MlbV3ScoresStandingsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `StandingMlbApi` | `sports_data_io/models/standing_mlb_api.py` |
| `MlbV3ScoresStandingsErrorBody` | `sports_data_io/errors/mlb_v3_scores_standings_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_team_game_logs_by_season

- **Route**: `GET /v3/mlb/scores/{format}/TeamGameStatsBySeason/{season}/{teamid}/{numberofgames}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_team_game_logs_by_season(season: str, teamid: str, numberofgames: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `teamid`, `numberofgames`
- **Params**: `format_` — path `format` · `season` — path · `teamid` — path · `numberofgames` — path
- **Returns (parsed)**: `list[TeamGameMlbApi]`
- **Returns (raw)**: `ApiResult[list[TeamGameMlbApi], MlbV3ScoresTeamGameLogsBySeasonErrorBody]`
- **Error**: `MlbV3ScoresTeamGameLogsBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamGameMlbApi` | `sports_data_io/models/team_game_mlb_api.py` |
| `MlbV3ScoresTeamGameLogsBySeasonErrorBody` | `sports_data_io/errors/mlb_v3_scores_team_game_logs_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_team_game_stats_by_date_final

- **Route**: `GET /v3/mlb/scores/{format}/TeamGameStatsByDateFinal/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_team_game_stats_by_date_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[TeamGameMlbApi]`
- **Returns (raw)**: `ApiResult[list[TeamGameMlbApi], MlbV3ScoresTeamGameStatsByDateFinalErrorBody]`
- **Error**: `MlbV3ScoresTeamGameStatsByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamGameMlbApi` | `sports_data_io/models/team_game_mlb_api.py` |
| `MlbV3ScoresTeamGameStatsByDateFinalErrorBody` | `sports_data_io/errors/mlb_v3_scores_team_game_stats_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_team_game_stats_by_date_live_final

- **Route**: `GET /v3/mlb/scores/{format}/TeamGameStatsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_team_game_stats_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[TeamGameMlbApi]`
- **Returns (raw)**: `ApiResult[list[TeamGameMlbApi], MlbV3ScoresTeamGameStatsByDateLiveFinalErrorBody]`
- **Error**: `MlbV3ScoresTeamGameStatsByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamGameMlbApi` | `sports_data_io/models/team_game_mlb_api.py` |
| `MlbV3ScoresTeamGameStatsByDateLiveFinalErrorBody` | `sports_data_io/errors/mlb_v3_scores_team_game_stats_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_team_profiles_all

- **Route**: `GET /v3/mlb/scores/{format}/AllTeams`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_team_profiles_all(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[TeamMlbApi]`
- **Returns (raw)**: `ApiResult[list[TeamMlbApi], MlbV3ScoresTeamProfilesAllErrorBody]`
- **Error**: `MlbV3ScoresTeamProfilesAllErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamMlbApi` | `sports_data_io/models/team_mlb_api.py` |
| `MlbV3ScoresTeamProfilesAllErrorBody` | `sports_data_io/errors/mlb_v3_scores_team_profiles_all_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_team_profiles_by_active

- **Route**: `GET /v3/mlb/scores/{format}/teams`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_team_profiles_by_active(*, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — path `format`
- **Returns (parsed)**: `list[TeamMlbApi]`
- **Returns (raw)**: `ApiResult[list[TeamMlbApi], MlbV3ScoresTeamProfilesByActiveErrorBody]`
- **Error**: `MlbV3ScoresTeamProfilesByActiveErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamMlbApi` | `sports_data_io/models/team_mlb_api.py` |
| `MlbV3ScoresTeamProfilesByActiveErrorBody` | `sports_data_io/errors/mlb_v3_scores_team_profiles_by_active_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_team_profiles_by_season

- **Route**: `GET /v3/mlb/scores/{format}/teams/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_team_profiles_by_season(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[TeamMlbApi]`
- **Returns (raw)**: `ApiResult[list[TeamMlbApi], MlbV3ScoresTeamProfilesBySeasonErrorBody]`
- **Error**: `MlbV3ScoresTeamProfilesBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamMlbApi` | `sports_data_io/models/team_mlb_api.py` |
| `MlbV3ScoresTeamProfilesBySeasonErrorBody` | `sports_data_io/errors/mlb_v3_scores_team_profiles_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_team_season_stats

- **Route**: `GET /v3/mlb/scores/{format}/TeamSeasonStats/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_team_season_stats(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[TeamSeasonMlbApi]`
- **Returns (raw)**: `ApiResult[list[TeamSeasonMlbApi], MlbV3ScoresTeamSeasonStatsErrorBody]`
- **Error**: `MlbV3ScoresTeamSeasonStatsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamSeasonMlbApi` | `sports_data_io/models/team_season_mlb_api.py` |
| `MlbV3ScoresTeamSeasonStatsErrorBody` | `sports_data_io/errors/mlb_v3_scores_team_season_stats_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_scores.mlb_v3_scores_transactions

- **Route**: `GET /v3/mlb/scores/{format}/TransactionsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_scores_transactions(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[TransactionMlbApi]`
- **Returns (raw)**: `ApiResult[list[TransactionMlbApi], MlbV3ScoresTransactionsErrorBody]`
- **Error**: `MlbV3ScoresTransactionsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TransactionMlbApi` | `sports_data_io/models/transaction_mlb_api.py` |
| `MlbV3ScoresTransactionsErrorBody` | `sports_data_io/errors/mlb_v3_scores_transactions_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

