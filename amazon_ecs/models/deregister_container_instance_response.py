from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_instance import ContainerInstance, ContainerInstanceDict


class DeregisterContainerInstanceResponse(SdkBaseModel):
    container_instance: Optional[ContainerInstance] = Field(default=UNSET, alias="containerInstance")


class DeregisterContainerInstanceResponseDict(TypedDict):
    container_instance: NotRequired[ContainerInstanceDict]
