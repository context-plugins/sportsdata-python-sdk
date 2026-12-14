from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_box_score_cfb_api import GameBoxScoreCfbApi, GameBoxScoreCfbApiDict
from .period_cfb_api import PeriodCfbApi, PeriodCfbApiDict
from .player_game_cfb_api import PlayerGameCfbApi, PlayerGameCfbApiDict
from .scoring_play_cfb_api import ScoringPlayCfbApi, ScoringPlayCfbApiDict
from .team_game_cfb_api import TeamGameCfbApi, TeamGameCfbApiDict


class BoxScoreCfbApi(SdkBaseModel):
    game: Optional[GameBoxScoreCfbApi] = Field(default=UNSET, alias="Game")
    """The game details of this box score"""

    periods: Optional[list[PeriodCfbApi]] = Field(default=UNSET, alias="Periods")
    """The details of the periods (quarters & overtime) for this box score"""

    player_games: Optional[list[PlayerGameCfbApi]] = Field(default=UNSET, alias="PlayerGames")
    """The player game stats of this box score"""

    team_games: Optional[list[TeamGameCfbApi]] = Field(default=UNSET, alias="TeamGames")
    """The team game stats of this box score"""

    scoring_plays: Optional[list[ScoringPlayCfbApi]] = Field(default=UNSET, alias="ScoringPlays")
    """The plays in which either team scoring during the game"""


class BoxScoreCfbApiDict(TypedDict):
    game: NotRequired[GameBoxScoreCfbApiDict]
    periods: NotRequired[list[PeriodCfbApiDict]]
    player_games: NotRequired[list[PlayerGameCfbApiDict]]
    team_games: NotRequired[list[TeamGameCfbApiDict]]
    scoring_plays: NotRequired[list[ScoringPlayCfbApiDict]]
