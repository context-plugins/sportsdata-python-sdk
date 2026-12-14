from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_box_score_cbb_api import GameBoxScoreCbbApi, GameBoxScoreCbbApiDict
from .period_cbb_api import PeriodCbbApi, PeriodCbbApiDict
from .player_game_cbb_api import PlayerGameCbbApi, PlayerGameCbbApiDict
from .team_game_cbb_api import TeamGameCbbApi, TeamGameCbbApiDict


class BoxScoreCbbApi(SdkBaseModel):
    game: Optional[GameBoxScoreCbbApi] = Field(default=UNSET, alias="Game")
    """Returns the game details for a given game's box score"""

    periods: Optional[list[PeriodCbbApi]] = Field(default=UNSET, alias="Periods")
    """The details of the periods (halves & overtime) for this game. Note: the scores are for that half/period only, not
    total score of game at that point."""

    player_games: Optional[list[PlayerGameCbbApi]] = Field(default=UNSET, alias="PlayerGames")
    """The player game stats of this box score"""

    team_games: Optional[list[TeamGameCbbApi]] = Field(default=UNSET, alias="TeamGames")
    """The team game stats of this box score"""


class BoxScoreCbbApiDict(TypedDict):
    game: NotRequired[GameBoxScoreCbbApiDict]
    periods: NotRequired[list[PeriodCbbApiDict]]
    player_games: NotRequired[list[PlayerGameCbbApiDict]]
    team_games: NotRequired[list[TeamGameCbbApiDict]]
