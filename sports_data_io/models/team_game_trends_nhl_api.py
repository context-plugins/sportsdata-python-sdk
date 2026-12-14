from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class TeamGameTrendsNhlApi(SdkBaseModel):
    scope: OptionalNullable[str] = Field(default=UNSET, alias="Scope")
    """The type of Trend (e.g. Last 5 games, Last 10 games, Last 5 home games, etc.)"""

    team_id: Optional[int] = Field(default=UNSET, alias="TeamID")
    """The unique ID of the team"""

    team: OptionalNullable[str] = Field(default=UNSET, alias="Team")
    """The abbreviation [Key] of the team"""

    opponent_id: OptionalNullable[int] = Field(default=UNSET, alias="OpponentID")
    """The unique ID of the team's opponent"""

    opponent: OptionalNullable[str] = Field(default=UNSET, alias="Opponent")
    """The abbreviation [Key] of the opponent team"""

    wins: Optional[int] = Field(default=UNSET, alias="Wins")
    """Total number of wins relating to the scope (Examples of Scopes include: Last 3 Games; Last 5 Home Games; Last 10
    Games as favorite, etc.)"""

    losses: Optional[int] = Field(default=UNSET, alias="Losses")
    """Total losses by the team relating to the scope (Examples of Scopes include: Last 3 Games; Last 5 Home Games; Last
    10 Games as favorite, etc.)"""

    ties: Optional[int] = Field(default=UNSET, alias="Ties")
    """Ties relating to the scope (Examples of Scopes include: Last 3 Games; Last 5 Home Games; Last 10 Games as
    favorite, etc.)"""

    wins_against_the_spread: OptionalNullable[int] = Field(default=UNSET, alias="WinsAgainstTheSpread")
    """Total number of wins against the spread relating to the scope (Examples of Scopes include: Last 3 Games; Last 5
    Home Games; Last 10 Games as favorite, etc.)"""

    losses_against_the_spread: OptionalNullable[int] = Field(default=UNSET, alias="LossesAgainstTheSpread")
    """Total losses against the puck line by the team relating to the scope (Examples of Scopes include: Last 3 Games;
    Last 5 Home Games; Last 10 Games as favorite, etc.)"""

    pushes_against_the_spread: OptionalNullable[int] = Field(default=UNSET, alias="PushesAgainstTheSpread")
    """Pushes against the puck line relating to the scope (Examples of Scopes include: Last 3 Games; Last 5 Home Games;
    Last 10 Games as favorite, etc.)"""

    overs: OptionalNullable[int] = Field(default=UNSET, alias="Overs")
    """Amount of times the total score goes over the total goals line"""

    unders: OptionalNullable[int] = Field(default=UNSET, alias="Unders")
    """Amount of times the total score goes under the toal goals line"""

    over_under_pushes: OptionalNullable[int] = Field(default=UNSET, alias="OverUnderPushes")
    """Amount of times the total score pushes the total goals line"""

    average_score: OptionalNullable[float] = Field(default=UNSET, alias="AverageScore")
    """The average goals per game scored by the team relating to the scope (Examples of Scopes include: Last 3 Games;
    Last 5 Home Games; Last 10 Games as favorite, etc.)"""

    average_opponent_score: OptionalNullable[float] = Field(default=UNSET, alias="AverageOpponentScore")
    """The average goals per game scored by the opposing teams relating to the scope (Examples of Scopes include: Last 3
    Games; Last 5 Home Games; Last 10 Games as favorite, etc.)"""


class TeamGameTrendsNhlApiDict(TypedDict):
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
