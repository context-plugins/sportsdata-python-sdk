from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .betting_entity_metadata_soccer_api import BettingEntityMetadataSoccerApi, BettingEntityMetadataSoccerApiDict


class BettingEntityMetadataCollectionSoccerApi(SdkBaseModel):
    betting_bet_types: Optional[list[BettingEntityMetadataSoccerApi]] = Field(default=UNSET, alias="BettingBetTypes")
    """The list of the bet types that can be found within a market"""

    betting_market_types: Optional[list[BettingEntityMetadataSoccerApi]] = Field(
        default=UNSET, alias="BettingMarketTypes"
    )
    """A list of the possible market types within a Betting Event (e.g. Game Line, Team prop, Player Future, etc.)"""

    betting_period_types: Optional[list[BettingEntityMetadataSoccerApi]] = Field(
        default=UNSET, alias="BettingPeriodTypes"
    )
    """The name of the period type of a market (e.g. Regular Season; 1st half; 90 Minutes and Stoppage Time; etc.)"""

    betting_event_types: Optional[list[BettingEntityMetadataSoccerApi]] = Field(
        default=UNSET, alias="BettingEventTypes"
    )
    """A list of the possible BettingEventTypes (e.g. Game, Future)"""

    betting_outcome_types: Optional[list[BettingEntityMetadataSoccerApi]] = Field(
        default=UNSET, alias="BettingOutcomeTypes"
    )
    """A list of the possible BettingOutcomeTypes (e.g. Home; Away; Under; Over)"""


class BettingEntityMetadataCollectionSoccerApiDict(TypedDict):
    betting_bet_types: NotRequired[list[BettingEntityMetadataSoccerApiDict]]
    betting_market_types: NotRequired[list[BettingEntityMetadataSoccerApiDict]]
    betting_period_types: NotRequired[list[BettingEntityMetadataSoccerApiDict]]
    betting_event_types: NotRequired[list[BettingEntityMetadataSoccerApiDict]]
    betting_outcome_types: NotRequired[list[BettingEntityMetadataSoccerApiDict]]
