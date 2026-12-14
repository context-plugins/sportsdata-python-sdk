from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class BettingEntityMetadataMmaApi(SdkBaseModel):
    record_id: Optional[int] = Field(default=UNSET, alias="RecordId")
    """The ID of the record. Unique only within the same entity type (i.e. BettingMarketType IDs have commonality with
    BettingBetType IDs)"""

    name: OptionalNullable[str] = Field(default=UNSET, alias="Name")
    """Denotes the name of the type (e.g. Betting Market Type, Betting Event Type, Betting Period Type)"""

    active: OptionalNullable[bool] = Field(default=UNSET, alias="Active")
    """Whether or not this market is currently is use"""


class BettingEntityMetadataMmaApiDict(TypedDict):
    record_id: NotRequired[int]
    name: NotRequired[str | None]
    active: NotRequired[bool | None]
