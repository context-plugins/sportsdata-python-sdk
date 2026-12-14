from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .dfs_slate_game_nhl_api import DfsSlateGameNhlApi, DfsSlateGameNhlApiDict
from .dfs_slate_player_nhl_api import DfsSlatePlayerNhlApi, DfsSlatePlayerNhlApiDict


class DfsSlateNhlApi(SdkBaseModel):
    slate_id: Optional[int] = Field(default=UNSET, alias="SlateID")
    """Unique ID of a Slate (assigned by SportsDataIO)."""

    operator: OptionalNullable[str] = Field(default=UNSET, alias="Operator")
    """The name of the operator who is running contests for this slate. (possible values: FanDuel; DraftKings; Yahoo;
    FantasyDraft; etc.)"""

    operator_slate_id: OptionalNullable[int] = Field(default=UNSET, alias="OperatorSlateID")
    """The unique ID of a slate as assigned by the operator"""

    operator_name: OptionalNullable[str] = Field(default=UNSET, alias="OperatorName")
    """The name of the slate (assigned by the operator) (possible values: Main; Express; Arcade; Late Night; etc.)"""

    operator_day: OptionalNullable[str] = Field(default=UNSET, alias="OperatorDay")
    """The day (in EST/EDT) that the slate begins (assigned by the operator)"""

    operator_start_time: OptionalNullable[str] = Field(default=UNSET, alias="OperatorStartTime")
    """The date & time (in EST/EDT) that the slate begins as assigned by the operator"""

    number_of_games: OptionalNullable[int] = Field(default=UNSET, alias="NumberOfGames")
    """The number of actual games that this slate covers"""

    is_multi_day_slate: OptionalNullable[bool] = Field(default=UNSET, alias="IsMultiDaySlate")
    """Whether this slate uses games that take place on different days"""

    removed_by_operator: OptionalNullable[bool] = Field(default=UNSET, alias="RemovedByOperator")
    """Indicates whether this slate was removed/deleted by the operator"""

    operator_game_type: OptionalNullable[str] = Field(default=UNSET, alias="OperatorGameType")
    """The game type of the slate. NOTE: will often be null as most operators only have one game type"""

    dfs_slate_games: Optional[list[DfsSlateGameNhlApi]] = Field(default=UNSET, alias="DfsSlateGames")
    """The games that are included in this slate"""

    dfs_slate_players: Optional[list[DfsSlatePlayerNhlApi]] = Field(default=UNSET, alias="DfsSlatePlayers")
    """The players that are included in this slate"""

    slate_roster_slots: Optional[list[str | None]] = Field(default=UNSET, alias="SlateRosterSlots")
    """The positions that need to be filled for this particular slate"""

    salary_cap: OptionalNullable[int] = Field(default=UNSET, alias="SalaryCap")
    """The salary cap for the current slate (is null for slates with no salary cap such a Tiers gametypes)"""


class DfsSlateNhlApiDict(TypedDict):
    slate_id: NotRequired[int]
    operator: NotRequired[str | None]
    operator_slate_id: NotRequired[int | None]
    operator_name: NotRequired[str | None]
    operator_day: NotRequired[str | None]
    operator_start_time: NotRequired[str | None]
    number_of_games: NotRequired[int | None]
    is_multi_day_slate: NotRequired[bool | None]
    removed_by_operator: NotRequired[bool | None]
    operator_game_type: NotRequired[str | None]
    dfs_slate_games: NotRequired[list[DfsSlateGameNhlApiDict]]
    dfs_slate_players: NotRequired[list[DfsSlatePlayerNhlApiDict]]
    slate_roster_slots: NotRequired[list[str | None]]
    salary_cap: NotRequired[int | None]
