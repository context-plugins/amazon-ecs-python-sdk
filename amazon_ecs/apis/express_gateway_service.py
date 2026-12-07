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
from ..errors.create_express_gateway_service_error import (
    CreateExpressGatewayServiceErrorBody,
    create_express_gateway_service_error_mapper,
)
from ..errors.delete_express_gateway_service_error import (
    DeleteExpressGatewayServiceErrorBody,
    delete_express_gateway_service_error_mapper,
)
from ..errors.describe_express_gateway_service_error import (
    DescribeExpressGatewayServiceErrorBody,
    describe_express_gateway_service_error_mapper,
)
from ..errors.update_express_gateway_service_error import (
    UpdateExpressGatewayServiceErrorBody,
    update_express_gateway_service_error_mapper,
)
from ..models.enums.x_amz_target_amazon_ec2_container_service_express_gateway_service_api import (
    XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr,
)
from ..models.enums.x_amz_target_delete_express_gateway_service import XAmzTargetDeleteExpressGatewayServiceOrStr
from ..models.enums.x_amz_target_describe_express_gateway_service import XAmzTargetDescribeExpressGatewayServiceOrStr
from ..models.enums.x_amz_target_update_express_gateway_service import XAmzTargetUpdateExpressGatewayServiceOrStr
from ..server.server import Server


class ExpressGatewayService:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExpressGatewayServiceWithRawResponse(client, server, auth)

    def create_express_gateway_service(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Express service that simplifies deploying containerized web applications on Amazon ECS with
        managed Amazon Web Services infrastructure. This operation provisions and configures Application Load Balancers,
        target groups, security groups, and auto-scaling policies automatically. Specify a primary container
        configuration with your application image and basic settings. Amazon ECS creates the necessary Amazon Web
        Services resources for traffic distribution, health monitoring, network access control, and capacity management.
        Provide an execution role for task operations and an infrastructure role for managing Amazon Web Services
        resources on your behalf.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                PlatformTaskDefinitionIncompatibilityException; PlatformUnknownException; UnsupportedFeatureException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_express_gateway_service(x_amz_target, request_options=request_options)
        )

    def delete_express_gateway_service(
        self,
        x_amz_target: XAmzTargetDeleteExpressGatewayServiceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an Express service and removes all associated Amazon Web Services resources. This operation stops
        service tasks, removes the Application Load Balancer, target groups, security groups, auto-scaling policies, and
        other managed infrastructure components. The service enters a DRAINING state where existing tasks complete
        current requests without starting new tasks. After all tasks stop, the service and infrastructure are
        permanently removed. This operation cannot be reversed. Back up important data and verify the service is no
        longer needed before deletion.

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
        return unwrap(
            self._with_raw_response.delete_express_gateway_service(x_amz_target, request_options=request_options)
        )

    def describe_express_gateway_service(
        self,
        x_amz_target: XAmzTargetDescribeExpressGatewayServiceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves detailed information about an Express service, including current status, configuration, managed
        infrastructure, and service revisions. Returns comprehensive service details, active service revisions, ingress
        paths with endpoints, and managed Amazon Web Services resource status including load balancers and auto-scaling
        policies. Use the include parameter to retrieve additional information such as resource tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ResourceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_express_gateway_service(x_amz_target, request_options=request_options)
        )

    def update_express_gateway_service(
        self,
        x_amz_target: XAmzTargetUpdateExpressGatewayServiceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing Express service configuration. Modifies container settings, resource allocation,
        auto-scaling configuration, and other service parameters without recreating the service. Amazon ECS creates a
        new service revision with updated configuration and performs a rolling deployment to replace existing tasks. The
        service remains available during updates, ensuring zero-downtime deployments. Some parameters like the
        infrastructure role cannot be modified after service creation and require creating a new service.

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
        return unwrap(
            self._with_raw_response.update_express_gateway_service(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ExpressGatewayServiceWithRawResponse:
        return self._with_raw_response


class AsyncExpressGatewayService:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExpressGatewayServiceWithRawResponse(client, server, auth)

    async def create_express_gateway_service(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Express service that simplifies deploying containerized web applications on Amazon ECS with
        managed Amazon Web Services infrastructure. This operation provisions and configures Application Load Balancers,
        target groups, security groups, and auto-scaling policies automatically. Specify a primary container
        configuration with your application image and basic settings. Amazon ECS creates the necessary Amazon Web
        Services resources for traffic distribution, health monitoring, network access control, and capacity management.
        Provide an execution role for task operations and an infrastructure role for managing Amazon Web Services
        resources on your behalf.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                PlatformTaskDefinitionIncompatibilityException; PlatformUnknownException; UnsupportedFeatureException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_express_gateway_service(x_amz_target, request_options=request_options)
        )

    async def delete_express_gateway_service(
        self,
        x_amz_target: XAmzTargetDeleteExpressGatewayServiceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an Express service and removes all associated Amazon Web Services resources. This operation stops
        service tasks, removes the Application Load Balancer, target groups, security groups, auto-scaling policies, and
        other managed infrastructure components. The service enters a DRAINING state where existing tasks complete
        current requests without starting new tasks. After all tasks stop, the service and infrastructure are
        permanently removed. This operation cannot be reversed. Back up important data and verify the service is no
        longer needed before deletion.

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
        return unwrap(
            await self._with_raw_response.delete_express_gateway_service(x_amz_target, request_options=request_options)
        )

    async def describe_express_gateway_service(
        self,
        x_amz_target: XAmzTargetDescribeExpressGatewayServiceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves detailed information about an Express service, including current status, configuration, managed
        infrastructure, and service revisions. Returns comprehensive service details, active service revisions, ingress
        paths with endpoints, and managed Amazon Web Services resource status including load balancers and auto-scaling
        policies. Use the include parameter to retrieve additional information such as resource tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ResourceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_express_gateway_service(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_express_gateway_service(
        self,
        x_amz_target: XAmzTargetUpdateExpressGatewayServiceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing Express service configuration. Modifies container settings, resource allocation,
        auto-scaling configuration, and other service parameters without recreating the service. Amazon ECS creates a
        new service revision with updated configuration and performs a rolling deployment to replace existing tasks. The
        service remains available during updates, ensuring zero-downtime deployments. Some parameters like the
        infrastructure role cannot be modified after service creation and require creating a new service.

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
        return unwrap(
            await self._with_raw_response.update_express_gateway_service(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncExpressGatewayServiceWithRawResponse:
        return self._with_raw_response


class ExpressGatewayServiceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_express_gateway_service(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateExpressGatewayServiceErrorBody]:
        """Creates an Express service that simplifies deploying containerized web applications on Amazon ECS with
        managed Amazon Web Services infrastructure. This operation provisions and configures Application Load Balancers,
        target groups, security groups, and auto-scaling policies automatically. Specify a primary container
        configuration with your application image and basic settings. Amazon ECS creates the necessary Amazon Web
        Services resources for traffic distribution, health monitoring, network access control, and capacity management.
        Provide an execution role for task operations and an infrastructure role for managing Amazon Web Services
        resources on your behalf.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateExpressGatewayService"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_express_gateway_service_error_mapper,
            request_options=request_options,
        )

    def delete_express_gateway_service(
        self,
        x_amz_target: XAmzTargetDeleteExpressGatewayServiceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteExpressGatewayServiceErrorBody]:
        """Deletes an Express service and removes all associated Amazon Web Services resources. This operation stops
        service tasks, removes the Application Load Balancer, target groups, security groups, auto-scaling policies, and
        other managed infrastructure components. The service enters a DRAINING state where existing tasks complete
        current requests without starting new tasks. After all tasks stop, the service and infrastructure are
        permanently removed. This operation cannot be reversed. Back up important data and verify the service is no
        longer needed before deletion.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteExpressGatewayService"),
            headers=[
                param[XAmzTargetDeleteExpressGatewayServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_express_gateway_service_error_mapper,
            request_options=request_options,
        )

    def describe_express_gateway_service(
        self,
        x_amz_target: XAmzTargetDescribeExpressGatewayServiceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeExpressGatewayServiceErrorBody]:
        """Retrieves detailed information about an Express service, including current status, configuration, managed
        infrastructure, and service revisions. Returns comprehensive service details, active service revisions, ingress
        paths with endpoints, and managed Amazon Web Services resource status including load balancers and auto-scaling
        policies. Use the include parameter to retrieve additional information such as resource tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeExpressGatewayService"),
            headers=[
                param[XAmzTargetDescribeExpressGatewayServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_express_gateway_service_error_mapper,
            request_options=request_options,
        )

    def update_express_gateway_service(
        self,
        x_amz_target: XAmzTargetUpdateExpressGatewayServiceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateExpressGatewayServiceErrorBody]:
        """Updates an existing Express service configuration. Modifies container settings, resource allocation,
        auto-scaling configuration, and other service parameters without recreating the service. Amazon ECS creates a
        new service revision with updated configuration and performs a rolling deployment to replace existing tasks. The
        service remains available during updates, ensuring zero-downtime deployments. Some parameters like the
        infrastructure role cannot be modified after service creation and require creating a new service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateExpressGatewayService"),
            headers=[
                param[XAmzTargetUpdateExpressGatewayServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_express_gateway_service_error_mapper,
            request_options=request_options,
        )


class AsyncExpressGatewayServiceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_express_gateway_service(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateExpressGatewayServiceErrorBody]:
        """Creates an Express service that simplifies deploying containerized web applications on Amazon ECS with
        managed Amazon Web Services infrastructure. This operation provisions and configures Application Load Balancers,
        target groups, security groups, and auto-scaling policies automatically. Specify a primary container
        configuration with your application image and basic settings. Amazon ECS creates the necessary Amazon Web
        Services resources for traffic distribution, health monitoring, network access control, and capacity management.
        Provide an execution role for task operations and an infrastructure role for managing Amazon Web Services
        resources on your behalf.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateExpressGatewayService"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_express_gateway_service_error_mapper,
            request_options=request_options,
        )

    async def delete_express_gateway_service(
        self,
        x_amz_target: XAmzTargetDeleteExpressGatewayServiceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteExpressGatewayServiceErrorBody]:
        """Deletes an Express service and removes all associated Amazon Web Services resources. This operation stops
        service tasks, removes the Application Load Balancer, target groups, security groups, auto-scaling policies, and
        other managed infrastructure components. The service enters a DRAINING state where existing tasks complete
        current requests without starting new tasks. After all tasks stop, the service and infrastructure are
        permanently removed. This operation cannot be reversed. Back up important data and verify the service is no
        longer needed before deletion.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteExpressGatewayService"),
            headers=[
                param[XAmzTargetDeleteExpressGatewayServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_express_gateway_service_error_mapper,
            request_options=request_options,
        )

    async def describe_express_gateway_service(
        self,
        x_amz_target: XAmzTargetDescribeExpressGatewayServiceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeExpressGatewayServiceErrorBody]:
        """Retrieves detailed information about an Express service, including current status, configuration, managed
        infrastructure, and service revisions. Returns comprehensive service details, active service revisions, ingress
        paths with endpoints, and managed Amazon Web Services resource status including load balancers and auto-scaling
        policies. Use the include parameter to retrieve additional information such as resource tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeExpressGatewayService"),
            headers=[
                param[XAmzTargetDescribeExpressGatewayServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_express_gateway_service_error_mapper,
            request_options=request_options,
        )

    async def update_express_gateway_service(
        self,
        x_amz_target: XAmzTargetUpdateExpressGatewayServiceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateExpressGatewayServiceErrorBody]:
        """Updates an existing Express service configuration. Modifies container settings, resource allocation,
        auto-scaling configuration, and other service parameters without recreating the service. Amazon ECS creates a
        new service revision with updated configuration and performs a rolling deployment to replace existing tasks. The
        service remains available during updates, ensuring zero-downtime deployments. Some parameters like the
        infrastructure role cannot be modified after service creation and require creating a new service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateExpressGatewayService"),
            headers=[
                param[XAmzTargetUpdateExpressGatewayServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_express_gateway_service_error_mapper,
            request_options=request_options,
        )
