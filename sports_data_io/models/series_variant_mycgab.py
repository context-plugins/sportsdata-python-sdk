from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SeriesVariantMycgab(SdkBaseModel):
    """Contains relevant series data for playoff series only - HomeTeamWins, AwayTeamWins, GameNumber, and MaxLength"""

    home_team_wins: Optional[int] = Field(default=UNSET, alias="HomeTeamWins")
    """Total wins in the series by the home team"""

    away_team_wins: Optional[int] = Field(default=UNSET, alias="AwayTeamWins")
    """Total wins in the series by the away team"""

    game_number: Optional[int] = Field(default=UNSET, alias="GameNumber")
    """The number of the game being played in the series"""

    max_length: Optional[int] = Field(default=UNSET, alias="MaxLength")
    """The maximum number of games that can be played in a postseason series"""


class SeriesVariantMycgabDict(TypedDict):
    home_team_wins: NotRequired[int]
    away_team_wins: NotRequired[int]
    game_number: NotRequired[int]
    max_length: NotRequired[int]
