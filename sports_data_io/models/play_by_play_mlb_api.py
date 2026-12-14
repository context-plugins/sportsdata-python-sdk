from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_play_by_play_mlb_api import GamePlayByPlayMlbApi, GamePlayByPlayMlbApiDict
from .play_mlb_api import PlayMlbApi, PlayMlbApiDict


class PlayByPlayMlbApi(SdkBaseModel):
    game: Optional[GamePlayByPlayMlbApi] = Field(default=UNSET, alias="Game")
    """The details of the game associated with this play-by-play"""

    plays: Optional[list[PlayMlbApi]] = Field(default=UNSET, alias="Plays")
    """The details of the plays associated with this play-by-play"""


class PlayByPlayMlbApiDict(TypedDict):
    game: NotRequired[GamePlayByPlayMlbApiDict]
    plays: NotRequired[list[PlayMlbApiDict]]
