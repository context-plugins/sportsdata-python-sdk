from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_box_score_wnba_api import GameBoxScoreWnbaApi, GameBoxScoreWnbaApiDict
from .player_game_wnba_api import PlayerGameWnbaApi, PlayerGameWnbaApiDict
from .quarter_wnba_api import QuarterWnbaApi, QuarterWnbaApiDict
from .team_game_wnba_api import TeamGameWnbaApi, TeamGameWnbaApiDict


class BoxScoreWnbaApi(SdkBaseModel):
    game: Optional[GameBoxScoreWnbaApi] = Field(default=UNSET, alias="Game")
    """Returns the game details for a given game's box score"""

    quarters: Optional[list[QuarterWnbaApi]] = Field(default=UNSET, alias="Quarters")
    """The details of the quarters (including overtime periods) for this game."""

    team_games: Optional[list[TeamGameWnbaApi]] = Field(default=UNSET, alias="TeamGames")
    """The team game stats associated with this box score"""

    player_games: Optional[list[PlayerGameWnbaApi]] = Field(default=UNSET, alias="PlayerGames")
    """The player game stats associated with this box score"""


class BoxScoreWnbaApiDict(TypedDict):
    game: NotRequired[GameBoxScoreWnbaApiDict]
    quarters: NotRequired[list[QuarterWnbaApiDict]]
    team_games: NotRequired[list[TeamGameWnbaApiDict]]
    player_games: NotRequired[list[PlayerGameWnbaApiDict]]
