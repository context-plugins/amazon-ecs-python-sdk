from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_instance import ContainerInstance, ContainerInstanceDict
from .failure_model import FailureModel, FailureModelDict


class UpdateContainerInstancesStateResponse(SdkBaseModel):
    container_instances: Optional[list[ContainerInstance]] = Field(default=UNSET, alias="containerInstances")
    """The list of container instances."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""


class UpdateContainerInstancesStateResponseDict(TypedDict):
    container_instances: NotRequired[list[ContainerInstanceDict]]
    failures: NotRequired[list[FailureModelDict]]
