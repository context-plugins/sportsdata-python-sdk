from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SeriesScoreBasic(SdkBaseModel):
    """Contains relevant series data for playoff series only - HomeTeamWins, AwayTeamWins, GameNumber, and MaxLength"""

    home_team_wins: Optional[int] = Field(default=UNSET, alias="HomeTeamWins")
    """Number of Wins by the Home Team"""

    away_team_wins: Optional[int] = Field(default=UNSET, alias="AwayTeamWins")
    """Number of Wins by the Away Team"""

    game_number: Optional[int] = Field(default=UNSET, alias="GameNumber")
    """Game Number in Series"""

    max_length: Optional[int] = Field(default=UNSET, alias="MaxLength")
    """Maximum Number of Games in Series"""


class SeriesScoreBasicDict(TypedDict):
    home_team_wins: NotRequired[int]
    away_team_wins: NotRequired[int]
    game_number: NotRequired[int]
    max_length: NotRequired[int]
