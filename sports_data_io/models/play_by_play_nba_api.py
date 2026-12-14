from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_play_by_play import GamePlayByPlay, GamePlayByPlayDict
from .play_nba_api import PlayNbaApi, PlayNbaApiDict
from .quarter_nba_api import QuarterNbaApi, QuarterNbaApiDict


class PlayByPlayNbaApi(SdkBaseModel):
    game: Optional[GamePlayByPlay] = Field(default=UNSET, alias="Game")
    """The details of the game associated with this play-by-play"""

    quarters: Optional[list[QuarterNbaApi]] = Field(default=UNSET, alias="Quarters")
    """The details of the quarters associated with this play-by-play"""

    plays: Optional[list[PlayNbaApi]] = Field(default=UNSET, alias="Plays")
    """The details of the plays associated with this play-by-play"""


class PlayByPlayNbaApiDict(TypedDict):
    game: NotRequired[GamePlayByPlayDict]
    quarters: NotRequired[list[QuarterNbaApiDict]]
    plays: NotRequired[list[PlayNbaApiDict]]
