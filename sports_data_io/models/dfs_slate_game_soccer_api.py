from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .game_dfs_slate_game_soccer_api import GameDfsSlateGameSoccerApi, GameDfsSlateGameSoccerApiDict


class DfsSlateGameSoccerApi(SdkBaseModel):
    slate_game_id: Optional[int] = Field(default=UNSET, alias="SlateGameID")
    """The unique ID of the SlateGame as assigned by SportsDataIO"""

    slate_id: Optional[int] = Field(default=UNSET, alias="SlateID")
    """The unique ID of the slate that this SlateGame refers to"""

    game_id: OptionalNullable[int] = Field(default=UNSET, alias="GameID")
    """The unique ID of the game that this SlateGame refers to"""

    game: Optional[GameDfsSlateGameSoccerApi] = Field(default=UNSET, alias="Game")
    """The details of the Game that this SlateGame refers to"""

    operator_game_id: OptionalNullable[int] = Field(default=UNSET, alias="OperatorGameID")
    """Unique ID of a SlateGame (assigned by the operator)."""

    removed_by_operator: OptionalNullable[bool] = Field(default=UNSET, alias="RemovedByOperator")
    """Indicates whether this game was removed/deleted by the operator."""


class DfsSlateGameSoccerApiDict(TypedDict):
    slate_game_id: NotRequired[int]
    slate_id: NotRequired[int]
    game_id: NotRequired[int | None]
    game: NotRequired[GameDfsSlateGameSoccerApiDict]
    operator_game_id: NotRequired[int | None]
    removed_by_operator: NotRequired[bool | None]
