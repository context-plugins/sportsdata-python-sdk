from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class PeriodCwbbApi(SdkBaseModel):
    period_id: Optional[int] = Field(default=UNSET, alias="PeriodID")
    """The unique ID for the period"""

    game_id: Optional[int] = Field(default=UNSET, alias="GameID")
    """The unique ID of the game relating to this period"""

    number: Optional[int] = Field(default=UNSET, alias="Number")
    """The number (order) of the period within the scope of the game"""

    name: OptionalNullable[str] = Field(default=UNSET, alias="Name")
    """The Name of the Quarter (possible values: 1, 2, 3, 4, OT, OT2, OT3, etc)"""

    type_: OptionalNullable[str] = Field(default=UNSET, alias="Type")
    """Indicates whether this period is a regulation quarter or overtime (possible values: Quarter, Overtime)"""

    away_score: OptionalNullable[int] = Field(default=UNSET, alias="AwayScore")
    """The total points scored by the away team in this period only"""

    home_score: OptionalNullable[int] = Field(default=UNSET, alias="HomeScore")
    """The total points scored by the home team in this period only"""


class PeriodCwbbApiDict(TypedDict):
    period_id: NotRequired[int]
    game_id: NotRequired[int]
    number: NotRequired[int]
    name: NotRequired[str | None]
    type_: NotRequired[str | None]
    away_score: NotRequired[int | None]
    home_score: NotRequired[int | None]
