from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.actions_status import ActionsStatusOrStr


class AutoRepairConfiguration(SdkBaseModel):
    actions_status: Optional[ActionsStatusOrStr] = Field(default=UNSET, alias="actionsStatus")
    """The status of auto repair actions for the capacity provider. When set to ENABLED, Amazon ECS automatically
    replaces container instances with an IMPAIRED health status. When set to DISABLED, Amazon ECS still monitors
    container instance health but does not automatically replace impaired instances."""


class AutoRepairConfigurationDict(TypedDict):
    actions_status: NotRequired[ActionsStatusOrStr]
