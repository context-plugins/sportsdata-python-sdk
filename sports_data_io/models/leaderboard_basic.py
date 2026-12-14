from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .player_tournament_basic import PlayerTournamentBasic, PlayerTournamentBasicDict
from .tournament_basic_leaderboard_basic import TournamentBasicLeaderboardBasic, TournamentBasicLeaderboardBasicDict


class LeaderboardBasic(SdkBaseModel):
    tournament: Optional[TournamentBasicLeaderboardBasic] = Field(default=UNSET, alias="Tournament")
    """The details of the tournament for this event"""

    players: Optional[list[PlayerTournamentBasic]] = Field(default=UNSET, alias="Players")
    """The details of the golfers who competed in this tournament"""


class LeaderboardBasicDict(TypedDict):
    tournament: NotRequired[TournamentBasicLeaderboardBasicDict]
    players: NotRequired[list[PlayerTournamentBasicDict]]
