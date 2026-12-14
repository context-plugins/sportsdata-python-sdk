from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_matchup_trends_nhl_api import GameMatchupTrendsNhlApi, GameMatchupTrendsNhlApiDict
from .game_nhl_api import GameNhlApi, GameNhlApiDict
from .team_game_trends_nhl_api import TeamGameTrendsNhlApi, TeamGameTrendsNhlApiDict
from .team_trends_nhl_api import TeamTrendsNhlApi, TeamTrendsNhlApiDict


class MatchupTrendsNhlApi(SdkBaseModel):
    upcoming_game: Optional[GameMatchupTrendsNhlApi] = Field(default=UNSET, alias="UpcomingGame")
    """Upcoming game between the team and the opponent"""

    team_trends: Optional[list[TeamTrendsNhlApi]] = Field(default=UNSET, alias="TeamTrends")
    """The collection of team trends between each team"""

    team_matchup_trends: Optional[list[TeamGameTrendsNhlApi]] = Field(default=UNSET, alias="TeamMatchupTrends")
    """The collection of team game trends against opponent"""

    opponent_matchup_trends: Optional[list[TeamGameTrendsNhlApi]] = Field(default=UNSET, alias="OpponentMatchupTrends")
    """The collection of opponent game trends against a specific team"""

    previous_games: Optional[list[GameNhlApi]] = Field(default=UNSET, alias="PreviousGames")
    """The collection of last 10 game scores between each team"""


class MatchupTrendsNhlApiDict(TypedDict):
    upcoming_game: NotRequired[GameMatchupTrendsNhlApiDict]
    team_trends: NotRequired[list[TeamTrendsNhlApiDict]]
    team_matchup_trends: NotRequired[list[TeamGameTrendsNhlApiDict]]
    opponent_matchup_trends: NotRequired[list[TeamGameTrendsNhlApiDict]]
    previous_games: NotRequired[list[GameNhlApiDict]]
