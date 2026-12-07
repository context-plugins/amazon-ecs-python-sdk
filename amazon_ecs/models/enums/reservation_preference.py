from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReservationPreference(str, Enum):
    """The preference on when capacity reservations should be used. Valid values are: RESERVATIONS_ONLY - Exclusively
    launch instances into capacity reservations that match the instance requirements configured for the capacity
    provider. If none exist, instances will fail to provision. RESERVATIONS_FIRST - Prefer to launch instances into a
    capacity reservation if any exist that match the instance requirements configured for the capacity provider. If none
    exist, fall back to launching instances On-Demand. RESERVATIONS_EXCLUDED - Avoid using capacity reservations and
    launch exclusively On-Demand."""

    RESERVATIONS_ONLY = "RESERVATIONS_ONLY"
    RESERVATIONS_FIRST = "RESERVATIONS_FIRST"
    RESERVATIONS_EXCLUDED = "RESERVATIONS_EXCLUDED"

    __str__ = str.__str__


ReservationPreferenceOrStr: TypeAlias = Annotated[
    ReservationPreference | str, open_enum_validator(ReservationPreference)
]
