from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reservation_preference import ReservationPreferenceOrStr


class CapacityReservationRequest(SdkBaseModel):
    reservation_group_arn: Optional[str] = Field(default=UNSET, alias="reservationGroupArn")
    """The ARN of the Capacity Reservation resource group in which to run the instance."""

    reservation_preference: Optional[ReservationPreferenceOrStr] = Field(default=UNSET, alias="reservationPreference")
    """The preference on when capacity reservations should be used. Valid values are: RESERVATIONS_ONLY - Exclusively
    launch instances into capacity reservations that match the instance requirements configured for the capacity
    provider. If none exist, instances will fail to provision. RESERVATIONS_FIRST - Prefer to launch instances into a
    capacity reservation if any exist that match the instance requirements configured for the capacity provider. If none
    exist, fall back to launching instances On-Demand. RESERVATIONS_EXCLUDED - Avoid using capacity reservations and
    launch exclusively On-Demand."""


class CapacityReservationRequestDict(TypedDict):
    reservation_group_arn: NotRequired[str]
    reservation_preference: NotRequired[ReservationPreferenceOrStr]
