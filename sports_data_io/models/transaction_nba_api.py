from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class TransactionNbaApi(SdkBaseModel):
    player_id: Optional[int] = Field(default=UNSET, alias="PlayerID")
    """The player's unique PlayerID as assigned by SportsDataIO. Note: this ID will stay with the player throughout
    their entire career"""

    name: OptionalNullable[str] = Field(default=UNSET, alias="Name")
    """The player's full name"""

    former_team_id: OptionalNullable[int] = Field(default=UNSET, alias="FormerTeamID")
    """The unique ID of the player's former team"""

    former_team: OptionalNullable[str] = Field(default=UNSET, alias="FormerTeam")
    """The abbreviation [Key] of the player's former team"""

    team_id: OptionalNullable[int] = Field(default=UNSET, alias="TeamID")
    """The unique ID of the team"""

    team: OptionalNullable[str] = Field(default=UNSET, alias="Team")
    """The abbreviation [Key] of the player's team"""

    type_: OptionalNullable[str] = Field(default=UNSET, alias="Type")
    """The type of transaction that occurred for a player. Transaction types can be: Released; Waived; Signed; Promoted;
    Elevated; Demoted; and Traded."""

    date: OptionalNullable[str] = Field(default=UNSET, alias="Date")
    """The date this transaction was created"""

    note: OptionalNullable[str] = Field(default=UNSET, alias="Note")
    """A short summary of the transaction that occurred (e.g. "Harris has signed with the Pelicans.")"""

    created: OptionalNullable[str] = Field(default=UNSET, alias="Created")
    """The date and time this transaction took place"""

    updated: OptionalNullable[str] = Field(default=UNSET, alias="Updated")
    """The date and time that this transaction was last updated (US Eastern Time)"""


class TransactionNbaApiDict(TypedDict):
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
