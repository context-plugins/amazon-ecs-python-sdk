from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SchedulingStrategy(str, Enum):
    """The scheduling strategy to use for the service. For more information, see Services. There are two service
    scheduler strategies available: REPLICA-The replica scheduling strategy places and maintains the desired number of
    tasks across your cluster. By default, the service scheduler spreads tasks across Availability Zones. You can use
    task placement strategies and constraints to customize task placement decisions. This scheduler strategy is required
    if the service uses the CODE_DEPLOY or EXTERNAL deployment controller types. DAEMON-The daemon scheduling strategy
    deploys exactly one task on each"""

    REPLICA = "REPLICA"
    DAEMON = "DAEMON"

    __str__ = str.__str__


SchedulingStrategyOrStr: TypeAlias = Annotated[SchedulingStrategy | str, open_enum_validator(SchedulingStrategy)]
