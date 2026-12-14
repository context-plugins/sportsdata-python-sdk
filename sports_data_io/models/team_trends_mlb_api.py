from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .game_team_trends_mlb_api import GameTeamTrendsMlbApi, GameTeamTrendsMlbApiDict
from .team_game_trends_mlb_api import TeamGameTrendsMlbApi, TeamGameTrendsMlbApiDict


class TeamTrendsMlbApi(SdkBaseModel):
    team: OptionalNullable[str] = Field(default=UNSET, alias="Team")
    """The abbreviation [Key] of the team"""

    team_id: OptionalNullable[int] = Field(default=UNSET, alias="TeamID")
    """The team's unique TeamID as assigned by SportsDataIO"""

    upcoming_game: Optional[GameTeamTrendsMlbApi] = Field(default=UNSET, alias="UpcomingGame")
    """Next scheduled game for the team"""

    team_game_trends: Optional[list[TeamGameTrendsMlbApi]] = Field(default=UNSET, alias="TeamGameTrends")
    """The collection of Game Trends for this team"""


class TeamTrendsMlbApiDict(TypedDict):
    team: NotRequired[str | None]
    team_id: NotRequired[int | None]
    upcoming_game: NotRequired[GameTeamTrendsMlbApiDict]
    team_game_trends: NotRequired[list[TeamGameTrendsMlbApiDict]]
