from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .player_tournament_odd import PlayerTournamentOdd, PlayerTournamentOddDict
from .tournament_tournament_odds import TournamentTournamentOdds, TournamentTournamentOddsDict


class TournamentOdds(SdkBaseModel):
    tournament: Optional[TournamentTournamentOdds] = Field(default=UNSET, alias="Tournament")
    """The details of the tournament"""

    player_tournament_odds: Optional[list[PlayerTournamentOdd]] = Field(default=UNSET, alias="PlayerTournamentOdds")
    """The tournaments collection of PlayerTournamentOdds"""


class TournamentOddsDict(TypedDict):
    tournament: NotRequired[TournamentTournamentOddsDict]
    player_tournament_odds: NotRequired[list[PlayerTournamentOddDict]]
