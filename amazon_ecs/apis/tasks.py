from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.describe_tasks_error import DescribeTasksErrorBody, describe_tasks_error_mapper
from ..errors.execute_command2_error import ExecuteCommand2ErrorBody, execute_command2_error_mapper
from ..errors.list_tags_for_resource4_error import ListTagsForResource4ErrorBody, list_tags_for_resource4_error_mapper
from ..errors.list_tasks_error import ListTasksErrorBody, list_tasks_error_mapper
from ..errors.run_task_error import RunTaskErrorBody, run_task_error_mapper
from ..errors.start_task_error import StartTaskErrorBody, start_task_error_mapper
from ..errors.stop_task_error import StopTaskErrorBody, stop_task_error_mapper
from ..errors.tag_resource4_error import TagResource4ErrorBody, tag_resource4_error_mapper
from ..errors.untag_resource4_error import UntagResource4ErrorBody, untag_resource4_error_mapper
from ..models.enums.x_amz_target_amazon_ec2_container_service_tasks_api import (
    XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr,
)
from ..models.enums.x_amz_target_describe_tasks import XAmzTargetDescribeTasksOrStr
from ..models.enums.x_amz_target_execute_command import XAmzTargetExecuteCommandOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_run_task import XAmzTargetRunTaskOrStr
from ..models.enums.x_amz_target_start_task import XAmzTargetStartTaskOrStr
from ..models.enums.x_amz_target_stop_task import XAmzTargetStopTaskOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..server.server import Server


class Tasks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TasksWithRawResponse(client, server, auth)

    def describe_tasks(
        self, x_amz_target: XAmzTargetDescribeTasksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes a specified task or tasks. Currently, stopped tasks appear in the returned results for at least one
        hour. If you have tasks with tags, and then delete the cluster, the tagged tasks are returned in the response.
        If you create a new cluster with the same name as the deleted cluster, the tagged tasks are not included in the
        response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_tasks(x_amz_target, request_options=request_options))

    def execute_command2(
        self, x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Runs a command remotely on a container within a task. If you use a condition key in your IAM policy to refine
        the conditions for the policy statement, for example limit the actions to a specific cluster, you receive an
        AccessDeniedException when there is a mismatch between the condition key value and the corresponding parameter
        value. For information about required permissions and considerations, see Using Amazon ECS Exec for debugging in
        the Amazon ECS Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                TargetNotConnectedException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.execute_command2(x_amz_target, request_options=request_options))

    def list_tags_for_resource4(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List the tags for an Amazon ECS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource4(x_amz_target, request_options=request_options))

    def list_tasks(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of tasks. You can filter the results by cluster, task definition family, container instance,
        launch type, what IAM principal started the task, or by the desired status of the task. Recently stopped tasks
        might appear in the returned results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tasks(x_amz_target, request_options=request_options))

    def run_task(
        self, x_amz_target: XAmzTargetRunTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts a new task using the specified task definition. On March 21, 2024, a change was made to resolve the
        task definition revision before authorization. When a task definition revision is not specified, authorization
        will occur using the latest revision of a task definition. Amazon Elastic Inference (EI) is no longer available
        to customers. You can allow Amazon ECS to place tasks for you, or you can customize how Amazon ECS places tasks
        using placement constraints and placement strategies. For more information, see Scheduling Tasks in the Amazon
        Elastic Container Service Developer Guide. Alternatively, you can use StartTask to use your own scheduler or
        place tasks manually on specific container instances. You can attach Amazon EBS volumes to Amazon ECS tasks by
        configuring the volume when creating or updating a service. For more information, see Amazon EBS volumes in the
        Amazon Elastic Container Service Developer Guide. The Amazon ECS API follows an eventual consistency model. This
        is because of the distributed nature of the system supporting the API. This means that the result of an API
        command you run that affects your Amazon ECS resources might not be immediately visible to all

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BlockedException; ClientException; ClusterNotFoundException;
                ConflictException; InvalidParameterException; PlatformTaskDefinitionIncompatibilityException;
                PlatformUnknownException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.run_task(x_amz_target, request_options=request_options))

    def start_task(
        self, x_amz_target: XAmzTargetStartTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts a new task from the specified task definition on the specified container instance or instances. On
        March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task
        definition revision is not specified, authorization will occur using the latest revision of a task definition.
        Amazon Elastic Inference (EI) is no longer available to customers. Alternatively, you can useRunTask to place
        tasks for you. For more information, see Scheduling Tasks in the Amazon Elastic Container Service Developer
        Guide. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when creating or updating
        a service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                NamespaceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_task(x_amz_target, request_options=request_options))

    def stop_task(
        self, x_amz_target: XAmzTargetStopTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops a running task. Any tags associated with the task will be deleted. When you call StopTask on a task,
        the equivalent of docker stop is issued to the containers running in the task. This results in a stop signal
        value and a default 30-second timeout, after which the SIGKILL value is sent and the containers are forcibly
        stopped. This signal can be defined in your container image with the STOPSIGNAL instruction and will default to
        SIGTERM. If the container handles the SIGTERM value gracefully and exits within 30 seconds from receiving it, no
        SIGKILL value is sent. For Windows containers, POSIX signals do not work and runtime stops the container by
        sending a CTRL_SHUTDOWN_EVENT. For more information, see Unable to react to graceful shutdown of (Windows)
        container #25982 on GitHub. The default 30-second timeout can be configured on the Amazon ECS container agent
        with the ECS_CONTAINER_STOP_TIMEOUT variable. For more information, see Amazon ECS Container Agent Configuration
        in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_task(x_amz_target, request_options=request_options))

    def tag_resource4(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags that are
        associated with that resource are deleted as well.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                LimitExceededException; ResourceNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource4(x_amz_target, request_options=request_options))

    def untag_resource4(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ResourceNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource4(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TasksWithRawResponse:
        return self._with_raw_response


class AsyncTasks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTasksWithRawResponse(client, server, auth)

    async def describe_tasks(
        self, x_amz_target: XAmzTargetDescribeTasksOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes a specified task or tasks. Currently, stopped tasks appear in the returned results for at least one
        hour. If you have tasks with tags, and then delete the cluster, the tagged tasks are returned in the response.
        If you create a new cluster with the same name as the deleted cluster, the tagged tasks are not included in the
        response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_tasks(x_amz_target, request_options=request_options))

    async def execute_command2(
        self, x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Runs a command remotely on a container within a task. If you use a condition key in your IAM policy to refine
        the conditions for the policy statement, for example limit the actions to a specific cluster, you receive an
        AccessDeniedException when there is a mismatch between the condition key value and the corresponding parameter
        value. For information about required permissions and considerations, see Using Amazon ECS Exec for debugging in
        the Amazon ECS Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                TargetNotConnectedException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.execute_command2(x_amz_target, request_options=request_options))

    async def list_tags_for_resource4(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """List the tags for an Amazon ECS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource4(x_amz_target, request_options=request_options)
        )

    async def list_tasks(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of tasks. You can filter the results by cluster, task definition family, container instance,
        launch type, what IAM principal started the task, or by the desired status of the task. Recently stopped tasks
        might appear in the returned results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_tasks(x_amz_target, request_options=request_options))

    async def run_task(
        self, x_amz_target: XAmzTargetRunTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Starts a new task using the specified task definition. On March 21, 2024, a change was made to resolve the
        task definition revision before authorization. When a task definition revision is not specified, authorization
        will occur using the latest revision of a task definition. Amazon Elastic Inference (EI) is no longer available
        to customers. You can allow Amazon ECS to place tasks for you, or you can customize how Amazon ECS places tasks
        using placement constraints and placement strategies. For more information, see Scheduling Tasks in the Amazon
        Elastic Container Service Developer Guide. Alternatively, you can use StartTask to use your own scheduler or
        place tasks manually on specific container instances. You can attach Amazon EBS volumes to Amazon ECS tasks by
        configuring the volume when creating or updating a service. For more information, see Amazon EBS volumes in the
        Amazon Elastic Container Service Developer Guide. The Amazon ECS API follows an eventual consistency model. This
        is because of the distributed nature of the system supporting the API. This means that the result of an API
        command you run that affects your Amazon ECS resources might not be immediately visible to all

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BlockedException; ClientException; ClusterNotFoundException;
                ConflictException; InvalidParameterException; PlatformTaskDefinitionIncompatibilityException;
                PlatformUnknownException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.run_task(x_amz_target, request_options=request_options))

    async def start_task(
        self, x_amz_target: XAmzTargetStartTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Starts a new task from the specified task definition on the specified container instance or instances. On
        March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task
        definition revision is not specified, authorization will occur using the latest revision of a task definition.
        Amazon Elastic Inference (EI) is no longer available to customers. Alternatively, you can useRunTask to place
        tasks for you. For more information, see Scheduling Tasks in the Amazon Elastic Container Service Developer
        Guide. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when creating or updating
        a service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                NamespaceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_task(x_amz_target, request_options=request_options))

    async def stop_task(
        self, x_amz_target: XAmzTargetStopTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Stops a running task. Any tags associated with the task will be deleted. When you call StopTask on a task,
        the equivalent of docker stop is issued to the containers running in the task. This results in a stop signal
        value and a default 30-second timeout, after which the SIGKILL value is sent and the containers are forcibly
        stopped. This signal can be defined in your container image with the STOPSIGNAL instruction and will default to
        SIGTERM. If the container handles the SIGTERM value gracefully and exits within 30 seconds from receiving it, no
        SIGKILL value is sent. For Windows containers, POSIX signals do not work and runtime stops the container by
        sending a CTRL_SHUTDOWN_EVENT. For more information, see Unable to react to graceful shutdown of (Windows)
        container #25982 on GitHub. The default 30-second timeout can be configured on the Amazon ECS container agent
        with the ECS_CONTAINER_STOP_TIMEOUT variable. For more information, see Amazon ECS Container Agent Configuration
        in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_task(x_amz_target, request_options=request_options))

    async def tag_resource4(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags that are
        associated with that resource are deleted as well.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                LimitExceededException; ResourceNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource4(x_amz_target, request_options=request_options))

    async def untag_resource4(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ResourceNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource4(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTasksWithRawResponse:
        return self._with_raw_response


class TasksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_tasks(
        self, x_amz_target: XAmzTargetDescribeTasksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTasksErrorBody]:
        """Describes a specified task or tasks. Currently, stopped tasks appear in the returned results for at least one
        hour. If you have tasks with tags, and then delete the cluster, the tagged tasks are returned in the response.
        If you create a new cluster with the same name as the deleted cluster, the tagged tasks are not included in the
        response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTasks"),
            headers=[
                param[XAmzTargetDescribeTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_tasks_error_mapper,
            request_options=request_options,
        )

    def execute_command2(
        self, x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ExecuteCommand2ErrorBody]:
        """Runs a command remotely on a container within a task. If you use a condition key in your IAM policy to refine
        the conditions for the policy statement, for example limit the actions to a specific cluster, you receive an
        AccessDeniedException when there is a mismatch between the condition key value and the corresponding parameter
        value. For information about required permissions and considerations, see Using Amazon ECS Exec for debugging in
        the Amazon ECS Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExecuteCommand"),
            headers=[
                param[XAmzTargetExecuteCommandOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=execute_command2_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource4(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResource4ErrorBody]:
        """List the tags for an Amazon ECS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource4_error_mapper,
            request_options=request_options,
        )

    def list_tasks(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTasksErrorBody]:
        """Returns a list of tasks. You can filter the results by cluster, task definition family, container instance,
        launch type, what IAM principal started the task, or by the desired status of the task. Recently stopped tasks
        might appear in the returned results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTasks"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tasks_error_mapper,
            request_options=request_options,
        )

    def run_task(
        self, x_amz_target: XAmzTargetRunTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RunTaskErrorBody]:
        """Starts a new task using the specified task definition. On March 21, 2024, a change was made to resolve the
        task definition revision before authorization. When a task definition revision is not specified, authorization
        will occur using the latest revision of a task definition. Amazon Elastic Inference (EI) is no longer available
        to customers. You can allow Amazon ECS to place tasks for you, or you can customize how Amazon ECS places tasks
        using placement constraints and placement strategies. For more information, see Scheduling Tasks in the Amazon
        Elastic Container Service Developer Guide. Alternatively, you can use StartTask to use your own scheduler or
        place tasks manually on specific container instances. You can attach Amazon EBS volumes to Amazon ECS tasks by
        configuring the volume when creating or updating a service. For more information, see Amazon EBS volumes in the
        Amazon Elastic Container Service Developer Guide. The Amazon ECS API follows an eventual consistency model. This
        is because of the distributed nature of the system supporting the API. This means that the result of an API
        command you run that affects your Amazon ECS resources might not be immediately visible to all

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RunTask"),
            headers=[
                param[XAmzTargetRunTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=run_task_error_mapper,
            request_options=request_options,
        )

    def start_task(
        self, x_amz_target: XAmzTargetStartTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartTaskErrorBody]:
        """Starts a new task from the specified task definition on the specified container instance or instances. On
        March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task
        definition revision is not specified, authorization will occur using the latest revision of a task definition.
        Amazon Elastic Inference (EI) is no longer available to customers. Alternatively, you can useRunTask to place
        tasks for you. For more information, see Scheduling Tasks in the Amazon Elastic Container Service Developer
        Guide. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when creating or updating
        a service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartTask"),
            headers=[
                param[XAmzTargetStartTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_task_error_mapper,
            request_options=request_options,
        )

    def stop_task(
        self, x_amz_target: XAmzTargetStopTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopTaskErrorBody]:
        """Stops a running task. Any tags associated with the task will be deleted. When you call StopTask on a task,
        the equivalent of docker stop is issued to the containers running in the task. This results in a stop signal
        value and a default 30-second timeout, after which the SIGKILL value is sent and the containers are forcibly
        stopped. This signal can be defined in your container image with the STOPSIGNAL instruction and will default to
        SIGTERM. If the container handles the SIGTERM value gracefully and exits within 30 seconds from receiving it, no
        SIGKILL value is sent. For Windows containers, POSIX signals do not work and runtime stops the container by
        sending a CTRL_SHUTDOWN_EVENT. For more information, see Unable to react to graceful shutdown of (Windows)
        container #25982 on GitHub. The default 30-second timeout can be configured on the Amazon ECS container agent
        with the ECS_CONTAINER_STOP_TIMEOUT variable. For more information, see Amazon ECS Container Agent Configuration
        in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopTask"),
            headers=[
                param[XAmzTargetStopTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_task_error_mapper,
            request_options=request_options,
        )

    def tag_resource4(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResource4ErrorBody]:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags that are
        associated with that resource are deleted as well.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource4_error_mapper,
            request_options=request_options,
        )

    def untag_resource4(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResource4ErrorBody]:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource4_error_mapper,
            request_options=request_options,
        )


class AsyncTasksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_tasks(
        self, x_amz_target: XAmzTargetDescribeTasksOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTasksErrorBody]:
        """Describes a specified task or tasks. Currently, stopped tasks appear in the returned results for at least one
        hour. If you have tasks with tags, and then delete the cluster, the tagged tasks are returned in the response.
        If you create a new cluster with the same name as the deleted cluster, the tagged tasks are not included in the
        response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTasks"),
            headers=[
                param[XAmzTargetDescribeTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_tasks_error_mapper,
            request_options=request_options,
        )

    async def execute_command2(
        self, x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ExecuteCommand2ErrorBody]:
        """Runs a command remotely on a container within a task. If you use a condition key in your IAM policy to refine
        the conditions for the policy statement, for example limit the actions to a specific cluster, you receive an
        AccessDeniedException when there is a mismatch between the condition key value and the corresponding parameter
        value. For information about required permissions and considerations, see Using Amazon ECS Exec for debugging in
        the Amazon ECS Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExecuteCommand"),
            headers=[
                param[XAmzTargetExecuteCommandOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=execute_command2_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource4(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResource4ErrorBody]:
        """List the tags for an Amazon ECS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource4_error_mapper,
            request_options=request_options,
        )

    async def list_tasks(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTasksErrorBody]:
        """Returns a list of tasks. You can filter the results by cluster, task definition family, container instance,
        launch type, what IAM principal started the task, or by the desired status of the task. Recently stopped tasks
        might appear in the returned results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTasks"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tasks_error_mapper,
            request_options=request_options,
        )

    async def run_task(
        self, x_amz_target: XAmzTargetRunTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RunTaskErrorBody]:
        """Starts a new task using the specified task definition. On March 21, 2024, a change was made to resolve the
        task definition revision before authorization. When a task definition revision is not specified, authorization
        will occur using the latest revision of a task definition. Amazon Elastic Inference (EI) is no longer available
        to customers. You can allow Amazon ECS to place tasks for you, or you can customize how Amazon ECS places tasks
        using placement constraints and placement strategies. For more information, see Scheduling Tasks in the Amazon
        Elastic Container Service Developer Guide. Alternatively, you can use StartTask to use your own scheduler or
        place tasks manually on specific container instances. You can attach Amazon EBS volumes to Amazon ECS tasks by
        configuring the volume when creating or updating a service. For more information, see Amazon EBS volumes in the
        Amazon Elastic Container Service Developer Guide. The Amazon ECS API follows an eventual consistency model. This
        is because of the distributed nature of the system supporting the API. This means that the result of an API
        command you run that affects your Amazon ECS resources might not be immediately visible to all

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RunTask"),
            headers=[
                param[XAmzTargetRunTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=run_task_error_mapper,
            request_options=request_options,
        )

    async def start_task(
        self, x_amz_target: XAmzTargetStartTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartTaskErrorBody]:
        """Starts a new task from the specified task definition on the specified container instance or instances. On
        March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task
        definition revision is not specified, authorization will occur using the latest revision of a task definition.
        Amazon Elastic Inference (EI) is no longer available to customers. Alternatively, you can useRunTask to place
        tasks for you. For more information, see Scheduling Tasks in the Amazon Elastic Container Service Developer
        Guide. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when creating or updating
        a service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartTask"),
            headers=[
                param[XAmzTargetStartTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_task_error_mapper,
            request_options=request_options,
        )

    async def stop_task(
        self, x_amz_target: XAmzTargetStopTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopTaskErrorBody]:
        """Stops a running task. Any tags associated with the task will be deleted. When you call StopTask on a task,
        the equivalent of docker stop is issued to the containers running in the task. This results in a stop signal
        value and a default 30-second timeout, after which the SIGKILL value is sent and the containers are forcibly
        stopped. This signal can be defined in your container image with the STOPSIGNAL instruction and will default to
        SIGTERM. If the container handles the SIGTERM value gracefully and exits within 30 seconds from receiving it, no
        SIGKILL value is sent. For Windows containers, POSIX signals do not work and runtime stops the container by
        sending a CTRL_SHUTDOWN_EVENT. For more information, see Unable to react to graceful shutdown of (Windows)
        container #25982 on GitHub. The default 30-second timeout can be configured on the Amazon ECS container agent
        with the ECS_CONTAINER_STOP_TIMEOUT variable. For more information, see Amazon ECS Container Agent Configuration
        in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopTask"),
            headers=[
                param[XAmzTargetStopTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_task_error_mapper,
            request_options=request_options,
        )

    async def tag_resource4(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResource4ErrorBody]:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags that are
        associated with that resource are deleted as well.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource4_error_mapper,
            request_options=request_options,
        )

    async def untag_resource4(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResource4ErrorBody]:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource4_error_mapper,
            request_options=request_options,
        )
