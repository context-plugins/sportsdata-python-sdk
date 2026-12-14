from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_play_by_play_nhl_api import GamePlayByPlayNhlApi, GamePlayByPlayNhlApiDict
from .play_nhl_api import PlayNhlApi, PlayNhlApiDict


class PlayByPlayNhlApi(SdkBaseModel):
    game: Optional[GamePlayByPlayNhlApi] = Field(default=UNSET, alias="Game")
    """The details of the game associated with this play-by-play"""

    plays: Optional[list[PlayNhlApi]] = Field(default=UNSET, alias="Plays")
    """List of Plays in the game"""


class PlayByPlayNhlApiDict(TypedDict):
    game: NotRequired[GamePlayByPlayNhlApiDict]
    plays: NotRequired[list[PlayNhlApiDict]]
