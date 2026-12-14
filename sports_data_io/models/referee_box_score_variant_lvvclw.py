from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class RefereeBoxScoreVariantLvvclw(SdkBaseModel):
    """The name of the referee in charge of the video reviews (VAR)"""

    referee_id: Optional[int] = Field(default=UNSET, alias="RefereeId")
    """The last name of the referee"""

    first_name: OptionalNullable[str] = Field(default=UNSET, alias="FirstName")
    """The first name of the referee"""

    last_name: OptionalNullable[str] = Field(default=UNSET, alias="LastName")
    """The last name of the referee"""

    short_name: OptionalNullable[str] = Field(default=UNSET, alias="ShortName")
    """The short name of the referee"""

    nationality: OptionalNullable[str] = Field(default=UNSET, alias="Nationality")
    """The nationality of the referee"""


class RefereeBoxScoreVariantLvvclwDict(TypedDict):
    referee_id: NotRequired[int]
    first_name: NotRequired[str | None]
    last_name: NotRequired[str | None]
    short_name: NotRequired[str | None]
    nationality: NotRequired[str | None]
