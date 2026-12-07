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
from ..errors.deregister_container_instance_error import (
    DeregisterContainerInstanceErrorBody,
    deregister_container_instance_error_mapper,
)
from ..errors.describe_container_instances_error import (
    DescribeContainerInstancesErrorBody,
    describe_container_instances_error_mapper,
)
from ..errors.list_container_instances_error import (
    ListContainerInstancesErrorBody,
    list_container_instances_error_mapper,
)
from ..errors.register_container_instance_error import (
    RegisterContainerInstanceErrorBody,
    register_container_instance_error_mapper,
)
from ..models.enums.x_amz_target_amazon_ec2_container_service_container_instances_api import (
    XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr,
)
from ..models.enums.x_amz_target_describe_container_instances import XAmzTargetDescribeContainerInstancesOrStr
from ..models.enums.x_amz_target_list_container_instances import XAmzTargetListContainerInstancesOrStr
from ..models.enums.x_amz_target_register_container_instance import XAmzTargetRegisterContainerInstanceOrStr
from ..server.server import Server


class ContainerInstances:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContainerInstancesWithRawResponse(client, server, auth)

    def deregister_container_instance(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters an Amazon ECS container instance from the specified cluster. This instance is no longer available
        to run tasks. If you intend to use the container instance for some other purpose after deregistration, we
        recommend that you stop all of the tasks running on the container instance before deregistration. That prevents
        any orphaned tasks from consuming resources. Deregistering a container instance removes the instance from a
        cluster, but it doesn't terminate the EC2 instance. If you are finished using the instance, be sure to terminate
        it in the Amazon EC2 console to stop billing. If you terminate a running container instance, Amazon ECS
        automatically deregisters the instance from your cluster (stopped container instances or instances with
        disconnected agents aren't automatically deregistered when terminated).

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
            self._with_raw_response.deregister_container_instance(x_amz_target, request_options=request_options)
        )

    def describe_container_instances(
        self,
        x_amz_target: XAmzTargetDescribeContainerInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more container instances. Returns metadata about each container instance requested.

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
            self._with_raw_response.describe_container_instances(x_amz_target, request_options=request_options)
        )

    def list_container_instances(
        self,
        x_amz_target: XAmzTargetListContainerInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of container instances in a specified cluster. You can filter the results of a
        ListContainerInstances operation with cluster query language statements inside the filter parameter. For more
        information, see Cluster Query Language in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_container_instances(x_amz_target, request_options=request_options))

    def register_container_instance(
        self,
        x_amz_target: XAmzTargetRegisterContainerInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.
        Registers an EC2 instance into the specified cluster. This instance becomes available to place containers on.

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
            self._with_raw_response.register_container_instance(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ContainerInstancesWithRawResponse:
        return self._with_raw_response


class AsyncContainerInstances:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContainerInstancesWithRawResponse(client, server, auth)

    async def deregister_container_instance(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters an Amazon ECS container instance from the specified cluster. This instance is no longer available
        to run tasks. If you intend to use the container instance for some other purpose after deregistration, we
        recommend that you stop all of the tasks running on the container instance before deregistration. That prevents
        any orphaned tasks from consuming resources. Deregistering a container instance removes the instance from a
        cluster, but it doesn't terminate the EC2 instance. If you are finished using the instance, be sure to terminate
        it in the Amazon EC2 console to stop billing. If you terminate a running container instance, Amazon ECS
        automatically deregisters the instance from your cluster (stopped container instances or instances with
        disconnected agents aren't automatically deregistered when terminated).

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
            await self._with_raw_response.deregister_container_instance(x_amz_target, request_options=request_options)
        )

    async def describe_container_instances(
        self,
        x_amz_target: XAmzTargetDescribeContainerInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more container instances. Returns metadata about each container instance requested.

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
            await self._with_raw_response.describe_container_instances(x_amz_target, request_options=request_options)
        )

    async def list_container_instances(
        self,
        x_amz_target: XAmzTargetListContainerInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of container instances in a specified cluster. You can filter the results of a
        ListContainerInstances operation with cluster query language statements inside the filter parameter. For more
        information, see Cluster Query Language in the Amazon Elastic Container Service Developer Guide.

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
            await self._with_raw_response.list_container_instances(x_amz_target, request_options=request_options)
        )

    async def register_container_instance(
        self,
        x_amz_target: XAmzTargetRegisterContainerInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.
        Registers an EC2 instance into the specified cluster. This instance becomes available to place containers on.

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
            await self._with_raw_response.register_container_instance(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncContainerInstancesWithRawResponse:
        return self._with_raw_response


class ContainerInstancesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_container_instance(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterContainerInstanceErrorBody]:
        """Deregisters an Amazon ECS container instance from the specified cluster. This instance is no longer available
        to run tasks. If you intend to use the container instance for some other purpose after deregistration, we
        recommend that you stop all of the tasks running on the container instance before deregistration. That prevents
        any orphaned tasks from consuming resources. Deregistering a container instance removes the instance from a
        cluster, but it doesn't terminate the EC2 instance. If you are finished using the instance, be sure to terminate
        it in the Amazon EC2 console to stop billing. If you terminate a running container instance, Amazon ECS
        automatically deregisters the instance from your cluster (stopped container instances or instances with
        disconnected agents aren't automatically deregistered when terminated).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterContainerInstance"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_container_instance_error_mapper,
            request_options=request_options,
        )

    def describe_container_instances(
        self,
        x_amz_target: XAmzTargetDescribeContainerInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContainerInstancesErrorBody]:
        """Describes one or more container instances. Returns metadata about each container instance requested.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContainerInstances"),
            headers=[
                param[XAmzTargetDescribeContainerInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_container_instances_error_mapper,
            request_options=request_options,
        )

    def list_container_instances(
        self,
        x_amz_target: XAmzTargetListContainerInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContainerInstancesErrorBody]:
        """Returns a list of container instances in a specified cluster. You can filter the results of a
        ListContainerInstances operation with cluster query language statements inside the filter parameter. For more
        information, see Cluster Query Language in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContainerInstances"),
            headers=[
                param[XAmzTargetListContainerInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_container_instances_error_mapper,
            request_options=request_options,
        )

    def register_container_instance(
        self,
        x_amz_target: XAmzTargetRegisterContainerInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterContainerInstanceErrorBody]:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.
        Registers an EC2 instance into the specified cluster. This instance becomes available to place containers on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterContainerInstance"),
            headers=[
                param[XAmzTargetRegisterContainerInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_container_instance_error_mapper,
            request_options=request_options,
        )


class AsyncContainerInstancesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def deregister_container_instance(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterContainerInstanceErrorBody]:
        """Deregisters an Amazon ECS container instance from the specified cluster. This instance is no longer available
        to run tasks. If you intend to use the container instance for some other purpose after deregistration, we
        recommend that you stop all of the tasks running on the container instance before deregistration. That prevents
        any orphaned tasks from consuming resources. Deregistering a container instance removes the instance from a
        cluster, but it doesn't terminate the EC2 instance. If you are finished using the instance, be sure to terminate
        it in the Amazon EC2 console to stop billing. If you terminate a running container instance, Amazon ECS
        automatically deregisters the instance from your cluster (stopped container instances or instances with
        disconnected agents aren't automatically deregistered when terminated).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterContainerInstance"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_container_instance_error_mapper,
            request_options=request_options,
        )

    async def describe_container_instances(
        self,
        x_amz_target: XAmzTargetDescribeContainerInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContainerInstancesErrorBody]:
        """Describes one or more container instances. Returns metadata about each container instance requested.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContainerInstances"),
            headers=[
                param[XAmzTargetDescribeContainerInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_container_instances_error_mapper,
            request_options=request_options,
        )

    async def list_container_instances(
        self,
        x_amz_target: XAmzTargetListContainerInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContainerInstancesErrorBody]:
        """Returns a list of container instances in a specified cluster. You can filter the results of a
        ListContainerInstances operation with cluster query language statements inside the filter parameter. For more
        information, see Cluster Query Language in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContainerInstances"),
            headers=[
                param[XAmzTargetListContainerInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_container_instances_error_mapper,
            request_options=request_options,
        )

    async def register_container_instance(
        self,
        x_amz_target: XAmzTargetRegisterContainerInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterContainerInstanceErrorBody]:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.
        Registers an EC2 instance into the specified cluster. This instance becomes available to place containers on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterContainerInstance"),
            headers=[
                param[XAmzTargetRegisterContainerInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_container_instance_error_mapper,
            request_options=request_options,
        )
