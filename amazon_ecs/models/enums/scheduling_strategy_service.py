from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SchedulingStrategyService(str, Enum):
    """The scheduling strategy to use for the service. For more information, see Services. There are two service
    scheduler strategies available. REPLICA-The replica scheduling strategy places and maintains the desired number of
    tasks across your cluster. By default, the service scheduler spreads tasks across Availability Zones. You can use
    task placement strategies and constraints to customize task placement decisions. DAEMON-The daemon scheduling
    strategy deploys exactly one task on each active container instance. This task meets all of the task placement
    constraints that you specify in your cluster"""

    REPLICA = "REPLICA"
    DAEMON = "DAEMON"

    __str__ = str.__str__


SchedulingStrategyServiceOrStr: TypeAlias = Annotated[
    SchedulingStrategyService | str, open_enum_validator(SchedulingStrategyService)
]
