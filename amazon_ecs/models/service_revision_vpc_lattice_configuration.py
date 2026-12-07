from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceRevisionVpcLatticeConfiguration(SdkBaseModel):
    target_group_arn: Optional[str] = Field(default=UNSET, alias="targetGroupArn")
    """The Amazon Resource Name (ARN) of the target group associated with the service revision."""

    production_listener_rule: Optional[str] = Field(default=UNSET, alias="productionListenerRule")
    """The Amazon Resource Name (ARN) of the production listener rule or listener that directs traffic to the target
    group associated with the service revision."""


class ServiceRevisionVpcLatticeConfigurationDict(TypedDict):
    target_group_arn: NotRequired[str]
    production_listener_rule: NotRequired[str]
