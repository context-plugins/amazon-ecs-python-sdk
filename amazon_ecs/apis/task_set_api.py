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
from ..errors.create_task_set_error import CreateTaskSetErrorBody, create_task_set_error_mapper
from ..errors.delete_task_set_error import DeleteTaskSetErrorBody, delete_task_set_error_mapper
from ..errors.describe_task_sets_error import DescribeTaskSetsErrorBody, describe_task_sets_error_mapper
from ..errors.update_task_set_error import UpdateTaskSetErrorBody, update_task_set_error_mapper
from ..models.enums.x_amz_target_amazon_ec2_container_service_task_set_api import (
    XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr,
)
from ..models.enums.x_amz_target_delete_task_set import XAmzTargetDeleteTaskSetOrStr
from ..models.enums.x_amz_target_describe_task_sets import XAmzTargetDescribeTaskSetsOrStr
from ..models.enums.x_amz_target_update_task_set import XAmzTargetUpdateTaskSetOrStr
from ..server.server import Server


class TaskSetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TaskSetApiWithRawResponse(client, server, auth)

    def create_task_set(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create a task set in the specified cluster and service. This is used when a service uses the EXTERNAL
        deployment controller type. For more information, see Amazon ECS deployment types in the Amazon Elastic
        Container Service Developer Guide. On March 21, 2024, a change was made to resolve the task definition revision
        before authorization. When a task definition revision is not specified, authorization will occur using the
        latest revision of a task definition. For information about the maximum number of task sets and other quotas,
        see Amazon ECS service quotas in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                LimitExceededException; NamespaceNotFoundException; PlatformTaskDefinitionIncompatibilityException;
                PlatformUnknownException; ServiceNotActiveException; ServiceNotFoundException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_task_set(x_amz_target, request_options=request_options))

    def delete_task_set(
        self, x_amz_target: XAmzTargetDeleteTaskSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified task set within a service. This is used when a service uses the EXTERNAL deployment
        controller type. For more information, see Amazon ECS deployment types in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                LimitExceededException; ServiceNotActiveException; ServiceNotFoundException; TaskSetNotFoundException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_task_set(x_amz_target, request_options=request_options))

    def describe_task_sets(
        self, x_amz_target: XAmzTargetDescribeTaskSetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the task sets in the specified cluster and service. This is used when a service uses the EXTERNAL
        deployment controller type. For more information, see Amazon ECS Deployment Types in the Amazon Elastic
        Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotActiveException; ServiceNotFoundException; UnsupportedFeatureException ServerException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_task_sets(x_amz_target, request_options=request_options))

    def update_task_set(
        self, x_amz_target: XAmzTargetUpdateTaskSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies a task set. This is used when a service uses the EXTERNAL deployment controller type. For more
        information, see Amazon ECS Deployment Types in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                LimitExceededException; ServiceNotActiveException; ServiceNotFoundException; TaskSetNotFoundException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_task_set(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TaskSetApiWithRawResponse:
        return self._with_raw_response


class AsyncTaskSetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTaskSetApiWithRawResponse(client, server, auth)

    async def create_task_set(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create a task set in the specified cluster and service. This is used when a service uses the EXTERNAL
        deployment controller type. For more information, see Amazon ECS deployment types in the Amazon Elastic
        Container Service Developer Guide. On March 21, 2024, a change was made to resolve the task definition revision
        before authorization. When a task definition revision is not specified, authorization will occur using the
        latest revision of a task definition. For information about the maximum number of task sets and other quotas,
        see Amazon ECS service quotas in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                LimitExceededException; NamespaceNotFoundException; PlatformTaskDefinitionIncompatibilityException;
                PlatformUnknownException; ServiceNotActiveException; ServiceNotFoundException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_task_set(x_amz_target, request_options=request_options))

    async def delete_task_set(
        self, x_amz_target: XAmzTargetDeleteTaskSetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified task set within a service. This is used when a service uses the EXTERNAL deployment
        controller type. For more information, see Amazon ECS deployment types in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                LimitExceededException; ServiceNotActiveException; ServiceNotFoundException; TaskSetNotFoundException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_task_set(x_amz_target, request_options=request_options))

    async def describe_task_sets(
        self, x_amz_target: XAmzTargetDescribeTaskSetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes the task sets in the specified cluster and service. This is used when a service uses the EXTERNAL
        deployment controller type. For more information, see Amazon ECS Deployment Types in the Amazon Elastic
        Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotActiveException; ServiceNotFoundException; UnsupportedFeatureException ServerException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_task_sets(x_amz_target, request_options=request_options))

    async def update_task_set(
        self, x_amz_target: XAmzTargetUpdateTaskSetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies a task set. This is used when a service uses the EXTERNAL deployment controller type. For more
        information, see Amazon ECS Deployment Types in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                LimitExceededException; ServiceNotActiveException; ServiceNotFoundException; TaskSetNotFoundException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_task_set(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTaskSetApiWithRawResponse:
        return self._with_raw_response


class TaskSetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_task_set(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTaskSetErrorBody]:
        """Create a task set in the specified cluster and service. This is used when a service uses the EXTERNAL
        deployment controller type. For more information, see Amazon ECS deployment types in the Amazon Elastic
        Container Service Developer Guide. On March 21, 2024, a change was made to resolve the task definition revision
        before authorization. When a task definition revision is not specified, authorization will occur using the
        latest revision of a task definition. For information about the maximum number of task sets and other quotas,
        see Amazon ECS service quotas in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTaskSet"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_task_set_error_mapper,
            request_options=request_options,
        )

    def delete_task_set(
        self, x_amz_target: XAmzTargetDeleteTaskSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTaskSetErrorBody]:
        """Deletes a specified task set within a service. This is used when a service uses the EXTERNAL deployment
        controller type. For more information, see Amazon ECS deployment types in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTaskSet"),
            headers=[
                param[XAmzTargetDeleteTaskSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_task_set_error_mapper,
            request_options=request_options,
        )

    def describe_task_sets(
        self, x_amz_target: XAmzTargetDescribeTaskSetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTaskSetsErrorBody]:
        """Describes the task sets in the specified cluster and service. This is used when a service uses the EXTERNAL
        deployment controller type. For more information, see Amazon ECS Deployment Types in the Amazon Elastic
        Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTaskSets"),
            headers=[
                param[XAmzTargetDescribeTaskSetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_task_sets_error_mapper,
            request_options=request_options,
        )

    def update_task_set(
        self, x_amz_target: XAmzTargetUpdateTaskSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTaskSetErrorBody]:
        """Modifies a task set. This is used when a service uses the EXTERNAL deployment controller type. For more
        information, see Amazon ECS Deployment Types in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTaskSet"),
            headers=[
                param[XAmzTargetUpdateTaskSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_task_set_error_mapper,
            request_options=request_options,
        )


class AsyncTaskSetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_task_set(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTaskSetErrorBody]:
        """Create a task set in the specified cluster and service. This is used when a service uses the EXTERNAL
        deployment controller type. For more information, see Amazon ECS deployment types in the Amazon Elastic
        Container Service Developer Guide. On March 21, 2024, a change was made to resolve the task definition revision
        before authorization. When a task definition revision is not specified, authorization will occur using the
        latest revision of a task definition. For information about the maximum number of task sets and other quotas,
        see Amazon ECS service quotas in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTaskSet"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_task_set_error_mapper,
            request_options=request_options,
        )

    async def delete_task_set(
        self, x_amz_target: XAmzTargetDeleteTaskSetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTaskSetErrorBody]:
        """Deletes a specified task set within a service. This is used when a service uses the EXTERNAL deployment
        controller type. For more information, see Amazon ECS deployment types in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTaskSet"),
            headers=[
                param[XAmzTargetDeleteTaskSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_task_set_error_mapper,
            request_options=request_options,
        )

    async def describe_task_sets(
        self, x_amz_target: XAmzTargetDescribeTaskSetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTaskSetsErrorBody]:
        """Describes the task sets in the specified cluster and service. This is used when a service uses the EXTERNAL
        deployment controller type. For more information, see Amazon ECS Deployment Types in the Amazon Elastic
        Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTaskSets"),
            headers=[
                param[XAmzTargetDescribeTaskSetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_task_sets_error_mapper,
            request_options=request_options,
        )

    async def update_task_set(
        self, x_amz_target: XAmzTargetUpdateTaskSetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTaskSetErrorBody]:
        """Modifies a task set. This is used when a service uses the EXTERNAL deployment controller type. For more
        information, see Amazon ECS Deployment Types in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTaskSet"),
            headers=[
                param[XAmzTargetUpdateTaskSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_task_set_error_mapper,
            request_options=request_options,
        )
