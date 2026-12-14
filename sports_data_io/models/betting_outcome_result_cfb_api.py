from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class BettingOutcomeResultCfbApi(SdkBaseModel):
    betting_outcome_id: Optional[int] = Field(default=UNSET, alias="BettingOutcomeID")
    """The unique ID associated with this specific outcome"""

    betting_result_type_id: OptionalNullable[int] = Field(default=UNSET, alias="BettingResultTypeID")
    """The BettingResultTypeID of this outcome"""

    betting_result_type: OptionalNullable[str] = Field(default=UNSET, alias="BettingResultType")
    """A list of the possible BettingResultTypes (e.g. Win; Loss; Push; Not Resulted; Incomplete)"""

    betting_outcome_type_id: OptionalNullable[int] = Field(default=UNSET, alias="BettingOutcomeTypeID")
    """The BettingOutcomeTypeID of this outcome"""

    betting_outcome_type: OptionalNullable[str] = Field(default=UNSET, alias="BettingOutcomeType")
    """Name of Betting Outcome Type (e.g. Home; Away; Under; Over)"""

    bet_value: OptionalNullable[float] = Field(default=UNSET, alias="BetValue")
    """The value that was bet in this outcome (if applicable)"""

    actual_value: OptionalNullable[float] = Field(default=UNSET, alias="ActualValue")
    """The value that actually occurred in game (if applicable)"""


class BettingOutcomeResultCfbApiDict(TypedDict):
    betting_outcome_id: NotRequired[int]
    betting_result_type_id: NotRequired[int | None]
    betting_result_type: NotRequired[str | None]
    betting_outcome_type_id: NotRequired[int | None]
    betting_outcome_type: NotRequired[str | None]
    bet_value: NotRequired[float | None]
    actual_value: NotRequired[float | None]
