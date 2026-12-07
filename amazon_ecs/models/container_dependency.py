from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.condition import ConditionOrStr


class ContainerDependency(SdkBaseModel):
    container_name: str = Field(alias="containerName")
    """The name of a container."""

    condition: ConditionOrStr
    """The dependency condition of the container. The following are the available conditions and their behavior: START -
    This condition emulates the behavior of links and volumes today. It validates that a dependent container is started
    before permitting other containers to start. COMPLETE - This condition validates that a dependent container runs to
    completion (exits) before permitting other containers to start. This can be useful for nonessential containers that
    run a script and then exit. This condition can't be set on an essential container. SUCCESS - This condition is the
    same as COMPLETE, but i"""


class ContainerDependencyDict(TypedDict):
    container_name: str
    condition: ConditionOrStr
