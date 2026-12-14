from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class TransactionNhlApi(SdkBaseModel):
    player_id: Optional[int] = Field(default=UNSET, alias="PlayerID")
    """The player's unique PlayerID as assigned by SportsDataIO. Note: this ID will stay with the player throughout
    their entire career"""

    name: OptionalNullable[str] = Field(default=UNSET, alias="Name")
    """The player's full name"""

    former_team_id: OptionalNullable[int] = Field(default=UNSET, alias="FormerTeamID")
    """The ID of the player's former team"""

    former_team: OptionalNullable[str] = Field(default=UNSET, alias="FormerTeam")
    """The [Key] of the player's former team (e.g. BOS; PHI; DET; EDM, etc.)"""

    team_id: OptionalNullable[int] = Field(default=UNSET, alias="TeamID")
    """The unique ID of the team"""

    team: OptionalNullable[str] = Field(default=UNSET, alias="Team")
    """The abbreviation [Key] of the team involved in the transaction"""

    type_: OptionalNullable[str] = Field(default=UNSET, alias="Type")
    """Type of transaction that occurred"""

    date: OptionalNullable[str] = Field(default=UNSET, alias="Date")
    """The date this transaction was created"""

    note: OptionalNullable[str] = Field(default=UNSET, alias="Note")
    """A summary of the transaction that occurred (e.g. "Harris has signed with the Canucks.")"""

    created: OptionalNullable[str] = Field(default=UNSET, alias="Created")
    """The date and time this transaction was created"""

    updated: OptionalNullable[str] = Field(default=UNSET, alias="Updated")
    """The date and time this transaction was last updated (in US Eastern Time)"""


class TransactionNhlApiDict(TypedDict):
    player_id: NotRequired[int]
    name: NotRequired[str | None]
    former_team_id: NotRequired[int | None]
    former_team: NotRequired[str | None]
    team_id: NotRequired[int | None]
    team: NotRequired[str | None]
    type_: NotRequired[str | None]
    date: NotRequired[str | None]
    note: NotRequired[str | None]
    created: NotRequired[str | None]
    updated: NotRequired[str | None]
