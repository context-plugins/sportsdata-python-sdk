from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_cbb_api import GameCbbApi, GameCbbApiDict
from .game_matchup_trends_cbb_api import GameMatchupTrendsCbbApi, GameMatchupTrendsCbbApiDict
from .team_game_trends_cbb_api import TeamGameTrendsCbbApi, TeamGameTrendsCbbApiDict
from .team_trends_cbb_api import TeamTrendsCbbApi, TeamTrendsCbbApiDict


class MatchupTrendsCbbApi(SdkBaseModel):
    upcoming_game: Optional[GameMatchupTrendsCbbApi] = Field(default=UNSET, alias="UpcomingGame")
    """Next scheduled game for the team with a specified opposing team"""

    team_trends: Optional[list[TeamTrendsCbbApi]] = Field(default=UNSET, alias="TeamTrends")
    """The collection of team trends between each team"""

    team_matchup_trends: Optional[list[TeamGameTrendsCbbApi]] = Field(default=UNSET, alias="TeamMatchupTrends")
    """The collection of team game trends against opponent"""

    opponent_matchup_trends: Optional[list[TeamGameTrendsCbbApi]] = Field(default=UNSET, alias="OpponentMatchupTrends")
    """The collection of opponent game trends against team"""

    previous_games: Optional[list[GameCbbApi]] = Field(default=UNSET, alias="PreviousGames")
    """The collection of last 10 game scores between each team"""


class MatchupTrendsCbbApiDict(TypedDict):
    upcoming_game: NotRequired[GameMatchupTrendsCbbApiDict]
    team_trends: NotRequired[list[TeamTrendsCbbApiDict]]
    team_matchup_trends: NotRequired[list[TeamGameTrendsCbbApiDict]]
    opponent_matchup_trends: NotRequired[list[TeamGameTrendsCbbApiDict]]
    previous_games: NotRequired[list[GameCbbApiDict]]
