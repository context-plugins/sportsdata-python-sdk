from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .betting_entity_metadata_nhl_api import BettingEntityMetadataNhlApi, BettingEntityMetadataNhlApiDict
from .betting_resulting_metadata_nhl_api import BettingResultingMetadataNhlApi, BettingResultingMetadataNhlApiDict


class BettingEntityMetadataCollectionNhlApi(SdkBaseModel):
    betting_bet_types: Optional[list[BettingEntityMetadataNhlApi]] = Field(default=UNSET, alias="BettingBetTypes")
    """The list of the bet types that can be found within a market"""

    betting_market_types: Optional[list[BettingEntityMetadataNhlApi]] = Field(default=UNSET, alias="BettingMarketTypes")
    """A list of the possible market types within a Betting Event (e.g. Game Line, Team Prop, Player Future, etc.)"""

    betting_period_types: Optional[list[BettingEntityMetadataNhlApi]] = Field(default=UNSET, alias="BettingPeriodTypes")
    """A list of the possible BettingPeriodTypes (e.g. Full Game; Regulation; 1st Period)"""

    betting_event_types: Optional[list[BettingEntityMetadataNhlApi]] = Field(default=UNSET, alias="BettingEventTypes")
    """A list of the possible BettingEventTypes (e.g. Game, Future)"""

    betting_outcome_types: Optional[list[BettingEntityMetadataNhlApi]] = Field(
        default=UNSET, alias="BettingOutcomeTypes"
    )
    """A list of the possible BettingOutcomeTypes (e.g. Home; Away; Under; Over)"""

    resulted_market_meta_data: Optional[list[BettingResultingMetadataNhlApi]] = Field(
        default=UNSET, alias="ResultedMarketMetaData"
    )
    """A list of the combinations of MarketType, BetType, & PeriodType which we willl provide automated resulting for"""

    betting_result_types: Optional[list[BettingEntityMetadataNhlApi]] = Field(default=UNSET, alias="BettingResultTypes")
    """A list of the possible BettingResultTypes (e.g. Win; Loss; Push; Not Resulted; Incomplete)"""


class BettingEntityMetadataCollectionNhlApiDict(TypedDict):
    betting_bet_types: NotRequired[list[BettingEntityMetadataNhlApiDict]]
    betting_market_types: NotRequired[list[BettingEntityMetadataNhlApiDict]]
    betting_period_types: NotRequired[list[BettingEntityMetadataNhlApiDict]]
    betting_event_types: NotRequired[list[BettingEntityMetadataNhlApiDict]]
    betting_outcome_types: NotRequired[list[BettingEntityMetadataNhlApiDict]]
    resulted_market_meta_data: NotRequired[list[BettingResultingMetadataNhlApiDict]]
    betting_result_types: NotRequired[list[BettingEntityMetadataNhlApiDict]]
