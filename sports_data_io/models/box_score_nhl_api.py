from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_box_score_nhl_api import GameBoxScoreNhlApi, GameBoxScoreNhlApiDict
from .period import Period, PeriodDict
from .play_nhl_api import PlayNhlApi, PlayNhlApiDict
from .player_game_nhl_api import PlayerGameNhlApi, PlayerGameNhlApiDict
from .team_game_nhl_api import TeamGameNhlApi, TeamGameNhlApiDict


class BoxScoreNhlApi(SdkBaseModel):
    game: Optional[GameBoxScoreNhlApi] = Field(default=UNSET, alias="Game")
    """The details of the game associated with this box score"""

    periods: Optional[list[Period]] = Field(default=UNSET, alias="Periods")
    """The details of the periods associated with this box score"""

    team_games: Optional[list[TeamGameNhlApi]] = Field(default=UNSET, alias="TeamGames")
    """The team game stats associated with this box score"""

    player_games: Optional[list[PlayerGameNhlApi]] = Field(default=UNSET, alias="PlayerGames")
    """The player game stats associated with this box score"""

    shootout_plays: Optional[list[PlayNhlApi]] = Field(default=UNSET, alias="ShootoutPlays")
    """The details of any shootout plays associated with this box score"""


class BoxScoreNhlApiDict(TypedDict):
    game: NotRequired[GameBoxScoreNhlApiDict]
    periods: NotRequired[list[PeriodDict]]
    team_games: NotRequired[list[TeamGameNhlApiDict]]
    player_games: NotRequired[list[PlayerGameNhlApiDict]]
    shootout_plays: NotRequired[list[PlayNhlApiDict]]
