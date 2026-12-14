from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class DepthChartNbaApi(SdkBaseModel):
    team_id: Optional[int] = Field(default=UNSET, alias="TeamID")
    """The unique ID of the team"""

    player_id: OptionalNullable[int] = Field(default=UNSET, alias="PlayerID")
    """The player's unique PlayerID as assigned by SportsDataIO. Note: this ID will stay with the player throughout
    their entire career"""

    name: OptionalNullable[str] = Field(default=UNSET, alias="Name")
    """The player's full name"""

    position_category: OptionalNullable[str] = Field(default=UNSET, alias="PositionCategory")
    """The player's position category. Possible values: C; F; G"""

    position: OptionalNullable[str] = Field(default=UNSET, alias="Position")
    """The player's primary position. Possible values: C; PF; PG; SF; SG"""

    depth_order: OptionalNullable[int] = Field(default=UNSET, alias="DepthOrder")
    """Depth Chart Order"""

    updated: OptionalNullable[str] = Field(default=UNSET, alias="Updated")
    """The date and time that this depth chart was last updated (in US Eastern Time)"""

    depth_chart_id: Optional[int] = Field(default=UNSET, alias="DepthChartID")
    """Unique ID of Depth Chart Record"""


class DepthChartNbaApiDict(TypedDict):
    team_id: NotRequired[int]
    player_id: NotRequired[int | None]
    name: NotRequired[str | None]
    position_category: NotRequired[str | None]
    position: NotRequired[str | None]
    depth_order: NotRequired[int | None]
    updated: NotRequired[str | None]
    depth_chart_id: NotRequired[int]
