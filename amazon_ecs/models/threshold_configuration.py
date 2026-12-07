from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_amazon_ec2_container_service_amazon_ecs_amazon_elastic_container_service_ecs_api_api import (
    TypeAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr,
)


class ThresholdConfiguration(SdkBaseModel):
    type_: TypeAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr = Field(alias="type")
    """Determines how Amazon ECS uses value to calculate the failure threshold. For the percentage types
    (BOUNDED_PERCENT and UNBOUNDED_PERCENT), Amazon ECS multiplies value by the latest service desired count. For COUNT,
    Amazon ECS uses value directly as the threshold. The default is BOUNDED_PERCENT."""

    value: int
    """Specifies the integer that Amazon ECS uses to calculate the failure threshold. When type is COUNT, this value is
    the failure threshold itself. When type is a percentage type, Amazon ECS multiplies this value by the latest service
    desired count to produce the failure threshold. The default is 50."""


class ThresholdConfigurationDict(TypedDict):
    type_: TypeAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr
    value: int
