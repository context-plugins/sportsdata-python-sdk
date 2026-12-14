<!-- Generated file — do not edit; regenerated with the SDK. -->

# MlbV3Stats — operations

Accessor: `client.mlb_v3_stats` · Source: `sports_data_io/apis/mlb_v3_stats.py` · 17 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mlb_v3_stats.mlb_v3_stats_batter_vs_pitcher_stats

- **Route**: `GET /v3/mlb/stats/{format}/HitterVsPitcher/{hitterid}/{pitcherid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_batter_vs_pitcher_stats(hitterid: str, pitcherid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `hitterid`, `pitcherid`
- **Params**: `format_` — path `format` · `hitterid` — path · `pitcherid` — path
- **Returns (parsed)**: `list[PlayerSeasonMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonMlbApi], MlbV3StatsBatterVsPitcherStatsErrorBody]`
- **Error**: `MlbV3StatsBatterVsPitcherStatsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonMlbApi` | `sports_data_io/models/player_season_mlb_api.py` |
| `MlbV3StatsBatterVsPitcherStatsErrorBody` | `sports_data_io/errors/mlb_v3_stats_batter_vs_pitcher_stats_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_box_score_final

- **Route**: `GET /v3/mlb/stats/{format}/BoxScoreFinal/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_box_score_final(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `BoxScoreMlbApi`
- **Returns (raw)**: `ApiResult[BoxScoreMlbApi, MlbV3StatsBoxScoreFinalErrorBody]`
- **Error**: `MlbV3StatsBoxScoreFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreMlbApi` | `sports_data_io/models/box_score_mlb_api.py` |
| `MlbV3StatsBoxScoreFinalErrorBody` | `sports_data_io/errors/mlb_v3_stats_box_score_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_box_score_live_final

- **Route**: `GET /v3/mlb/stats/{format}/BoxScore/{gameid}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_box_score_live_final(gameid: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`
- **Params**: `format_` — path `format` · `gameid` — path
- **Returns (parsed)**: `BoxScoreMlbApi`
- **Returns (raw)**: `ApiResult[BoxScoreMlbApi, MlbV3StatsBoxScoreLiveFinalErrorBody]`
- **Error**: `MlbV3StatsBoxScoreLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreMlbApi` | `sports_data_io/models/box_score_mlb_api.py` |
| `MlbV3StatsBoxScoreLiveFinalErrorBody` | `sports_data_io/errors/mlb_v3_stats_box_score_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_box_scores_by_date_final

- **Route**: `GET /v3/mlb/stats/{format}/BoxScoresFinal/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_box_scores_by_date_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[BoxScoreMlbApi]`
- **Returns (raw)**: `ApiResult[list[BoxScoreMlbApi], MlbV3StatsBoxScoresByDateFinalErrorBody]`
- **Error**: `MlbV3StatsBoxScoresByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreMlbApi` | `sports_data_io/models/box_score_mlb_api.py` |
| `MlbV3StatsBoxScoresByDateFinalErrorBody` | `sports_data_io/errors/mlb_v3_stats_box_scores_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_box_scores_by_date_live_final

- **Route**: `GET /v3/mlb/stats/{format}/BoxScores/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_box_scores_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[BoxScoreMlbApi]`
- **Returns (raw)**: `ApiResult[list[BoxScoreMlbApi], MlbV3StatsBoxScoresByDateLiveFinalErrorBody]`
- **Error**: `MlbV3StatsBoxScoresByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreMlbApi` | `sports_data_io/models/box_score_mlb_api.py` |
| `MlbV3StatsBoxScoresByDateLiveFinalErrorBody` | `sports_data_io/errors/mlb_v3_stats_box_scores_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_box_scores_delta_by_date

- **Route**: `GET /v3/mlb/stats/{format}/BoxScoresDelta/{date}/{minutes}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_box_scores_delta_by_date(date: str, minutes: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`, `minutes`
- **Params**: `format_` — path `format` · `date` — path · `minutes` — path
- **Returns (parsed)**: `list[BoxScoreMlbApi]`
- **Returns (raw)**: `ApiResult[list[BoxScoreMlbApi], MlbV3StatsBoxScoresDeltaByDateErrorBody]`
- **Error**: `MlbV3StatsBoxScoresDeltaByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `BoxScoreMlbApi` | `sports_data_io/models/box_score_mlb_api.py` |
| `MlbV3StatsBoxScoresDeltaByDateErrorBody` | `sports_data_io/errors/mlb_v3_stats_box_scores_delta_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_fantasy_points_by_date

- **Route**: `GET /v3/mlb/stats/{format}/FantasyGameStatsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_fantasy_points_by_date(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[FantasyGameMlbApi]`
- **Returns (raw)**: `ApiResult[list[FantasyGameMlbApi], MlbV3StatsFantasyPointsByDateErrorBody]`
- **Error**: `MlbV3StatsFantasyPointsByDateErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `FantasyGameMlbApi` | `sports_data_io/models/fantasy_game_mlb_api.py` |
| `MlbV3StatsFantasyPointsByDateErrorBody` | `sports_data_io/errors/mlb_v3_stats_fantasy_points_by_date_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_player_game_logs_by_season

- **Route**: `GET /v3/mlb/stats/{format}/PlayerGameStatsBySeason/{season}/{playerid}/{numberofgames}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_player_game_logs_by_season(season: str, playerid: str, numberofgames: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `playerid`, `numberofgames`
- **Params**: `format_` — path `format` · `season` — path · `playerid` — path · `numberofgames` — path
- **Returns (parsed)**: `list[PlayerGameMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerGameMlbApi], MlbV3StatsPlayerGameLogsBySeasonErrorBody]`
- **Error**: `MlbV3StatsPlayerGameLogsBySeasonErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameMlbApi` | `sports_data_io/models/player_game_mlb_api.py` |
| `MlbV3StatsPlayerGameLogsBySeasonErrorBody` | `sports_data_io/errors/mlb_v3_stats_player_game_logs_by_season_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_player_game_stats_by_date_final

- **Route**: `GET /v3/mlb/stats/{format}/PlayerGameStatsByDateFinal/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_player_game_stats_by_date_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[PlayerGameMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerGameMlbApi], MlbV3StatsPlayerGameStatsByDateFinalErrorBody]`
- **Error**: `MlbV3StatsPlayerGameStatsByDateFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameMlbApi` | `sports_data_io/models/player_game_mlb_api.py` |
| `MlbV3StatsPlayerGameStatsByDateFinalErrorBody` | `sports_data_io/errors/mlb_v3_stats_player_game_stats_by_date_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_player_game_stats_by_date_live_final

- **Route**: `GET /v3/mlb/stats/{format}/PlayerGameStatsByDate/{date}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_player_game_stats_by_date_live_final(date: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `format_` — path `format` · `date` — path
- **Returns (parsed)**: `list[PlayerGameMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerGameMlbApi], MlbV3StatsPlayerGameStatsByDateLiveFinalErrorBody]`
- **Error**: `MlbV3StatsPlayerGameStatsByDateLiveFinalErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerGameMlbApi` | `sports_data_io/models/player_game_mlb_api.py` |
| `MlbV3StatsPlayerGameStatsByDateLiveFinalErrorBody` | `sports_data_io/errors/mlb_v3_stats_player_game_stats_by_date_live_final_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_player_season_split_stats

- **Route**: `GET /v3/mlb/stats/{format}/PlayerSeasonSplitStats/{season}/{split}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_player_season_split_stats(season: str, *, format_: FormatOrStr = Format.JSON, split: SplitOrStr = Split.L, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path · `split` — path
- **Returns (parsed)**: `list[PlayerSeasonMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonMlbApi], MlbV3StatsPlayerSeasonSplitStatsErrorBody]`
- **Error**: `MlbV3StatsPlayerSeasonSplitStatsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `SplitOrStr` | `sports_data_io/models/enums/split.py` |
| `PlayerSeasonMlbApi` | `sports_data_io/models/player_season_mlb_api.py` |
| `MlbV3StatsPlayerSeasonSplitStatsErrorBody` | `sports_data_io/errors/mlb_v3_stats_player_season_split_stats_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_player_season_stats

- **Route**: `GET /v3/mlb/stats/{format}/PlayerSeasonStats/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_player_season_stats(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[PlayerSeasonMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonMlbApi], MlbV3StatsPlayerSeasonStatsErrorBody]`
- **Error**: `MlbV3StatsPlayerSeasonStatsErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonMlbApi` | `sports_data_io/models/player_season_mlb_api.py` |
| `MlbV3StatsPlayerSeasonStatsErrorBody` | `sports_data_io/errors/mlb_v3_stats_player_season_stats_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_player_season_stats_by_away

- **Route**: `GET /v3/mlb/stats/{format}/PlayerSeasonAwayStats/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_player_season_stats_by_away(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[PlayerSeasonMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonMlbApi], MlbV3StatsPlayerSeasonStatsByAwayErrorBody]`
- **Error**: `MlbV3StatsPlayerSeasonStatsByAwayErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonMlbApi` | `sports_data_io/models/player_season_mlb_api.py` |
| `MlbV3StatsPlayerSeasonStatsByAwayErrorBody` | `sports_data_io/errors/mlb_v3_stats_player_season_stats_by_away_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_player_season_stats_by_home

- **Route**: `GET /v3/mlb/stats/{format}/PlayerSeasonHomeStats/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_player_season_stats_by_home(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[PlayerSeasonMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonMlbApi], MlbV3StatsPlayerSeasonStatsByHomeErrorBody]`
- **Error**: `MlbV3StatsPlayerSeasonStatsByHomeErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonMlbApi` | `sports_data_io/models/player_season_mlb_api.py` |
| `MlbV3StatsPlayerSeasonStatsByHomeErrorBody` | `sports_data_io/errors/mlb_v3_stats_player_season_stats_by_home_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_player_season_stats_by_team

- **Route**: `GET /v3/mlb/stats/{format}/PlayerSeasonStatsByTeam/{season}/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_player_season_stats_by_team(season: str, team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`, `team`
- **Params**: `format_` — path `format` · `season` — path · `team` — path
- **Returns (parsed)**: `list[PlayerSeasonMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonMlbApi], MlbV3StatsPlayerSeasonStatsByTeamErrorBody]`
- **Error**: `MlbV3StatsPlayerSeasonStatsByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonMlbApi` | `sports_data_io/models/player_season_mlb_api.py` |
| `MlbV3StatsPlayerSeasonStatsByTeamErrorBody` | `sports_data_io/errors/mlb_v3_stats_player_season_stats_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_player_season_stats_split_by_team

- **Route**: `GET /v3/mlb/stats/{format}/PlayerSeasonStatsSplitByTeam/{season}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_player_season_stats_split_by_team(season: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `season`
- **Params**: `format_` — path `format` · `season` — path
- **Returns (parsed)**: `list[PlayerSeasonMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonMlbApi], MlbV3StatsPlayerSeasonStatsSplitByTeamErrorBody]`
- **Error**: `MlbV3StatsPlayerSeasonStatsSplitByTeamErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonMlbApi` | `sports_data_io/models/player_season_mlb_api.py` |
| `MlbV3StatsPlayerSeasonStatsSplitByTeamErrorBody` | `sports_data_io/errors/mlb_v3_stats_player_season_stats_split_by_team_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

### client.mlb_v3_stats.mlb_v3_stats_team_hitting_vs_starting_pitcher

- **Route**: `GET /v3/mlb/stats/{format}/TeamHittersVsPitcher/{gameid}/{team}`
- **Auth**: `api_key_header` OR `api_key_query`
- **Signature**: `def mlb_v3_stats_team_hitting_vs_starting_pitcher(gameid: str, team: str, *, format_: FormatOrStr = Format.JSON, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gameid`, `team`
- **Params**: `format_` — path `format` · `gameid` — path · `team` — path
- **Returns (parsed)**: `list[PlayerSeasonMlbApi]`
- **Returns (raw)**: `ApiResult[list[PlayerSeasonMlbApi], MlbV3StatsTeamHittingVsStartingPitcherErrorBody]`
- **Error**: `MlbV3StatsTeamHittingVsStartingPitcherErrorBody` — **Case A (typed)**
- **Error arms**: `Unauthorized` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `sports_data_io/models/enums/format.py` |
| `PlayerSeasonMlbApi` | `sports_data_io/models/player_season_mlb_api.py` |
| `MlbV3StatsTeamHittingVsStartingPitcherErrorBody` | `sports_data_io/errors/mlb_v3_stats_team_hitting_vs_starting_pitcher_error.py` |
| `Unauthorized` | `sports_data_io/models/unauthorized.py` |

