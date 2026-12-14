from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .game_team_trends import GameTeamTrends, GameTeamTrendsDict
from .team_game_trends_nba_api import TeamGameTrendsNbaApi, TeamGameTrendsNbaApiDict


class TeamTrendsNbaApi(SdkBaseModel):
    team: OptionalNullable[str] = Field(default=UNSET, alias="Team")
    """The abbreviation [Key] of the team"""

    team_id: OptionalNullable[int] = Field(default=UNSET, alias="TeamID")
    """The unique ID of the team"""

    upcoming_game: Optional[GameTeamTrends] = Field(default=UNSET, alias="UpcomingGame")
    """Next scheduled game for the team"""

    team_game_trends: Optional[list[TeamGameTrendsNbaApi]] = Field(default=UNSET, alias="TeamGameTrends")
    """The collection of Game Trends for this team"""


class TeamTrendsNbaApiDict(TypedDict):
    team: NotRequired[str | None]
    team_id: NotRequired[int | None]
    upcoming_game: NotRequired[GameTeamTrendsDict]
    team_game_trends: NotRequired[list[TeamGameTrendsNbaApiDict]]
