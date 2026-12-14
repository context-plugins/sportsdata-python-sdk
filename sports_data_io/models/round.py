from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .game_soccer_api import GameSoccerApi, GameSoccerApiDict
from .player_season_soccer_api import PlayerSeasonSoccerApi, PlayerSeasonSoccerApiDict
from .standing_soccer_api import StandingSoccerApi, StandingSoccerApiDict
from .team_season_soccer_api import TeamSeasonSoccerApi, TeamSeasonSoccerApiDict


class Round(SdkBaseModel):
    round_id: Optional[int] = Field(default=UNSET, alias="RoundId")
    """The unique ID of the round"""

    season_id: Optional[int] = Field(default=UNSET, alias="SeasonId")
    """The unique ID of the season this round is associated with"""

    season: Optional[int] = Field(default=UNSET, alias="Season")
    """The soccer regular season for which these totals apply"""

    season_type: Optional[int] = Field(default=UNSET, alias="SeasonType")
    """The type of season that this record corresponds to (1=Regular Season, 2=Preseason, 3=Postseason, 4=Offseason,
    5=AllStar)."""

    name: OptionalNullable[str] = Field(default=UNSET, alias="Name")
    """The display name of the round (examples: Regular Season, Semi-finals, Final, etc)"""

    type_: OptionalNullable[str] = Field(default=UNSET, alias="Type")
    """The type of this round. Possible values: Cup; Table"""

    start_date: OptionalNullable[str] = Field(default=UNSET, alias="StartDate")
    """The start date of the round"""

    end_date: OptionalNullable[str] = Field(default=UNSET, alias="EndDate")
    """The end date of the round"""

    current_week: OptionalNullable[int] = Field(default=UNSET, alias="CurrentWeek")
    """The current week that this round is in"""

    current_round: Optional[bool] = Field(default=UNSET, alias="CurrentRound")
    """Indicates whether or not this round is the current round of the competition/season"""

    games: Optional[list[GameSoccerApi]] = Field(default=UNSET, alias="Games")
    """The games and their details that are apart of this round"""

    standings: Optional[list[StandingSoccerApi]] = Field(default=UNSET, alias="Standings")
    """The standings details associated with this round of the competition"""

    team_seasons: Optional[list[TeamSeasonSoccerApi]] = Field(default=UNSET, alias="TeamSeasons")
    """The team stat records associated with this round"""

    player_seasons: Optional[list[PlayerSeasonSoccerApi]] = Field(default=UNSET, alias="PlayerSeasons")
    """Player Season stat records associated with this round"""


class RoundDict(TypedDict):
    round_id: NotRequired[int]
    season_id: NotRequired[int]
    season: NotRequired[int]
    season_type: NotRequired[int]
    name: NotRequired[str | None]
    type_: NotRequired[str | None]
    start_date: NotRequired[str | None]
    end_date: NotRequired[str | None]
    current_week: NotRequired[int | None]
    current_round: NotRequired[bool]
    games: NotRequired[list[GameSoccerApiDict]]
    standings: NotRequired[list[StandingSoccerApiDict]]
    team_seasons: NotRequired[list[TeamSeasonSoccerApiDict]]
    player_seasons: NotRequired[list[PlayerSeasonSoccerApiDict]]
