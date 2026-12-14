from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BettingResultingMetadataNhlApi(SdkBaseModel):
    betting_market_type_id: Optional[int] = Field(default=UNSET, alias="BettingMarketTypeId")
    """The ID associated with the name of the market type within a market"""

    betting_bet_type_id: Optional[int] = Field(default=UNSET, alias="BettingBetTypeId")
    """The ID associated with the name of the bet type within a market"""

    betting_period_type_id: Optional[int] = Field(default=UNSET, alias="BettingPeriodTypeId")
    """The ID associated with the betting period type which we can result"""


class BettingResultingMetadataNhlApiDict(TypedDict):
    betting_market_type_id: NotRequired[int]
    betting_bet_type_id: NotRequired[int]
    betting_period_type_id: NotRequired[int]
