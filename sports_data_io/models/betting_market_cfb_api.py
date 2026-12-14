from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .betting_outcome_cfb_api import BettingOutcomeCfbApi, BettingOutcomeCfbApiDict
from .consensus_outcome_cfb_api import ConsensusOutcomeCfbApi, ConsensusOutcomeCfbApiDict
from .sportsbook_cfb_api import SportsbookCfbApi, SportsbookCfbApiDict


class BettingMarketCfbApi(SdkBaseModel):
    betting_market_id: Optional[int] = Field(default=UNSET, alias="BettingMarketID")
    """The unique ID associated with the betting market"""

    betting_event_id: Optional[int] = Field(default=UNSET, alias="BettingEventID")
    """The unique ID assocated with the betting event"""

    betting_market_type_id: OptionalNullable[int] = Field(default=UNSET, alias="BettingMarketTypeID")
    """ID that distinguishes the different types of Market Types"""

    betting_market_type: OptionalNullable[str] = Field(default=UNSET, alias="BettingMarketType")
    """The type of Market Type (e.g. Player Prop, Team Prop, Game Prop, etc.)"""

    betting_bet_type_id: OptionalNullable[int] = Field(default=UNSET, alias="BettingBetTypeID")
    """The ID associated with the name of the bet type within a market"""

    betting_bet_type: OptionalNullable[str] = Field(default=UNSET, alias="BettingBetType")
    """The name of the bet type within a market (e.g. Total Points, Moneyline, Spread, etc.)"""

    betting_period_type_id: OptionalNullable[int] = Field(default=UNSET, alias="BettingPeriodTypeID")
    """The BettingPeriodTypeID of this type of market which we can result"""

    betting_period_type: OptionalNullable[str] = Field(default=UNSET, alias="BettingPeriodType")
    """The BettingPeriodType of this market (e.g. Full Game; 1st Quarter; Overtime; Regular Season)"""

    name: OptionalNullable[str] = Field(default=UNSET, alias="Name")
    """The generic name of this market"""

    team_id: OptionalNullable[int] = Field(default=UNSET, alias="TeamID")
    """The unique ID of the team associated with this betting market"""

    team_key: OptionalNullable[str] = Field(default=UNSET, alias="TeamKey")
    """The key of the team tied to this market (if applicable)"""

    player_id: OptionalNullable[int] = Field(default=UNSET, alias="PlayerID")
    """The unique ID of the player as assigned by SportsDataIO tied this market (if applicable). Note: this ID remains
    with the player their entire collegiate career"""

    player_name: OptionalNullable[str] = Field(default=UNSET, alias="PlayerName")
    """The name of the player tied to this market (if applicable)"""

    created: OptionalNullable[str] = Field(default=UNSET, alias="Created")
    """The created date of this market"""

    updated: OptionalNullable[str] = Field(default=UNSET, alias="Updated")
    """The last updated timestamp of this market (US Eastern Time)"""

    available_sportsbooks: Optional[list[SportsbookCfbApi]] = Field(default=UNSET, alias="AvailableSportsbooks")
    """The sportsbooks that have published odds within this market"""

    any_bets_available: OptionalNullable[bool] = Field(default=UNSET, alias="AnyBetsAvailable")
    """A field that returns "True" if there are any available bets to make within the market in question. If there are
    no bets available to make, the field returns "False"
    """

    betting_outcomes: Optional[list[BettingOutcomeCfbApi]] = Field(default=UNSET, alias="BettingOutcomes")
    """The list of betting outcomes from each sportsbook in this market"""

    consensus_outcomes: Optional[list[ConsensusOutcomeCfbApi]] = Field(default=UNSET, alias="ConsensusOutcomes")
    """The single set of consesnus outcomes of this market"""

    is_archived: Optional[bool] = Field(default=UNSET, alias="IsArchived")
    """Indicates if the BettingOutcomes have been moved to the archives"""

    archive_location: OptionalNullable[str] = Field(default=UNSET, alias="ArchiveLocation")
    """If IsArchived is true, this returns the URL that can be used to retrieve the archived BettingOutcomes. An API Key
    and Sportsbook Grouping will be required to retrieve this information. If IsArchived is false, this returns an emtpy
    string"""


class BettingMarketCfbApiDict(TypedDict):
    betting_market_id: NotRequired[int]
    betting_event_id: NotRequired[int]
    betting_market_type_id: NotRequired[int | None]
    betting_market_type: NotRequired[str | None]
    betting_bet_type_id: NotRequired[int | None]
    betting_bet_type: NotRequired[str | None]
    betting_period_type_id: NotRequired[int | None]
    betting_period_type: NotRequired[str | None]
    name: NotRequired[str | None]
    team_id: NotRequired[int | None]
    team_key: NotRequired[str | None]
    player_id: NotRequired[int | None]
    player_name: NotRequired[str | None]
    created: NotRequired[str | None]
    updated: NotRequired[str | None]
    available_sportsbooks: NotRequired[list[SportsbookCfbApiDict]]
    any_bets_available: NotRequired[bool | None]
    betting_outcomes: NotRequired[list[BettingOutcomeCfbApiDict]]
    consensus_outcomes: NotRequired[list[ConsensusOutcomeCfbApiDict]]
    is_archived: NotRequired[bool]
    archive_location: NotRequired[str | None]
