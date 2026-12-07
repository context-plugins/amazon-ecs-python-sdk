from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scope import ScopeOrStr


class DockerVolumeConfiguration(SdkBaseModel):
    scope: Optional[ScopeOrStr] = UNSET
    """The scope for the Docker volume that determines its lifecycle. Docker volumes that are scoped to a task are
    automatically provisioned when the task starts and destroyed when the task stops. Docker volumes that are scoped as
    shared persist after the task stops."""

    autoprovision: Optional[bool] = UNSET
    """If this value is true, the Docker volume is created if it doesn't already exist. This field is only used if the
    scope is shared."""

    driver: Optional[str] = UNSET
    """The Docker volume driver to use. The driver value must match the driver name provided by Docker because it is
    used for task placement. If the driver was installed using the Docker plugin CLI, use docker plugin ls to retrieve
    the driver name from your container instance. If the driver was installed using another method, use Docker plugin
    discovery to retrieve the driver name. This parameter maps to Driver in the docker container create command and the
    xxdriver option to docker volume create."""

    driver_opts: Optional[dict[str, str]] = Field(default=UNSET, alias="driverOpts")
    """A map of Docker driver-specific options passed through. This parameter maps to DriverOpts in the docker
    create-volume command and the xxopt option to docker volume create."""

    labels: Optional[dict[str, str]] = UNSET
    """Custom metadata to add to your Docker volume. This parameter maps to Labels in the docker container create
    command and the xxlabel option to docker volume create."""


class DockerVolumeConfigurationDict(TypedDict):
    scope: NotRequired[ScopeOrStr]
    autoprovision: NotRequired[bool]
    driver: NotRequired[str]
    driver_opts: NotRequired[dict[str, str]]
    labels: NotRequired[dict[str, str]]
