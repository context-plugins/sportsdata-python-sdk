from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .game_team_trends_nhl_api import GameTeamTrendsNhlApi, GameTeamTrendsNhlApiDict
from .team_game_trends_nhl_api import TeamGameTrendsNhlApi, TeamGameTrendsNhlApiDict


class TeamTrendsNhlApi(SdkBaseModel):
    team: OptionalNullable[str] = Field(default=UNSET, alias="Team")
    """The abbreviation [Key] of the team"""

    team_id: OptionalNullable[int] = Field(default=UNSET, alias="TeamID")
    """The unique ID of the team"""

    upcoming_game: Optional[GameTeamTrendsNhlApi] = Field(default=UNSET, alias="UpcomingGame")
    """Upcoming game for this team"""

    team_game_trends: Optional[list[TeamGameTrendsNhlApi]] = Field(default=UNSET, alias="TeamGameTrends")
    """The collection of Game Trends for this team"""


class TeamTrendsNhlApiDict(TypedDict):
    team: NotRequired[str | None]
    team_id: NotRequired[int | None]
    upcoming_game: NotRequired[GameTeamTrendsNhlApiDict]
    team_game_trends: NotRequired[list[TeamGameTrendsNhlApiDict]]
