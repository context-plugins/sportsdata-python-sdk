from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .depth_chart_nba_api import DepthChartNbaApi, DepthChartNbaApiDict


class TeamDepthChartNbaApi(SdkBaseModel):
    depth_charts: Optional[list[DepthChartNbaApi]] = Field(default=UNSET, alias="DepthCharts")
    """List of Depth Chart Records for Team"""

    team_id: Optional[int] = Field(default=UNSET, alias="TeamID")
    """The unique ID of the team"""


class TeamDepthChartNbaApiDict(TypedDict):
    depth_charts: NotRequired[list[DepthChartNbaApiDict]]
    team_id: NotRequired[int]
