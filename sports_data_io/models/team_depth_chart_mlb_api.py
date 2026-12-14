from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .depth_chart_mlb_api import DepthChartMlbApi, DepthChartMlbApiDict


class TeamDepthChartMlbApi(SdkBaseModel):
    depth_charts: Optional[list[DepthChartMlbApi]] = Field(default=UNSET, alias="DepthCharts")
    """List of Depth Chart Records for Team"""

    team_id: Optional[int] = Field(default=UNSET, alias="TeamID")
    """The team's unique TeamID as assigned by SportsDataIO"""


class TeamDepthChartMlbApiDict(TypedDict):
    depth_charts: NotRequired[list[DepthChartMlbApiDict]]
    team_id: NotRequired[int]
