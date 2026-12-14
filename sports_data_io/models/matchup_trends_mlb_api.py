from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_matchup_trends_mlb_api import GameMatchupTrendsMlbApi, GameMatchupTrendsMlbApiDict
from .game_mlb_api import GameMlbApi, GameMlbApiDict
from .team_game_trends_mlb_api import TeamGameTrendsMlbApi, TeamGameTrendsMlbApiDict
from .team_trends_mlb_api import TeamTrendsMlbApi, TeamTrendsMlbApiDict


class MatchupTrendsMlbApi(SdkBaseModel):
    upcoming_game: Optional[GameMatchupTrendsMlbApi] = Field(default=UNSET, alias="UpcomingGame")
    """Next scheduled game for the team with a specified opposing team"""

    team_trends: Optional[list[TeamTrendsMlbApi]] = Field(default=UNSET, alias="TeamTrends")
    """The collection of team trends between each team"""

    team_matchup_trends: Optional[list[TeamGameTrendsMlbApi]] = Field(default=UNSET, alias="TeamMatchupTrends")
    """The collection of team game trends against opponent"""

    opponent_matchup_trends: Optional[list[TeamGameTrendsMlbApi]] = Field(default=UNSET, alias="OpponentMatchupTrends")
    """The collection of opponent game trends against the team"""

    previous_games: Optional[list[GameMlbApi]] = Field(default=UNSET, alias="PreviousGames")
    """The collection of last 10 game scores between each team"""


class MatchupTrendsMlbApiDict(TypedDict):
    upcoming_game: NotRequired[GameMatchupTrendsMlbApiDict]
    team_trends: NotRequired[list[TeamTrendsMlbApiDict]]
    team_matchup_trends: NotRequired[list[TeamGameTrendsMlbApiDict]]
    opponent_matchup_trends: NotRequired[list[TeamGameTrendsMlbApiDict]]
    previous_games: NotRequired[list[GameMlbApiDict]]
