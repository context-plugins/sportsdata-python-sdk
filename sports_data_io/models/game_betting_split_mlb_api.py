from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .betting_market_split_mlb_api import BettingMarketSplitMlbApi, BettingMarketSplitMlbApiDict


class GameBettingSplitMlbApi(SdkBaseModel):
    game_id: Optional[int] = Field(default=UNSET, alias="GameID")
    """The unique ID of the game tied to the BettingSplits"""

    season_type: Optional[int] = Field(default=UNSET, alias="SeasonType")
    """The type of season that this record corresponds to (1=Regular Season; 2=Preseason; 3=Postseason; 4=Offseason;
    5=AllStar)."""

    season: Optional[int] = Field(default=UNSET, alias="Season")
    """The MLB season of the betting split"""

    day: OptionalNullable[str] = Field(default=UNSET, alias="Day")
    """The day of the game"""

    away_team: OptionalNullable[str] = Field(default=UNSET, alias="AwayTeam")
    """The abbreviation [Key] of the away team"""

    home_team: OptionalNullable[str] = Field(default=UNSET, alias="HomeTeam")
    """The abbreviation [Key] of the Home Team"""

    betting_market_splits: Optional[list[BettingMarketSplitMlbApi]] = Field(default=UNSET, alias="BettingMarketSplits")
    """Shows the BettingMarkets that have splits included for them in a given game"""


class GameBettingSplitMlbApiDict(TypedDict):
    game_id: NotRequired[int]
    season_type: NotRequired[int]
    season: NotRequired[int]
    day: NotRequired[str | None]
    away_team: NotRequired[str | None]
    home_team: NotRequired[str | None]
    betting_market_splits: NotRequired[list[BettingMarketSplitMlbApiDict]]
