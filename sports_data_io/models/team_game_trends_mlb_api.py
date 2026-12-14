from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class TeamGameTrendsMlbApi(SdkBaseModel):
    scope: OptionalNullable[str] = Field(default=UNSET, alias="Scope")
    """The type of trend (e.g. Last 5 games; Last 10 games; Last 5 home games; etc.)"""

    team_id: Optional[int] = Field(default=UNSET, alias="TeamID")
    """The team's unique TeamID as assigned by SportsDataIO"""

    team: OptionalNullable[str] = Field(default=UNSET, alias="Team")
    """The abbreviation [Key] of the team"""

    opponent_id: OptionalNullable[int] = Field(default=UNSET, alias="OpponentID")
    """The TeamID of the opposing team related to the scop of the search"""

    opponent: OptionalNullable[str] = Field(default=UNSET, alias="Opponent")
    """The name [Key] of the team's opponent related to the scop of the search"""

    wins: Optional[int] = Field(default=UNSET, alias="Wins")
    """The total number of wins by the team relating to the scope"""

    losses: Optional[int] = Field(default=UNSET, alias="Losses")
    """Team losses relating to the scope"""

    ties: Optional[int] = Field(default=UNSET, alias="Ties")
    """Ties by a team relating to the scope of the search"""

    wins_against_the_spread: OptionalNullable[int] = Field(default=UNSET, alias="WinsAgainstTheSpread")
    """Total number of wins against the run line relating to the scope"""

    losses_against_the_spread: OptionalNullable[int] = Field(default=UNSET, alias="LossesAgainstTheSpread")
    """Team losses against the run line relating to the scope"""

    pushes_against_the_spread: OptionalNullable[int] = Field(default=UNSET, alias="PushesAgainstTheSpread")
    """The amount of times a given team's final score of their game has pushed the run line (a push is neither a win nor
    a loss)"""

    overs: OptionalNullable[int] = Field(default=UNSET, alias="Overs")
    """Amount of times the total score goes over the OverUnder"""

    unders: OptionalNullable[int] = Field(default=UNSET, alias="Unders")
    """Amount of times the total score goes under the OverUnder"""

    over_under_pushes: OptionalNullable[int] = Field(default=UNSET, alias="OverUnderPushes")
    """The amount of times a given team's final score of their game has pushed the point total (a push is neither a win
    nor a loss)"""

    average_score: OptionalNullable[float] = Field(default=UNSET, alias="AverageScore")
    """Average score of team"""

    average_opponent_score: OptionalNullable[float] = Field(default=UNSET, alias="AverageOpponentScore")
    """Average score of the opposing team"""


class TeamGameTrendsMlbApiDict(TypedDict):
    scope: NotRequired[str | None]
    team_id: NotRequired[int]
    team: NotRequired[str | None]
    opponent_id: NotRequired[int | None]
    opponent: NotRequired[str | None]
    wins: NotRequired[int]
    losses: NotRequired[int]
    ties: NotRequired[int]
    wins_against_the_spread: NotRequired[int | None]
    losses_against_the_spread: NotRequired[int | None]
    pushes_against_the_spread: NotRequired[int | None]
    overs: NotRequired[int | None]
    unders: NotRequired[int | None]
    over_under_pushes: NotRequired[int | None]
    average_score: NotRequired[float | None]
    average_opponent_score: NotRequired[float | None]
