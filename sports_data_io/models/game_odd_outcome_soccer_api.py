from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class GameOddOutcomeSoccerApi(SdkBaseModel):
    game_odd_id: Optional[int] = Field(default=UNSET, alias="GameOddId")
    """The unique ID of this odd"""

    game_odd_result_type_id: OptionalNullable[int] = Field(default=UNSET, alias="GameOddResultTypeId")
    """The GameOddResultType of this outcome as an integer"""

    game_odd_result_type: OptionalNullable[str] = Field(default=UNSET, alias="GameOddResultType")
    """The string identifier of the GameOddResultType of this outcome (e.g. Won, Lost, Push, Not Resulted,
    Incomplete)"""

    odd_type: OptionalNullable[str] = Field(default=UNSET, alias="OddType")
    """The market type of the odd (ex: live; pregame; 90 minutes + stoppage time; etc.)"""

    game_odd_type: OptionalNullable[str] = Field(default=UNSET, alias="GameOddType")
    """The GameOddOutcomeType of this outcome as a string"""

    bet_value: OptionalNullable[float] = Field(default=UNSET, alias="BetValue")
    """The value that was bet in this outcome (if applicable)"""

    actual_value: OptionalNullable[float] = Field(default=UNSET, alias="ActualValue")
    """The value that actually occurred in game (if applicable)"""


class GameOddOutcomeSoccerApiDict(TypedDict):
    game_odd_id: NotRequired[int]
    game_odd_result_type_id: NotRequired[int | None]
    game_odd_result_type: NotRequired[str | None]
    odd_type: NotRequired[str | None]
    game_odd_type: NotRequired[str | None]
    bet_value: NotRequired[float | None]
    actual_value: NotRequired[float | None]
