from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.desired_status import DesiredStatusOrStr
from .enums.launch_type_list_tasks_request import LaunchTypeListTasksRequestOrStr


class ListTasksRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster to use when filtering the ListTasks results. If
    you do not specify a cluster, the default cluster is assumed."""

    container_instance: Optional[str] = Field(default=UNSET, alias="containerInstance")
    """The container instance ID or full ARN of the container instance to use when filtering the ListTasks results.
    Specifying a containerInstance limits the results to tasks that belong to that container instance."""

    family: Optional[str] = UNSET
    """The name of the task definition family to use when filtering the ListTasks results. Specifying a family limits
    the results to tasks that belong to that family."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a ListTasks request indicating that more results are available to fulfill the
    request and further calls will be needed. If maxResults was provided, it's possible the number of results to be
    fewer than maxResults. This token should be treated as an opaque identifier that is only used to retrieve the next
    items in a list and not for other programmatic purposes."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of task results that ListTasks returned in paginated output. When this parameter is used,
    ListTasks only returns maxResults results in a single page along with a nextToken response element. The remaining
    results of the initial request can be seen by sending another ListTasks request with the returned nextToken value.
    This value can be between 1 and 100. If this parameter isn't used, then ListTasks returns up to 100 results and a
    nextToken value if applicable."""

    started_by: Optional[str] = Field(default=UNSET, alias="startedBy")
    """The startedBy value to filter the task results with. Specifying a startedBy value limits the results to tasks
    that were started with that value. When you specify startedBy as the filter, it must be the only filter that you
    use."""

    service_name: Optional[str] = Field(default=UNSET, alias="serviceName")
    """The name of the service to use when filtering the ListTasks results. Specifying a serviceName limits the results
    to tasks that belong to that service."""

    desired_status: Optional[DesiredStatusOrStr] = Field(default=UNSET, alias="desiredStatus")
    """The task desired status to use when filtering the ListTasks results. Specifying a desiredStatus of STOPPED limits
    the results to tasks that Amazon ECS has set the desired status to STOPPED. This can be useful for debugging tasks
    that aren't starting properly or have died or finished. The default status filter is RUNNING, which shows tasks that
    Amazon ECS has set the desired status to RUNNING. Although you can filter results based on a desired status of
    PENDING, this doesn't return any results. Amazon ECS never sets the desired status of a task to that value (only a
    task's lastStatus may have a"""

    launch_type: Optional[LaunchTypeListTasksRequestOrStr] = Field(default=UNSET, alias="launchType")
    """The launch type to use when filtering the ListTasks results."""

    daemon_name: Optional[str] = Field(default=UNSET, alias="daemonName")
    """The name of the daemon to use when filtering the ListTasks results. Specifying a daemonName limits the results to
    tasks that belong to that daemon."""


class ListTasksRequestDict(TypedDict):
    cluster: NotRequired[str]
    container_instance: NotRequired[str]
    family: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    started_by: NotRequired[str]
    service_name: NotRequired[str]
    desired_status: NotRequired[DesiredStatusOrStr]
    launch_type: NotRequired[LaunchTypeListTasksRequestOrStr]
    daemon_name: NotRequired[str]
