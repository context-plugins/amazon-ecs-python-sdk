from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchType(str, Enum):
    """The infrastructure that you run your service on. For more information, see Amazon ECS launch types in the Amazon
    Elastic Container Service Developer Guide. If you want to use Amazon ECS Managed Instances, you must use the
    capacityProviderStrategy request parameter and omit the launchType request parameter. The FARGATE launch type runs
    your tasks on Fargate On-Demand infrastructure. Fargate Spot infrastructure is available for use but a capacity
    provider strategy must be used. For more information, see Fargate capacity providers in the Amazon ECS Developer
    Guide. The EC2 launch type runs your t"""

    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"

    __str__ = str.__str__


LaunchTypeOrStr: TypeAlias = Annotated[LaunchType | str, open_enum_validator(LaunchType)]
