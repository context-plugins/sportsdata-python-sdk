from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_cfb_api import GameCfbApi, GameCfbApiDict
from .game_matchup_trends_cfb_api import GameMatchupTrendsCfbApi, GameMatchupTrendsCfbApiDict
from .team_game_trends_cfb_api import TeamGameTrendsCfbApi, TeamGameTrendsCfbApiDict
from .team_trends_cfb_api import TeamTrendsCfbApi, TeamTrendsCfbApiDict


class MatchupTrendsCfbApi(SdkBaseModel):
    upcoming_game: Optional[GameMatchupTrendsCfbApi] = Field(default=UNSET, alias="UpcomingGame")
    """The most recent future game for the team and their opponent"""

    team_trends: Optional[list[TeamTrendsCfbApi]] = Field(default=UNSET, alias="TeamTrends")
    """The collection of team trends between each team"""

    team_matchup_trends: Optional[list[TeamGameTrendsCfbApi]] = Field(default=UNSET, alias="TeamMatchupTrends")
    """The collection of team game trends against the opponent"""

    opponent_matchup_trends: Optional[list[TeamGameTrendsCfbApi]] = Field(default=UNSET, alias="OpponentMatchupTrends")
    """The collection of opponent game trends against team"""

    previous_games: Optional[list[GameCfbApi]] = Field(default=UNSET, alias="PreviousGames")
    """The collection of last 10 game scores between each team"""


class MatchupTrendsCfbApiDict(TypedDict):
    upcoming_game: NotRequired[GameMatchupTrendsCfbApiDict]
    team_trends: NotRequired[list[TeamTrendsCfbApiDict]]
    team_matchup_trends: NotRequired[list[TeamGameTrendsCfbApiDict]]
    opponent_matchup_trends: NotRequired[list[TeamGameTrendsCfbApiDict]]
    previous_games: NotRequired[list[GameCfbApiDict]]
