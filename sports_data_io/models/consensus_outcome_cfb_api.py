from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .sportsbook_variant_tzoixp import SportsbookVariantTzoixp, SportsbookVariantTzoixpDict


class ConsensusOutcomeCfbApi(SdkBaseModel):
    number_of_sportsbooks: Optional[int] = Field(default=UNSET, alias="NumberOfSportsbooks")
    """The number of sportsbooks odds that went into creating this consensus outcome"""

    betting_outcome_id: OptionalNullable[int] = Field(default=UNSET, alias="BettingOutcomeID")
    """The unique ID associated with this specific outcome"""

    betting_market_id: OptionalNullable[int] = Field(default=UNSET, alias="BettingMarketID")
    """The unique ID associated with the betting market"""

    sports_book: Optional[SportsbookVariantTzoixp] = Field(default=UNSET, alias="SportsBook")
    """The sportsbook offering this outcome for betting"""

    betting_outcome_type_id: OptionalNullable[int] = Field(default=UNSET, alias="BettingOutcomeTypeID")
    """The BettingOutcomeTypeID of this outcome"""

    betting_outcome_type: OptionalNullable[str] = Field(default=UNSET, alias="BettingOutcomeType")
    """Name of Betting Outcome Type (e.g. Home; Away; Under; Over)"""

    payout_american: OptionalNullable[int] = Field(default=UNSET, alias="PayoutAmerican")
    """The american odds payout"""

    payout_decimal: OptionalNullable[float] = Field(default=UNSET, alias="PayoutDecimal")
    """The decimal odds payout"""

    value: OptionalNullable[float] = Field(default=UNSET, alias="Value")
    """The number associated with the outcome (spread, total, etc)"""

    participant: OptionalNullable[str] = Field(default=UNSET, alias="Participant")
    """The name of the participant (typically team or player) associated with the outcome. NOTE: This is provided by the
    sportsbook. In the case of Player odds; we highly recommend using PlayerID as names of players can be inconsistent
    between sportsbooks."""

    is_available: OptionalNullable[bool] = Field(default=UNSET, alias="IsAvailable")
    """Denotes whether or not the betting outcome is currently available"""

    is_alternate: OptionalNullable[bool] = Field(default=UNSET, alias="IsAlternate")
    """Denotes whether or not the betting outcome is an alternate line"""

    created: OptionalNullable[str] = Field(default=UNSET, alias="Created")
    """The created date of the outcome"""

    updated: OptionalNullable[str] = Field(default=UNSET, alias="Updated")
    """The last updated timestamp of this outcome (US Eastern Time)"""

    unlisted: OptionalNullable[str] = Field(default=UNSET, alias="Unlisted")
    """The timestamp of when this outcome was unlisted (no longer available for bets)"""

    team_id: OptionalNullable[int] = Field(default=UNSET, alias="TeamID")
    """The unique ID of the team associated with this betting outcome"""

    player_id: OptionalNullable[int] = Field(default=UNSET, alias="PlayerID")
    """The unique ID of the player as assigned by SportsDataIO tied this outcome (if applicable). Note: this ID remains
    with the player their entire collegiate career"""

    global_team_id: OptionalNullable[int] = Field(default=UNSET, alias="GlobalTeamID")
    """A globally unique ID for the team tied this outcome. Note: This value is guaranteed to be unique across all
    sports/leagues"""

    sportsbook_url: OptionalNullable[str] = Field(default=UNSET, alias="SportsbookUrl")
    """The URL for sportsbook event"""

    is_in_play: OptionalNullable[bool] = Field(default=UNSET, alias="IsInPlay")
    """Denotes whether the betting outcome is a live line (i.e. the outcome was created after the start of the game)"""

    sportsbook_market_id: OptionalNullable[str] = Field(default=UNSET, alias="SportsbookMarketID")
    """The market ID of a given sportsbook when available for deep links"""

    sportsbook_outcome_id: OptionalNullable[str] = Field(default=UNSET, alias="SportsbookOutcomeID")
    """The outcome ID of a given sportsbook when available for deep links"""


class ConsensusOutcomeCfbApiDict(TypedDict):
    number_of_sportsbooks: NotRequired[int]
    betting_outcome_id: NotRequired[int | None]
    betting_market_id: NotRequired[int | None]
    sports_book: NotRequired[SportsbookVariantTzoixpDict]
    betting_outcome_type_id: NotRequired[int | None]
    betting_outcome_type: NotRequired[str | None]
    payout_american: NotRequired[int | None]
    payout_decimal: NotRequired[float | None]
    value: NotRequired[float | None]
    participant: NotRequired[str | None]
    is_available: NotRequired[bool | None]
    is_alternate: NotRequired[bool | None]
    created: NotRequired[str | None]
    updated: NotRequired[str | None]
    unlisted: NotRequired[str | None]
    team_id: NotRequired[int | None]
    player_id: NotRequired[int | None]
    global_team_id: NotRequired[int | None]
    sportsbook_url: NotRequired[str | None]
    is_in_play: NotRequired[bool | None]
    sportsbook_market_id: NotRequired[str | None]
    sportsbook_outcome_id: NotRequired[str | None]
