from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AvailabilityZoneRebalancing(str, Enum):
    """Indicates whether to use Availability Zone rebalancing for the service. For more information, see Balancing an
    Amazon ECS service across Availability Zones in the Amazon Elastic Container Service Developer Guide . The default
    behavior of AvailabilityZoneRebalancing differs between create and update requests: For create service requests,
    when no value is specified for AvailabilityZoneRebalancing, Amazon ECS defaults the value to ENABLED. For update
    service requests, when no value is specified for AvailabilityZoneRebalancing, Amazon ECS defaults to the existing
    service’s AvailabilityZoneRebalanc"""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


AvailabilityZoneRebalancingOrStr: TypeAlias = Annotated[
    AvailabilityZoneRebalancing | str, open_enum_validator(AvailabilityZoneRebalancing)
]
