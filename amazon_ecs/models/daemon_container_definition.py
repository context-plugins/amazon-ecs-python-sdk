from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_dependency import ContainerDependency, ContainerDependencyDict
from .container_restart_policy import ContainerRestartPolicy, ContainerRestartPolicyDict
from .daemon_linux_parameters import DaemonLinuxParameters, DaemonLinuxParametersDict
from .environment_file import EnvironmentFile, EnvironmentFileDict
from .firelens_configuration import FirelensConfiguration, FirelensConfigurationDict
from .health_check import HealthCheck, HealthCheckDict
from .key_value_pair import KeyValuePair, KeyValuePairDict
from .log_configuration import LogConfiguration, LogConfigurationDict
from .mount_point import MountPoint, MountPointDict
from .repository_credentials import RepositoryCredentials, RepositoryCredentialsDict
from .secret import Secret, SecretDict
from .system_control import SystemControl, SystemControlDict
from .ulimit import Ulimit, UlimitDict


class DaemonContainerDefinition(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the container. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are
    allowed."""

    image: str
    """The image used to start the container. This string is passed directly to the Docker daemon. Images in the Docker
    Hub registry are available by default. Other repositories are specified with either repository-url/image:tag or
    repository-url/image@digest ."""

    memory: Optional[int] = UNSET
    """The amount (in MiB) of memory to present to the container. If the container attempts to exceed the memory
    specified here, the container is killed."""

    memory_reservation: Optional[int] = Field(default=UNSET, alias="memoryReservation")
    """The soft limit (in MiB) of memory to reserve for the container."""

    repository_credentials: Optional[RepositoryCredentials] = Field(default=UNSET, alias="repositoryCredentials")
    health_check: Optional[HealthCheck] = Field(default=UNSET, alias="healthCheck")
    cpu: Optional[int] = UNSET
    """The number of cpu units reserved for the container."""

    essential: Optional[bool] = UNSET
    """If the essential parameter of a container is marked as true, and that container fails or stops for any reason,
    all other containers that are part of the task are stopped."""

    entry_point: Optional[list[str]] = Field(default=UNSET, alias="entryPoint")
    """The entry point that's passed to the container."""

    command: Optional[list[str]] = UNSET
    """The command that's passed to the container."""

    working_directory: Optional[str] = Field(default=UNSET, alias="workingDirectory")
    """The working directory to run commands inside the container in."""

    environment_files: Optional[list[EnvironmentFile]] = Field(default=UNSET, alias="environmentFiles")
    """A list of files containing the environment variables to pass to a container."""

    environment: Optional[list[KeyValuePair]] = UNSET
    """The environment variables to pass to a container."""

    secrets: Optional[list[Secret]] = UNSET
    """The secrets to pass to the container."""

    readonly_root_filesystem: Optional[bool] = Field(default=UNSET, alias="readonlyRootFilesystem")
    """When this parameter is true, the container is given read-only access to its root file system."""

    mount_points: Optional[list[MountPoint]] = Field(default=UNSET, alias="mountPoints")
    """The mount points for data volumes in your container."""

    log_configuration: Optional[LogConfiguration] = Field(default=UNSET, alias="logConfiguration")
    firelens_configuration: Optional[FirelensConfiguration] = Field(default=UNSET, alias="firelensConfiguration")
    privileged: Optional[bool] = UNSET
    """When this parameter is true, the container is given elevated privileges on the host container instance (similar
    to the root user)."""

    user: Optional[str] = UNSET
    """The user to use inside the container."""

    ulimits: Optional[list[Ulimit]] = UNSET
    """A list of ulimits to set in the container."""

    linux_parameters: Optional[DaemonLinuxParameters] = Field(default=UNSET, alias="linuxParameters")
    depends_on: Optional[list[ContainerDependency]] = Field(default=UNSET, alias="dependsOn")
    """The dependencies defined for container startup and shutdown. A container can contain multiple dependencies on
    other containers in a task definition."""

    start_timeout: Optional[int] = Field(default=UNSET, alias="startTimeout")
    """Time duration (in seconds) to wait before giving up on resolving dependencies for a container."""

    stop_timeout: Optional[int] = Field(default=UNSET, alias="stopTimeout")
    """Time duration (in seconds) to wait before the container is forcefully killed if it doesn't exit normally on its
    own."""

    system_controls: Optional[list[SystemControl]] = Field(default=UNSET, alias="systemControls")
    """A list of namespaced kernel parameters to set in the container."""

    interactive: Optional[bool] = UNSET
    """When this parameter is true, you can deploy containerized applications that require stdin or a tty to be
    allocated."""

    pseudo_terminal: Optional[bool] = Field(default=UNSET, alias="pseudoTerminal")
    """When this parameter is true, a TTY is allocated."""

    restart_policy: Optional[ContainerRestartPolicy] = Field(default=UNSET, alias="restartPolicy")


class DaemonContainerDefinitionDict(TypedDict):
    name: NotRequired[str]
    image: str
    memory: NotRequired[int]
    memory_reservation: NotRequired[int]
    repository_credentials: NotRequired[RepositoryCredentialsDict]
    health_check: NotRequired[HealthCheckDict]
    cpu: NotRequired[int]
    essential: NotRequired[bool]
    entry_point: NotRequired[list[str]]
    command: NotRequired[list[str]]
    working_directory: NotRequired[str]
    environment_files: NotRequired[list[EnvironmentFileDict]]
    environment: NotRequired[list[KeyValuePairDict]]
    secrets: NotRequired[list[SecretDict]]
    readonly_root_filesystem: NotRequired[bool]
    mount_points: NotRequired[list[MountPointDict]]
    log_configuration: NotRequired[LogConfigurationDict]
    firelens_configuration: NotRequired[FirelensConfigurationDict]
    privileged: NotRequired[bool]
    user: NotRequired[str]
    ulimits: NotRequired[list[UlimitDict]]
    linux_parameters: NotRequired[DaemonLinuxParametersDict]
    depends_on: NotRequired[list[ContainerDependencyDict]]
    start_timeout: NotRequired[int]
    stop_timeout: NotRequired[int]
    system_controls: NotRequired[list[SystemControlDict]]
    interactive: NotRequired[bool]
    pseudo_terminal: NotRequired[bool]
    restart_policy: NotRequired[ContainerRestartPolicyDict]
