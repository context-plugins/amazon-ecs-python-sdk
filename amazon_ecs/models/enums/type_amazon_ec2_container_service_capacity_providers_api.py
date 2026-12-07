from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonEc2ContainerServiceCapacityProvidersApi(str, Enum):
    """The type of capacity provider. For Amazon ECS Managed Instances, this value is MANAGED_INSTANCES, indicating that
    Amazon ECS manages the underlying Amazon EC2 instances on your behalf."""

    EC2_AUTOSCALING = "EC2_AUTOSCALING"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"
    FARGATE = "FARGATE"
    FARGATE_SPOT = "FARGATE_SPOT"

    __str__ = str.__str__


TypeAmazonEc2ContainerServiceCapacityProvidersApiOrStr: TypeAlias = Annotated[
    TypeAmazonEc2ContainerServiceCapacityProvidersApi | str,
    open_enum_validator(TypeAmazonEc2ContainerServiceCapacityProvidersApi),
]
