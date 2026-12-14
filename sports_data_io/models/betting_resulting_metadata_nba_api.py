from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BettingResultingMetadataNbaApi(SdkBaseModel):
    betting_market_type_id: Optional[int] = Field(default=UNSET, alias="BettingMarketTypeId")
    """The unique ID that distinguishes the different types of Market Types"""

    betting_bet_type_id: Optional[int] = Field(default=UNSET, alias="BettingBetTypeId")
    """The ID associated with the name of the bet type within a market"""

    betting_period_type_id: Optional[int] = Field(default=UNSET, alias="BettingPeriodTypeId")
    """The BettingPeriodTypeID of this type of market which we can result"""


class BettingResultingMetadataNbaApiDict(TypedDict):
    betting_market_type_id: NotRequired[int]
    betting_bet_type_id: NotRequired[int]
    betting_period_type_id: NotRequired[int]
