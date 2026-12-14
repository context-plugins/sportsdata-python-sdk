from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BettingResultingMetadataWnbaApi(SdkBaseModel):
    betting_market_type_id: Optional[int] = Field(default=UNSET, alias="BettingMarketTypeId")
    """The BettingMarketTypeID of this type of market which we can result"""

    betting_bet_type_id: Optional[int] = Field(default=UNSET, alias="BettingBetTypeId")
    """The BettingBetTypeID of this type of market which we can result"""

    betting_period_type_id: Optional[int] = Field(default=UNSET, alias="BettingPeriodTypeId")
    """The BettingPeriodTypeID of this type of market which we can result"""


class BettingResultingMetadataWnbaApiDict(TypedDict):
    betting_market_type_id: NotRequired[int]
    betting_bet_type_id: NotRequired[int]
    betting_period_type_id: NotRequired[int]
