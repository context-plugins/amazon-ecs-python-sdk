from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TaskManagedEbsVolumeTerminationPolicy(SdkBaseModel):
    delete_on_termination: bool = Field(alias="deleteOnTermination")
    """Indicates whether the volume should be deleted on when the task stops. If a value of true is specified, Amazon
    ECS deletes the Amazon EBS volume on your behalf when the task goes into the STOPPED state. If no value is
    specified, the default value is true is used. When set to false, Amazon ECS leaves the volume in your account."""


class TaskManagedEbsVolumeTerminationPolicyDict(TypedDict):
    delete_on_termination: bool
