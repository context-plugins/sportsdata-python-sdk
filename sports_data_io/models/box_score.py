from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_box_score import GameBoxScore, GameBoxScoreDict
from .player_game_nba_api import PlayerGameNbaApi, PlayerGameNbaApiDict
from .quarter_nba_api import QuarterNbaApi, QuarterNbaApiDict
from .team_game_nba_api import TeamGameNbaApi, TeamGameNbaApiDict


class BoxScore(SdkBaseModel):
    game: Optional[GameBoxScore] = Field(default=UNSET, alias="Game")
    """The details of the game associated with this box score"""

    quarters: Optional[list[QuarterNbaApi]] = Field(default=UNSET, alias="Quarters")
    """The details of the quarters associated with this box score"""

    team_games: Optional[list[TeamGameNbaApi]] = Field(default=UNSET, alias="TeamGames")
    """The team game stats associated with this box score"""

    player_games: Optional[list[PlayerGameNbaApi]] = Field(default=UNSET, alias="PlayerGames")
    """The player game stats associated with this box score"""


class BoxScoreDict(TypedDict):
    game: NotRequired[GameBoxScoreDict]
    quarters: NotRequired[list[QuarterNbaApiDict]]
    team_games: NotRequired[list[TeamGameNbaApiDict]]
    player_games: NotRequired[list[PlayerGameNbaApiDict]]
