from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .booking import Booking, BookingDict
from .coach_box_score import CoachBoxScore, CoachBoxScoreDict
from .coach_box_score_variant_kueybl import CoachBoxScoreVariantKueybl, CoachBoxScoreVariantKueyblDict
from .game_box_score_soccer_api import GameBoxScoreSoccerApi, GameBoxScoreSoccerApiDict
from .goal import Goal, GoalDict
from .lineup_soccer_api import LineupSoccerApi, LineupSoccerApiDict
from .penalty_shootout import PenaltyShootout, PenaltyShootoutDict
from .player_game_soccer_api import PlayerGameSoccerApi, PlayerGameSoccerApiDict
from .referee_box_score import RefereeBoxScore, RefereeBoxScoreDict
from .referee_box_score_variant_fzzvzv import RefereeBoxScoreVariantFzzvzv, RefereeBoxScoreVariantFzzvzvDict
from .referee_box_score_variant_gywhoo import RefereeBoxScoreVariantGywhoo, RefereeBoxScoreVariantGywhooDict
from .referee_box_score_variant_lvvclw import RefereeBoxScoreVariantLvvclw, RefereeBoxScoreVariantLvvclwDict
from .referee_box_score_variant_nuecrk import RefereeBoxScoreVariantNuecrk, RefereeBoxScoreVariantNuecrkDict
from .referee_box_score_variant_quznkn import RefereeBoxScoreVariantQuznkn, RefereeBoxScoreVariantQuznknDict
from .referee_box_score_variant_wsoxvo import RefereeBoxScoreVariantWsoxvo, RefereeBoxScoreVariantWsoxvoDict
from .team_game_soccer_api import TeamGameSoccerApi, TeamGameSoccerApiDict


class BoxScoreSoccerApi(SdkBaseModel):
    game: Optional[GameBoxScoreSoccerApi] = Field(default=UNSET, alias="Game")
    """The game details associated with this box score"""

    away_team_coach: Optional[CoachBoxScoreVariantKueybl] = Field(default=UNSET, alias="AwayTeamCoach")
    """The coach of the away team"""

    home_team_coach: Optional[CoachBoxScore] = Field(default=UNSET, alias="HomeTeamCoach")
    """The coach of the home team"""

    main_referee: Optional[RefereeBoxScoreVariantNuecrk] = Field(default=UNSET, alias="MainReferee")
    """The main referee"""

    assistant_referee1: Optional[RefereeBoxScore] = Field(default=UNSET, alias="AssistantReferee1")
    """The first assistant referee"""

    assistant_referee2: Optional[RefereeBoxScoreVariantWsoxvo] = Field(default=UNSET, alias="AssistantReferee2")
    """The second assistant referee"""

    fourth_referee: Optional[RefereeBoxScoreVariantQuznkn] = Field(default=UNSET, alias="FourthReferee")
    """The information about the fourth referee working the match"""

    additional_assistant_referee1: Optional[RefereeBoxScoreVariantGywhoo] = Field(
        default=UNSET, alias="AdditionalAssistantReferee1"
    )
    """The first additional assistant referee"""

    additional_assistant_referee2: Optional[RefereeBoxScoreVariantFzzvzv] = Field(
        default=UNSET, alias="AdditionalAssistantReferee2"
    )
    """The second additional assistant referee"""

    lineups: Optional[list[LineupSoccerApi]] = Field(default=UNSET, alias="Lineups")
    """The details of the lineups for each team"""

    goals: Optional[list[Goal]] = Field(default=UNSET, alias="Goals")
    """The details of the goals scored during this game"""

    bookings: Optional[list[Booking]] = Field(default=UNSET, alias="Bookings")
    """The details of the bookings (yellow/red cards) recorded during this game"""

    penalty_shootouts: Optional[list[PenaltyShootout]] = Field(default=UNSET, alias="PenaltyShootouts")
    """The details of the penalty shootouts recorded during this game"""

    team_games: Optional[list[TeamGameSoccerApi]] = Field(default=UNSET, alias="TeamGames")
    """The stats by the team in the game"""

    player_games: Optional[list[PlayerGameSoccerApi]] = Field(default=UNSET, alias="PlayerGames")
    """The player stats for this game"""

    video_assistant_referee: Optional[RefereeBoxScoreVariantLvvclw] = Field(
        default=UNSET, alias="VideoAssistantReferee"
    )
    """The name of the referee in charge of the video reviews (VAR)"""


class BoxScoreSoccerApiDict(TypedDict):
    game: NotRequired[GameBoxScoreSoccerApiDict]
    away_team_coach: NotRequired[CoachBoxScoreVariantKueyblDict]
    home_team_coach: NotRequired[CoachBoxScoreDict]
    main_referee: NotRequired[RefereeBoxScoreVariantNuecrkDict]
    assistant_referee1: NotRequired[RefereeBoxScoreDict]
    assistant_referee2: NotRequired[RefereeBoxScoreVariantWsoxvoDict]
    fourth_referee: NotRequired[RefereeBoxScoreVariantQuznknDict]
    additional_assistant_referee1: NotRequired[RefereeBoxScoreVariantGywhooDict]
    additional_assistant_referee2: NotRequired[RefereeBoxScoreVariantFzzvzvDict]
    lineups: NotRequired[list[LineupSoccerApiDict]]
    goals: NotRequired[list[GoalDict]]
    bookings: NotRequired[list[BookingDict]]
    penalty_shootouts: NotRequired[list[PenaltyShootoutDict]]
    team_games: NotRequired[list[TeamGameSoccerApiDict]]
    player_games: NotRequired[list[PlayerGameSoccerApiDict]]
    video_assistant_referee: NotRequired[RefereeBoxScoreVariantLvvclwDict]
