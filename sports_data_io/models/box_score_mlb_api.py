from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_box_score_mlb_api import GameBoxScoreMlbApi, GameBoxScoreMlbApiDict
from .inning import Inning, InningDict
from .player_game_mlb_api import PlayerGameMlbApi, PlayerGameMlbApiDict
from .team_game_mlb_api import TeamGameMlbApi, TeamGameMlbApiDict


class BoxScoreMlbApi(SdkBaseModel):
    game: Optional[GameBoxScoreMlbApi] = Field(default=UNSET, alias="Game")
    """The details of the game associated with this box score"""

    innings: Optional[list[Inning]] = Field(default=UNSET, alias="Innings")
    """The inning details associated with the box score"""

    team_games: Optional[list[TeamGameMlbApi]] = Field(default=UNSET, alias="TeamGames")
    """The team game stats associated with this box score"""

    player_games: Optional[list[PlayerGameMlbApi]] = Field(default=UNSET, alias="PlayerGames")
    """The player game stats associated with this box score"""


class BoxScoreMlbApiDict(TypedDict):
    game: NotRequired[GameBoxScoreMlbApiDict]
    innings: NotRequired[list[InningDict]]
    team_games: NotRequired[list[TeamGameMlbApiDict]]
    player_games: NotRequired[list[PlayerGameMlbApiDict]]
