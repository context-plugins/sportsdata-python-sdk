from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .game_team_trends_cbb_api import GameTeamTrendsCbbApi, GameTeamTrendsCbbApiDict
from .team_game_trends_cbb_api import TeamGameTrendsCbbApi, TeamGameTrendsCbbApiDict


class TeamTrendsCbbApi(SdkBaseModel):
    team: OptionalNullable[str] = Field(default=UNSET, alias="Team")
    """The abbreviation [Key] of the team"""

    team_id: OptionalNullable[int] = Field(default=UNSET, alias="TeamID")
    """The unique ID of the team"""

    upcoming_game: Optional[GameTeamTrendsCbbApi] = Field(default=UNSET, alias="UpcomingGame")
    """The next scheduled game for the team"""

    team_game_trends: Optional[list[TeamGameTrendsCbbApi]] = Field(default=UNSET, alias="TeamGameTrends")
    """The collection of game trends for this team"""


class TeamTrendsCbbApiDict(TypedDict):
    team: NotRequired[str | None]
    team_id: NotRequired[int | None]
    upcoming_game: NotRequired[GameTeamTrendsCbbApiDict]
    team_game_trends: NotRequired[list[TeamGameTrendsCbbApiDict]]
