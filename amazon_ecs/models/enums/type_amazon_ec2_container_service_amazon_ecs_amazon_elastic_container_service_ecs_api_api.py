from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApi(str, Enum):
    """Determines how Amazon ECS uses value to calculate the failure threshold. For the percentage types
    (BOUNDED_PERCENT and UNBOUNDED_PERCENT), Amazon ECS multiplies value by the latest service desired count. For COUNT,
    Amazon ECS uses value directly as the threshold. The default is BOUNDED_PERCENT."""

    COUNT = "COUNT"
    BOUNDED_PERCENT = "BOUNDED_PERCENT"
    UNBOUNDED_PERCENT = "UNBOUNDED_PERCENT"

    __str__ = str.__str__


TypeAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr: TypeAlias = Annotated[
    TypeAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApi | str,
    open_enum_validator(TypeAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApi),
]
