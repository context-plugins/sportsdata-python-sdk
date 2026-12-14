from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game import Game, GameDict
from .game_matchup_trends import GameMatchupTrends, GameMatchupTrendsDict
from .team_game_trends_nba_api import TeamGameTrendsNbaApi, TeamGameTrendsNbaApiDict
from .team_trends_nba_api import TeamTrendsNbaApi, TeamTrendsNbaApiDict


class MatchupTrendsNbaApi(SdkBaseModel):
    upcoming_game: Optional[GameMatchupTrends] = Field(default=UNSET, alias="UpcomingGame")
    """Next scheduled game for the team with a specified opposing team"""

    team_trends: Optional[list[TeamTrendsNbaApi]] = Field(default=UNSET, alias="TeamTrends")
    """The collection of team trends between each team"""

    team_matchup_trends: Optional[list[TeamGameTrendsNbaApi]] = Field(default=UNSET, alias="TeamMatchupTrends")
    """The collection of team game trends against opponent"""

    opponent_matchup_trends: Optional[list[TeamGameTrendsNbaApi]] = Field(default=UNSET, alias="OpponentMatchupTrends")
    """The collection of opponent game trends against team"""

    previous_games: Optional[list[Game]] = Field(default=UNSET, alias="PreviousGames")
    """The collection of last 10 game scores between each team"""


class MatchupTrendsNbaApiDict(TypedDict):
    upcoming_game: NotRequired[GameMatchupTrendsDict]
    team_trends: NotRequired[list[TeamTrendsNbaApiDict]]
    team_matchup_trends: NotRequired[list[TeamGameTrendsNbaApiDict]]
    opponent_matchup_trends: NotRequired[list[TeamGameTrendsNbaApiDict]]
    previous_games: NotRequired[list[GameDict]]
