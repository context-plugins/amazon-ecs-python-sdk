from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_deployment_controller import TypeDeploymentControllerOrStr


class DeploymentController(SdkBaseModel):
    type_: TypeDeploymentControllerOrStr = Field(alias="type")
    """The deployment controller type to use. The deployment controller is the mechanism that determines how tasks are
    deployed for your service. The valid options are: ECS When you create a service which uses the ECS deployment
    controller, you can choose between the following deployment strategies: ROLLING: When you create a service which
    uses the rolling update (ROLLING) deployment strategy, the Amazon ECS service scheduler replaces the currently
    running tasks with new tasks. The number of tasks that Amazon ECS adds or removes from the service during a rolling
    update is controlled by the service de"""


class DeploymentControllerDict(TypedDict):
    type_: TypeDeploymentControllerOrStr
