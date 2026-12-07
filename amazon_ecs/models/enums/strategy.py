from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Strategy(str, Enum):
    """The deployment strategy for the service. Choose from these valid values: ROLLING - When you create a service
    which uses the rolling update (ROLLING) deployment strategy, the Amazon ECS service scheduler replaces the currently
    running tasks with new tasks. The number of tasks that Amazon ECS adds or removes from the service during a rolling
    update is controlled by the service deployment configuration. BLUE_GREEN - A blue/green deployment strategy
    (BLUE_GREEN) is a release methodology that reduces downtime and risk by running two identical production
    environments called blue and green. With Amaz"""

    ROLLING = "ROLLING"
    BLUE_GREEN = "BLUE_GREEN"
    LINEAR = "LINEAR"
    CANARY = "CANARY"

    __str__ = str.__str__


StrategyOrStr: TypeAlias = Annotated[Strategy | str, open_enum_validator(Strategy)]
