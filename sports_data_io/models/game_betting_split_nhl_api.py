from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .betting_market_split_nhl_api import BettingMarketSplitNhlApi, BettingMarketSplitNhlApiDict


class GameBettingSplitNhlApi(SdkBaseModel):
    game_id: Optional[int] = Field(default=UNSET, alias="GameID")
    """The unique ID of the game tied to the BettingSplits Turn on screen reader support"""

    season_type: Optional[int] = Field(default=UNSET, alias="SeasonType")
    """The type of season that this record corresponds to (1=Regular Season; 2=Preseason; 3=Postseason; 5=AllStar;
    6=Exhibition)."""

    season: Optional[int] = Field(default=UNSET, alias="Season")
    """The end year of season (2021-22 would be 2022)"""

    day: OptionalNullable[str] = Field(default=UNSET, alias="Day")
    """The date of the game"""

    away_team: OptionalNullable[str] = Field(default=UNSET, alias="AwayTeam")
    """The abbreviation [Key] of the away team"""

    home_team: OptionalNullable[str] = Field(default=UNSET, alias="HomeTeam")
    """The abbreviation [Key] of the home team"""

    betting_market_splits: Optional[list[BettingMarketSplitNhlApi]] = Field(default=UNSET, alias="BettingMarketSplits")
    """Shows the betting markets that have splits included for them in the game"""


class GameBettingSplitNhlApiDict(TypedDict):
    game_id: NotRequired[int]
    season_type: NotRequired[int]
    season: NotRequired[int]
    day: NotRequired[str | None]
    away_team: NotRequired[str | None]
    home_team: NotRequired[str | None]
    betting_market_splits: NotRequired[list[BettingMarketSplitNhlApiDict]]
