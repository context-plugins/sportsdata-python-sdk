from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .team_cwbb_api import TeamCwbbApi, TeamCwbbApiDict


class ConferenceCwbbApi(SdkBaseModel):
    conference_id: Optional[int] = Field(default=UNSET, alias="ConferenceID")
    """The ID of the team's conference"""

    name: OptionalNullable[str] = Field(default=UNSET, alias="Name")
    """The name of the team's conference (e.g. American Conference; Big Ten Conference; Conference USA)"""

    teams: Optional[list[TeamCwbbApi]] = Field(default=UNSET, alias="Teams")
    """The list of teams within the conference"""


class ConferenceCwbbApiDict(TypedDict):
    conference_id: NotRequired[int]
    name: NotRequired[str | None]
    teams: NotRequired[list[TeamCwbbApiDict]]
