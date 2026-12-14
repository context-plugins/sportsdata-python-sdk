<!-- Generated file — do not edit; regenerated with the SDK. -->

# SoccerV4Stats — operations

Accessor: `client.soccer_v4_stats` · Source: `sports_data_io/apis/soccer_v4_stats.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.soccer_v4_stats.soccer_v4_stats_box_score_final

- **Route**: `GET /v4/soccer/stats/{format}/BoxScoreFinal/{competition}/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def soccer_v4_stats_box_score_final(competition: str, gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `competition`, `gameid`
- **Params**: `format_` — path `format` · `competition` — path · `gameid` — path
- **Returns (parsed)**: `list[BoxScoreSoccerApi]`
- **Returns (raw)**: `ApiResult[list[BoxScoreSoccerApi], SoccerV4StatsBoxScoreFinalErrorBody]`
- **Error**: `SoccerV4StatsBoxScoreFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreSoccerApi` | `sports_data_io/models/box_score_soccer_api.py` |
| `SoccerV4StatsBoxScoreFinalErrorBody` | `sports_data_io/errors/soccer_v4_stats_box_score_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.soccer_v4_stats.soccer_v4_stats_box_score_live_final

- **Route**: `GET /v4/soccer/stats/{format}/BoxScore/{competition}/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def soccer_v4_stats_box_score_live_final(competition: str, gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `competition`, `gameid`
- **Params**: `format_` — path `format` · `competition` — path · `gameid` — path
- **Returns (parsed)**: `list[BoxScoreSoccerApi]`
- **Returns (raw)**: `ApiResult[list[BoxScoreSoccerApi], SoccerV4StatsBoxScoreLiveFinalErrorBody]`
- **Error**: `SoccerV4StatsBoxScoreLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreSoccerApi` | `sports_data_io/models/box_score_soccer_api.py` |
| `SoccerV4StatsBoxScoreLiveFinalErrorBody` | `sports_data_io/errors/soccer_v4_stats_box_score_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.soccer_v4_stats.soccer_v4_stats_box_scores_by_date_final

- **Route**: `GET /v4/soccer/stats/{format}/BoxScoresFinal/{competition}/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def soccer_v4_stats_box_scores_by_date_final(competition: str, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `competition`, `date`
- **Params**: `format_` — path `format` · `competition` — path · `date` — path
- **Returns (parsed)**: `list[BoxScoreSoccerApi]`
- **Returns (raw)**: `ApiResult[list[BoxScoreSoccerApi], SoccerV4StatsBoxScoresByDateFinalErrorBody]`
- **Error**: `SoccerV4StatsBoxScoresByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreSoccerApi` | `sports_data_io/models/box_score_soccer_api.py` |
| `SoccerV4StatsBoxScoresByDateFinalErrorBody` | `sports_data_io/errors/soccer_v4_stats_box_scores_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.soccer_v4_stats.soccer_v4_stats_box_scores_by_date_live_final

- **Route**: `GET /v4/soccer/stats/{format}/BoxScoresByDate/{competition}/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def soccer_v4_stats_box_scores_by_date_live_final(competition: str, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `competition`, `date`
- **Params**: `format_` — path `format` · `competition` — path · `date` — path
- **Returns (parsed)**: `list[BoxScoreSoccerApi]`
- **Returns (raw)**: `ApiResult[list[BoxScoreSoccerApi], SoccerV4StatsBoxScoresByDateLiveFinalErrorBody]`
- **Error**: `SoccerV4StatsBoxScoresByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreSoccerApi` | `sports_data_io/models/box_score_soccer_api.py` |
| `SoccerV4StatsBoxScoresByDateLiveFinalErrorBody` | `sports_data_io/errors/soccer_v4_stats_box_scores_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.soccer_v4_stats.soccer_v4_stats_box_scores_delta_by_date

- **Route**: `GET /v4/soccer/stats/{format}/BoxScoresDeltaByDate/{competition}/{date}/{minutes}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def soccer_v4_stats_box_scores_delta_by_date(competition: str, date: str, minutes: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `competition`, `date`, `minutes`
- **Params**: `format_` — path `format` · `competition` — path · `date` — path · `minutes` — path
- **Returns (parsed)**: `list[BoxScoreSoccerApi]`
- **Returns (raw)**: `ApiResult[list[BoxScoreSoccerApi], SoccerV4StatsBoxScoresDeltaByDateErrorBody]`
- **Error**: `SoccerV4StatsBoxScoresDeltaByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreSoccerApi` | `sports_data_io/models/box_score_soccer_api.py` |
| `SoccerV4StatsBoxScoresDeltaByDateErrorBody` | `sports_data_io/errors/soccer_v4_stats_box_scores_delta_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.soccer_v4_stats.soccer_v4_stats_fantasy_points_by_date

- **Route**: `GET /v4/soccer/stats/{format}/FantasyGameStatsByDate/{competition}/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def soccer_v4_stats_fantasy_points_by_date(competition: str, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `competition`, `date`
- **Params**: `format_` — path `format` · `competition` — path · `date` — path
- **Returns (parsed)**: `list[FantasyGameSoccerApi]`
- **Returns (raw)**: `ApiResult[list[FantasyGameSoccerApi], SoccerV4StatsFantasyPointsByDateErrorBody]`
- **Error**: `SoccerV4StatsFantasyPointsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `FantasyGameSoccerApi` | `sports_data_io/models/fantasy_game_soccer_api.py` |
| `SoccerV4StatsFantasyPointsByDateErrorBody` | `sports_data_io/errors/soccer_v4_stats_fantasy_points_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.soccer_v4_stats.soccer_v4_stats_lineups_by_date

- **Route**: `GET /v4/soccer/stats/{format}/LineupsByDate/{competition}/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def soccer_v4_stats_lineups_by_date(competition: str, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `competition`, `date`
- **Params**: `format_` — path `format` · `competition` — path · `date` — path
- **Returns (parsed)**: `list[PlayerGameBasic]`
- **Returns (raw)**: `ApiResult[list[PlayerGameBasic], SoccerV4StatsLineupsByDateErrorBody]`
- **Error**: `SoccerV4StatsLineupsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameBasic` | `sports_data_io/models/player_game_basic.py` |
| `SoccerV4StatsLineupsByDateErrorBody` | `sports_data_io/errors/soccer_v4_stats_lineups_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.soccer_v4_stats.soccer_v4_stats_player_game_stats_by_date_final

- **Route**: `GET /v4/soccer/stats/{format}/PlayerGameStatsByDateFinal/{competition}/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def soccer_v4_stats_player_game_stats_by_date_final(competition: str, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `competition`, `date`
- **Params**: `format_` — path `format` · `competition` — path · `date` — path
- **Returns (parsed)**: `list[PlayerGameSoccerApi]`
- **Returns (raw)**: `ApiResult[list[PlayerGameSoccerApi], SoccerV4StatsPlayerGameStatsByDateFinalErrorBody]`
- **Error**: `SoccerV4StatsPlayerGameStatsByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameSoccerApi` | `sports_data_io/models/player_game_soccer_api.py` |
| `SoccerV4StatsPlayerGameStatsByDateFinalErrorBody` | `sports_data_io/errors/soccer_v4_stats_player_game_stats_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.soccer_v4_stats.soccer_v4_stats_player_game_stats_by_date_live_final

- **Route**: `GET /v4/soccer/stats/{format}/PlayerGameStatsByDate/{competition}/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def soccer_v4_stats_player_game_stats_by_date_live_final(competition: str, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `competition`, `date`
- **Params**: `format_` — path `format` · `competition` — path · `date` — path
- **Returns (parsed)**: `list[PlayerGameSoccerApi]`
- **Returns (raw)**: `ApiResult[list[PlayerGameSoccerApi], SoccerV4StatsPlayerGameStatsByDateLiveFinalErrorBody]`
- **Error**: `SoccerV4StatsPlayerGameStatsByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameSoccerApi` | `sports_data_io/models/player_game_soccer_api.py` |
| `SoccerV4StatsPlayerGameStatsByDateLiveFinalErrorBody` | `sports_data_io/errors/soccer_v4_stats_player_game_stats_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.soccer_v4_stats.soccer_v4_stats_player_season_stats

- **Route**: `GET /v4/soccer/stats/{format}/PlayerSeasonStats/{competition}/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def soccer_v4_stats_player_season_stats(competition: str, season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `competition`, `season`
- **Params**: `format_` — path `format` · `competition` — path · `season` — path
- **Returns (parsed)**: `list[Round]`
- **Returns (raw)**: `ApiResult[list[Round], SoccerV4StatsPlayerSeasonStatsErrorBody]`
- **Error**: `SoccerV4StatsPlayerSeasonStatsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `Round` | `sports_data_io/models/round.py` |
| `SoccerV4StatsPlayerSeasonStatsErrorBody` | `sports_data_io/errors/soccer_v4_stats_player_season_stats_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.soccer_v4_stats.soccer_v4_stats_team_game_stats_by_date_final

- **Route**: `GET /v4/soccer/stats/{format}/TeamGameStatsByDateFinal/{competition}/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def soccer_v4_stats_team_game_stats_by_date_final(competition: str, date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `competition`, `date`
- **Params**: `format_` — path `format` · `competition` — path · `date` — path
- **Returns (parsed)**: `list[TeamGameSoccerApi]`
- **Returns (raw)**: `ApiResult[list[TeamGameSoccerApi], SoccerV4StatsTeamGameStatsByDateFinalErrorBody]`
- **Error**: `SoccerV4StatsTeamGameStatsByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `TeamGameSoccerApi` | `sports_data_io/models/team_game_soccer_api.py` |
| `SoccerV4StatsTeamGameStatsByDateFinalErrorBody` | `sports_data_io/errors/soccer_v4_stats_team_game_stats_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

