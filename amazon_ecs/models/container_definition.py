from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_dependency import ContainerDependency, ContainerDependencyDict
from .container_restart_policy import ContainerRestartPolicy, ContainerRestartPolicyDict
from .enums.version_consistency import VersionConsistencyOrStr
from .environment_file import EnvironmentFile, EnvironmentFileDict
from .firelens_configuration_amazon_ec2_container_service_task_definitions_api import (
    FirelensConfigurationAmazonEc2ContainerServiceTaskDefinitionsApi,
    FirelensConfigurationAmazonEc2ContainerServiceTaskDefinitionsApiDict,
)
from .health_check import HealthCheck, HealthCheckDict
from .host_entry import HostEntry, HostEntryDict
from .key_value_pair import KeyValuePair, KeyValuePairDict
from .linux_parameters import LinuxParameters, LinuxParametersDict
from .log_configuration import LogConfiguration, LogConfigurationDict
from .mount_point import MountPoint, MountPointDict
from .port_mapping import PortMapping, PortMappingDict
from .repository_credentials import RepositoryCredentials, RepositoryCredentialsDict
from .resource_requirement import ResourceRequirement, ResourceRequirementDict
from .secret import Secret, SecretDict
from .system_control import SystemControl, SystemControlDict
from .ulimit import Ulimit, UlimitDict
from .volume_from import VolumeFrom, VolumeFromDict


class ContainerDefinition(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of a container. If you're linking multiple containers together in a task definition, the name of one
    container can be entered in the links of another container to connect the containers. Up to 255 letters (uppercase
    and lowercase), numbers, underscores, and hyphens are allowed. This parameter maps to name in the docker container
    create command and the --name option to docker run."""

    image: Optional[str] = UNSET
    """The image used to start a container. This string is passed directly to the Docker daemon. By default, images in
    the Docker Hub registry are available. Other repositories are specified with either repository-url/image:tag or
    repository-url/image@digest . For images using tags (repository-url/image:tag), up to 255 characters total are
    allowed, including letters (uppercase and lowercase), numbers, hyphens, underscores, colons, periods, forward
    slashes, and number signs (#). For images using digests (repository-url/image@digest), the 255 character limit
    applies only to the repository URL and image"""

    repository_credentials: Optional[RepositoryCredentials] = Field(default=UNSET, alias="repositoryCredentials")
    cpu: Optional[int] = UNSET
    """The number of cpu units reserved for the container. This parameter maps to CpuShares in the docker container
    create command and the --cpu-shares option to docker run. This field is optional for tasks using the Fargate launch
    type, and the only requirement is that the total amount of CPU reserved for all containers within a task be lower
    than the task-level cpu value. You can determine the number of CPU units that are available per EC2 instance type by
    multiplying the vCPUs listed for that instance type on the Amazon EC2 Instances detail page by 1,024. Linux
    containers share unallocated CPU uni"""

    memory: Optional[int] = UNSET
    """The amount (in MiB) of memory to present to the container. If your container attempts to exceed the memory
    specified here, the container is killed. The total amount of memory reserved for all containers within a task must
    be lower than the task memory value, if one is specified. This parameter maps to Memory in the docker container
    create command and the --memory option to docker run. If using the Fargate launch type, this parameter is optional.
    If using the EC2 launch type, you must specify either a task-level memory value or a container-level memory value.
    If you specify both a container-lev"""

    memory_reservation: Optional[int] = Field(default=UNSET, alias="memoryReservation")
    """The soft limit (in MiB) of memory to reserve for the container. When system memory is under heavy contention,
    Docker attempts to keep the container memory to this soft limit. However, your container can consume more memory
    when it needs to, up to either the hard limit specified with the memory parameter (if applicable), or all of the
    available memory on the container instance, whichever comes first. This parameter maps to MemoryReservation in the
    docker container create command and the --memory-reservation option to docker run. If a task-level memory value is
    not specified, you must specify a"""

    links: Optional[list[str]] = UNSET
    """The links parameter allows containers to communicate with each other without the need for port mappings. This
    parameter is only supported if the network mode of a task definition is bridge. The name:internalName construct is
    analogous to name:alias in Docker links. Up to 255 letters (uppercase and lowercase), numbers, underscores, and
    hyphens are allowed.. This parameter maps to Links in the docker container create command and the --link option to
    docker run. This parameter is not supported for Windows containers. Containers that are collocated on a single
    container instance may be able to com"""

    port_mappings: Optional[list[PortMapping]] = Field(default=UNSET, alias="portMappings")
    """The list of port mappings for the container. Port mappings allow containers to access ports on the host container
    instance to send or receive traffic. For task definitions that use the awsvpc network mode, only specify the
    containerPort. The hostPort can be left blank or it must be the same value as the containerPort. Port mappings on
    Windows use the NetNAT gateway address rather than localhost. There's no loopback for port mappings on Windows, so
    you can't access a container's mapped port from the host itself. This parameter maps to PortBindings in the docker
    container create command and the"""

    essential: Optional[bool] = UNSET
    """If the essential parameter of a container is marked as true, and that container fails or stops for any reason,
    all other containers that are part of the task are stopped. If the essential parameter of a container is marked as
    false, its failure doesn't affect the rest of the containers in a task. If this parameter is omitted, a container is
    assumed to be essential. All tasks must have at least one essential container. If you have an application that's
    composed of multiple containers, group containers that are used for a common purpose into components, and separate
    the different components into"""

    restart_policy: Optional[ContainerRestartPolicy] = Field(default=UNSET, alias="restartPolicy")
    entry_point: Optional[list[str]] = Field(default=UNSET, alias="entryPoint")
    """Early versions of the Amazon ECS container agent don't properly handle entryPoint parameters. If you have
    problems using entryPoint, update your container agent or enter your commands and arguments as command array items
    instead. The entry point that's passed to the container. This parameter maps to Entrypoint in the docker container
    create command and the --entrypoint option to docker run."""

    command: Optional[list[str]] = UNSET
    """The command that's passed to the container. This parameter maps to Cmd in the docker container create command and
    the COMMAND parameter to docker run. If there are multiple arguments, each argument is a separated string in the
    array."""

    environment: Optional[list[KeyValuePair]] = UNSET
    """The environment variables to pass to a container. This parameter maps to Env in the docker container create
    command and the --env option to docker run. We don't recommend that you use plaintext environment variables for
    sensitive information, such as credential data."""

    environment_files: Optional[list[EnvironmentFile]] = Field(default=UNSET, alias="environmentFiles")
    """A list of files containing the environment variables to pass to a container. This parameter maps to the
    --env-file option to docker run. You can specify up to ten environment files. The file must have a .env file
    extension. Each line in an environment file contains an environment variable in VARIABLE=VALUE format. Lines
    beginning with # are treated as comments and are ignored. If there are environment variables specified using the
    environment parameter in a container definition, they take precedence over the variables contained within an
    environment file. If multiple environment files are spec"""

    mount_points: Optional[list[MountPoint]] = Field(default=UNSET, alias="mountPoints")
    """The mount points for data volumes in your container. This parameter maps to Volumes in the docker container
    create command and the --volume option to docker run. Windows containers can mount whole directories on the same
    drive as $env:ProgramData. Windows containers can't mount directories on a different drive, and mount point can't be
    across drives."""

    volumes_from: Optional[list[VolumeFrom]] = Field(default=UNSET, alias="volumesFrom")
    """Data volumes to mount from another container. This parameter maps to VolumesFrom in the docker container create
    command and the --volumes-from option to docker run."""

    linux_parameters: Optional[LinuxParameters] = Field(default=UNSET, alias="linuxParameters")
    secrets: Optional[list[Secret]] = UNSET
    """The secrets to pass to the container. For more information, see Specifying Sensitive Data in the Amazon Elastic
    Container Service Developer Guide."""

    depends_on: Optional[list[ContainerDependency]] = Field(default=UNSET, alias="dependsOn")
    """The dependencies defined for container startup and shutdown. A container can contain multiple dependencies on
    other containers in a task definition. When a dependency is defined for container startup, for container shutdown it
    is reversed. For tasks using the EC2 launch type, the container instances require at least version 1.26.0 of the
    container agent to turn on container dependencies. However, we recommend using the latest container agent version.
    For information about checking your agent version and updating to the latest version, see Updating the Amazon ECS
    Container Agent in the Amazon E"""

    start_timeout: Optional[int] = Field(default=UNSET, alias="startTimeout")
    """Time duration (in seconds) to wait before giving up on resolving dependencies for a container. For example, you
    specify two containers in a task definition with containerA having a dependency on containerB reaching a COMPLETE,
    SUCCESS, or HEALTHY status. If a startTimeout value is specified for containerB and it doesn't reach the desired
    status within that time then containerA gives up and not start. This results in the task transitioning to a STOPPED
    state. When the ECS_CONTAINER_START_TIMEOUT container agent configuration variable is used, it's enforced
    independently from this start timeout"""

    stop_timeout: Optional[int] = Field(default=UNSET, alias="stopTimeout")
    """Time duration (in seconds) to wait before the container is forcefully killed if it doesn't exit normally on its
    own. For tasks using the Fargate launch type, the task or service requires the following platforms: Linux platform
    version 1.3.0 or later. Windows platform version 1.0.0 or later. For tasks that use the Fargate launch type, the max
    stop timeout value is 120 seconds and if the parameter is not specified, the default value of 30 seconds is used.
    For tasks that use the EC2 launch type, if the stopTimeout parameter isn't specified, the value set for the Amazon
    ECS container agent configu"""

    version_consistency: Optional[VersionConsistencyOrStr] = Field(default=UNSET, alias="versionConsistency")
    """Specifies whether Amazon ECS will resolve the container image tag provided in the container definition to an
    image digest. By default, the value is enabled. If you set the value for a container as disabled, Amazon ECS will
    not resolve the provided container image tag to a digest and will use the original image URI specified in the
    container definition for deployment. For more information about container image resolution, see Container image
    resolution in the Amazon ECS Developer Guide."""

    hostname: Optional[str] = UNSET
    """The hostname to use for your container. This parameter maps to Hostname in the docker container create command
    and the --hostname option to docker run. The hostname parameter is not supported if you're using the awsvpc network
    mode."""

    user: Optional[str] = UNSET
    """The user to use inside the container. This parameter maps to User in the docker container create command and the
    --user option to docker run. When running tasks using the host network mode, don't run containers using the root
    user (UID 0). We recommend using a non-root user for better security. You can specify the user using the following
    formats. If specifying a UID or GID, you must specify it as a positive integer. user user:group uid uid:gid user:gid
    uid:group This parameter is not supported for Windows containers."""

    working_directory: Optional[str] = Field(default=UNSET, alias="workingDirectory")
    """The working directory to run commands inside the container in. This parameter maps to WorkingDir in the docker
    container create command and the --workdir option to docker run."""

    disable_networking: Optional[bool] = Field(default=UNSET, alias="disableNetworking")
    """When this parameter is true, networking is off within the container. This parameter maps to NetworkDisabled in
    the docker container create command. This parameter is not supported for Windows containers."""

    privileged: Optional[bool] = UNSET
    """When this parameter is true, the container is given elevated privileges on the host container instance (similar
    to the root user). This parameter maps to Privileged in the docker container create command and the --privileged
    option to docker run This parameter is not supported for Windows containers or tasks run on Fargate."""

    readonly_root_filesystem: Optional[bool] = Field(default=UNSET, alias="readonlyRootFilesystem")
    """When this parameter is true, the container is given read-only access to its root file system. This parameter maps
    to ReadonlyRootfs in the docker container create command and the --read-only option to docker run. This parameter is
    not supported for Windows containers."""

    dns_servers: Optional[list[str]] = Field(default=UNSET, alias="dnsServers")
    """A list of DNS servers that are presented to the container. This parameter maps to Dns in the docker container
    create command and the --dns option to docker run. This parameter is not supported for Windows containers."""

    dns_search_domains: Optional[list[str]] = Field(default=UNSET, alias="dnsSearchDomains")
    """A list of DNS search domains that are presented to the container. This parameter maps to DnsSearch in the docker
    container create command and the --dns-search option to docker run. This parameter is not supported for Windows
    containers."""

    extra_hosts: Optional[list[HostEntry]] = Field(default=UNSET, alias="extraHosts")
    """A list of hostnames and IP address mappings to append to the /etc/hosts file on the container. This parameter
    maps to ExtraHosts in the docker container create command and the --add-host option to docker run. This parameter
    isn't supported for Windows containers or tasks that use the awsvpc network mode."""

    docker_security_options: Optional[list[str]] = Field(default=UNSET, alias="dockerSecurityOptions")
    """A list of strings to provide custom configuration for multiple security systems. This field isn't valid for
    containers in tasks using the Fargate launch type. For Linux tasks on EC2, this parameter can be used to reference
    custom labels for SELinux and AppArmor multi-level security systems. For any tasks on EC2, this parameter can be
    used to reference a credential spec file that configures a container for Active Directory authentication. For more
    information, see Using gMSAs for Windows Containers and Using gMSAs for Linux Containers in the Amazon Elastic
    Container Service Developer Guide. Thi"""

    interactive: Optional[bool] = UNSET
    """When this parameter is true, you can deploy containerized applications that require stdin or a tty to be
    allocated. This parameter maps to OpenStdin in the docker container create command and the --interactive option to
    docker run."""

    pseudo_terminal: Optional[bool] = Field(default=UNSET, alias="pseudoTerminal")
    """When this parameter is true, a TTY is allocated. This parameter maps to Tty in the docker container create
    command and the --tty option to docker run."""

    docker_labels: Optional[dict[str, str]] = Field(default=UNSET, alias="dockerLabels")
    """A key/value map of labels to add to the container. This parameter maps to Labels in the docker container create
    command and the --label option to docker run. This parameter requires version 1.18 of the Docker Remote API or
    greater on your container instance. To check the Docker Remote API version on your container instance, log in to
    your container instance and run the following command: sudo docker version --format '{{.Server.APIVersion}}'"""

    ulimits: Optional[list[Ulimit]] = UNSET
    """A list of ulimits to set in the container. If a ulimit value is specified in a task definition, it overrides the
    default values set by Docker. This parameter maps to Ulimits in the docker container create command and the --ulimit
    option to docker run. Valid naming values are displayed in the Ulimit data type. Amazon ECS tasks hosted on Fargate
    use the default resource limit values set by the operating system with the exception of the nofile resource limit
    parameter which Fargate overrides. The nofile resource limit sets a restriction on the number of open files that a
    container can use. The de"""

    log_configuration: Optional[LogConfiguration] = Field(default=UNSET, alias="logConfiguration")
    health_check: Optional[HealthCheck] = Field(default=UNSET, alias="healthCheck")
    system_controls: Optional[list[SystemControl]] = Field(default=UNSET, alias="systemControls")
    """A list of namespaced kernel parameters to set in the container. This parameter maps to Sysctls in the docker
    container create command and the --sysctl option to docker run. For example, you can configure
    net.ipv4.tcp_keepalive_time setting to maintain longer lived connections."""

    resource_requirements: Optional[list[ResourceRequirement]] = Field(default=UNSET, alias="resourceRequirements")
    """The type and amount of a resource to assign to a container. The supported resources are GPUs and Neuron
    devices."""

    firelens_configuration: Optional[FirelensConfigurationAmazonEc2ContainerServiceTaskDefinitionsApi] = Field(
        default=UNSET, alias="firelensConfiguration"
    )
    credential_specs: Optional[list[str]] = Field(default=UNSET, alias="credentialSpecs")
    """A list of ARNs in SSM or Amazon S3 to a credential spec (CredSpec) file that configures the container for Active
    Directory authentication. We recommend that you use this parameter instead of the dockerSecurityOptions. The maximum
    number of ARNs is 1. There are two formats for each ARN. credentialspecdomainless:MyARN You use
    credentialspecdomainless:MyARN to provide a CredSpec with an additional section for a secret in Secrets Manager. You
    provide the login credentials to the domain in the secret. Each task that runs on any container instance can join
    different domains. You can use this format"""


class ContainerDefinitionDict(TypedDict):
    name: NotRequired[str]
    image: NotRequired[str]
    repository_credentials: NotRequired[RepositoryCredentialsDict]
    cpu: NotRequired[int]
    memory: NotRequired[int]
    memory_reservation: NotRequired[int]
    links: NotRequired[list[str]]
    port_mappings: NotRequired[list[PortMappingDict]]
    essential: NotRequired[bool]
    restart_policy: NotRequired[ContainerRestartPolicyDict]
    entry_point: NotRequired[list[str]]
    command: NotRequired[list[str]]
    environment: NotRequired[list[KeyValuePairDict]]
    environment_files: NotRequired[list[EnvironmentFileDict]]
    mount_points: NotRequired[list[MountPointDict]]
    volumes_from: NotRequired[list[VolumeFromDict]]
    linux_parameters: NotRequired[LinuxParametersDict]
    secrets: NotRequired[list[SecretDict]]
    depends_on: NotRequired[list[ContainerDependencyDict]]
    start_timeout: NotRequired[int]
    stop_timeout: NotRequired[int]
    version_consistency: NotRequired[VersionConsistencyOrStr]
    hostname: NotRequired[str]
    user: NotRequired[str]
    working_directory: NotRequired[str]
    disable_networking: NotRequired[bool]
    privileged: NotRequired[bool]
    readonly_root_filesystem: NotRequired[bool]
    dns_servers: NotRequired[list[str]]
    dns_search_domains: NotRequired[list[str]]
    extra_hosts: NotRequired[list[HostEntryDict]]
    docker_security_options: NotRequired[list[str]]
    interactive: NotRequired[bool]
    pseudo_terminal: NotRequired[bool]
    docker_labels: NotRequired[dict[str, str]]
    ulimits: NotRequired[list[UlimitDict]]
    log_configuration: NotRequired[LogConfigurationDict]
    health_check: NotRequired[HealthCheckDict]
    system_controls: NotRequired[list[SystemControlDict]]
    resource_requirements: NotRequired[list[ResourceRequirementDict]]
    firelens_configuration: NotRequired[FirelensConfigurationAmazonEc2ContainerServiceTaskDefinitionsApiDict]
    credential_specs: NotRequired[list[str]]
