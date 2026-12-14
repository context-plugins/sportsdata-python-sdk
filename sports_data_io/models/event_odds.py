from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_event_odds import EventEventOdds, EventEventOddsDict
from .fight_odds import FightOdds, FightOddsDict


class EventOdds(SdkBaseModel):
    event: Optional[EventEventOdds] = Field(default=UNSET, alias="Event")
    """The Event as an object - including the EventID, LeagueID, Name (and ShortName)of the Event, Season, Day,
    DateTime, & Status"""

    fight_odds: Optional[list[FightOdds]] = Field(default=UNSET, alias="FightOdds")
    """The Event's collection of FightOdds"""


class EventOddsDict(TypedDict):
    event: NotRequired[EventEventOddsDict]
    fight_odds: NotRequired[list[FightOddsDict]]
