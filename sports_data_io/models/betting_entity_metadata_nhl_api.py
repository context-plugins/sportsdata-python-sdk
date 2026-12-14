from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class BettingEntityMetadataNhlApi(SdkBaseModel):
    record_id: Optional[int] = Field(default=UNSET, alias="RecordId")
    """The unique ID of this record. Unique only within the same entity type (i.e. BettingMarketTypeIDs overlap with
    BettingBetTypeIDs)"""

    name: OptionalNullable[str] = Field(default=UNSET, alias="Name")
    """A text value for the record (e.g. Moneyline; Player Prop; 3rd Quarter)"""

    active: OptionalNullable[bool] = Field(default=UNSET, alias="Active")
    """Whether or not this market is currently is use"""


class BettingEntityMetadataNhlApiDict(TypedDict):
    record_id: NotRequired[int]
    name: NotRequired[str | None]
    active: NotRequired[bool | None]
