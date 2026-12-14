from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .game_team_trends_cfb_api import GameTeamTrendsCfbApi, GameTeamTrendsCfbApiDict
from .team_game_trends_cfb_api import TeamGameTrendsCfbApi, TeamGameTrendsCfbApiDict


class TeamTrendsCfbApi(SdkBaseModel):
    team: OptionalNullable[str] = Field(default=UNSET, alias="Team")
    """The abbreviation [Key] of the team"""

    team_id: OptionalNullable[int] = Field(default=UNSET, alias="TeamID")
    """The unique ID of the team"""

    upcoming_game: Optional[GameTeamTrendsCfbApi] = Field(default=UNSET, alias="UpcomingGame")
    """The most recent future game for the team"""

    team_game_trends: Optional[list[TeamGameTrendsCfbApi]] = Field(default=UNSET, alias="TeamGameTrends")
    """The collection of Game Trends for this team"""


class TeamTrendsCfbApiDict(TypedDict):
    team: NotRequired[str | None]
    team_id: NotRequired[int | None]
    upcoming_game: NotRequired[GameTeamTrendsCfbApiDict]
    team_game_trends: NotRequired[list[TeamGameTrendsCfbApiDict]]
