from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .betting_entity_metadata_wnba_api import BettingEntityMetadataWnbaApi, BettingEntityMetadataWnbaApiDict
from .betting_resulting_metadata_wnba_api import BettingResultingMetadataWnbaApi, BettingResultingMetadataWnbaApiDict


class BettingEntityMetadataCollectionWnbaApi(SdkBaseModel):
    betting_bet_types: Optional[list[BettingEntityMetadataWnbaApi]] = Field(default=UNSET, alias="BettingBetTypes")
    """The list of the bet types that can be found within a market"""

    betting_market_types: Optional[list[BettingEntityMetadataWnbaApi]] = Field(
        default=UNSET, alias="BettingMarketTypes"
    )
    """A list of the possible Market Types within a Betting Event (e.g. Game Line, Team prop, Player Future, etc.)"""

    betting_period_types: Optional[list[BettingEntityMetadataWnbaApi]] = Field(
        default=UNSET, alias="BettingPeriodTypes"
    )
    """A list of the possible BettingPeriodTypes (e.g. Full Game, Regulation Time, 1st Half)"""

    betting_event_types: Optional[list[BettingEntityMetadataWnbaApi]] = Field(default=UNSET, alias="BettingEventTypes")
    """A list of the possible BettingEventTypes (e.g. Game, Future)"""

    betting_outcome_types: Optional[list[BettingEntityMetadataWnbaApi]] = Field(
        default=UNSET, alias="BettingOutcomeTypes"
    )
    """A list of the possible BettingOutcomeTypes (e.g. Home; Away; Under; Over)"""

    resulted_market_meta_data: Optional[list[BettingResultingMetadataWnbaApi]] = Field(
        default=UNSET, alias="ResultedMarketMetaData"
    )
    """A list of the combinations of MarketType, BetType, & PeriodType which we willl provide automated resulting for"""

    betting_result_types: Optional[list[BettingEntityMetadataWnbaApi]] = Field(
        default=UNSET, alias="BettingResultTypes"
    )
    """A list of the possible BettingResultTypes (e.g. Win; Loss; Push; Not Resulted; Incomplete)"""


class BettingEntityMetadataCollectionWnbaApiDict(TypedDict):
    betting_bet_types: NotRequired[list[BettingEntityMetadataWnbaApiDict]]
    betting_market_types: NotRequired[list[BettingEntityMetadataWnbaApiDict]]
    betting_period_types: NotRequired[list[BettingEntityMetadataWnbaApiDict]]
    betting_event_types: NotRequired[list[BettingEntityMetadataWnbaApiDict]]
    betting_outcome_types: NotRequired[list[BettingEntityMetadataWnbaApiDict]]
    resulted_market_meta_data: NotRequired[list[BettingResultingMetadataWnbaApiDict]]
    betting_result_types: NotRequired[list[BettingEntityMetadataWnbaApiDict]]
