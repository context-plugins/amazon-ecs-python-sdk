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
from ..errors.describe_service_deployments_error import (
    DescribeServiceDeploymentsErrorBody,
    describe_service_deployments_error_mapper,
)
from ..errors.list_service_deployments_error import (
    ListServiceDeploymentsErrorBody,
    list_service_deployments_error_mapper,
)
from ..errors.stop_service_deployment_error import StopServiceDeploymentErrorBody, stop_service_deployment_error_mapper
from ..models.enums.x_amz_target_amazon_ec2_container_service_service_deployment_api import (
    XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr,
)
from ..models.enums.x_amz_target_list_service_deployments import XAmzTargetListServiceDeploymentsOrStr
from ..models.enums.x_amz_target_stop_service_deployment import XAmzTargetStopServiceDeploymentOrStr
from ..server.server import Server


class ServiceDeploymentApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ServiceDeploymentApiWithRawResponse(client, server, auth)

    def describe_service_deployments(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your service deployments. A service deployment happens when you release a software
        update for the service. For more information, see View service history using Amazon ECS service deployments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_service_deployments(x_amz_target, request_options=request_options)
        )

    def list_service_deployments(
        self,
        x_amz_target: XAmzTargetListServiceDeploymentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This operation lists all the service deployments that meet the specified filter criteria. A service
        deployment happens when you release a software update for the service. You route traffic from the running
        service revisions to the new service revison and control the number of running tasks. This API returns the
        values that you use for the request parameters in DescribeServiceRevisions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_service_deployments(x_amz_target, request_options=request_options))

    def stop_service_deployment(
        self, x_amz_target: XAmzTargetStopServiceDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops an ongoing service deployment. The following stop types are avaiable: ROLLBACK - This option rolls back
        the service deployment to the previous service revision. You can use this option even if you didn't configure
        the service deployment for the rollback option. For more information, see Stopping Amazon ECS service
        deployments in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ConflictException; InvalidParameterException;
                ServiceDeploymentNotFoundException; UnsupportedFeatureException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.stop_service_deployment(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ServiceDeploymentApiWithRawResponse:
        return self._with_raw_response


class AsyncServiceDeploymentApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncServiceDeploymentApiWithRawResponse(client, server, auth)

    async def describe_service_deployments(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your service deployments. A service deployment happens when you release a software
        update for the service. For more information, see View service history using Amazon ECS service deployments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_service_deployments(x_amz_target, request_options=request_options)
        )

    async def list_service_deployments(
        self,
        x_amz_target: XAmzTargetListServiceDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This operation lists all the service deployments that meet the specified filter criteria. A service
        deployment happens when you release a software update for the service. You route traffic from the running
        service revisions to the new service revison and control the number of running tasks. This API returns the
        values that you use for the request parameters in DescribeServiceRevisions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_service_deployments(x_amz_target, request_options=request_options)
        )

    async def stop_service_deployment(
        self,
        x_amz_target: XAmzTargetStopServiceDeploymentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops an ongoing service deployment. The following stop types are avaiable: ROLLBACK - This option rolls back
        the service deployment to the previous service revision. You can use this option even if you didn't configure
        the service deployment for the rollback option. For more information, see Stopping Amazon ECS service
        deployments in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ConflictException; InvalidParameterException;
                ServiceDeploymentNotFoundException; UnsupportedFeatureException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.stop_service_deployment(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncServiceDeploymentApiWithRawResponse:
        return self._with_raw_response


class ServiceDeploymentApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_service_deployments(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServiceDeploymentsErrorBody]:
        """Describes one or more of your service deployments. A service deployment happens when you release a software
        update for the service. For more information, see View service history using Amazon ECS service deployments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeServiceDeployments"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_service_deployments_error_mapper,
            request_options=request_options,
        )

    def list_service_deployments(
        self,
        x_amz_target: XAmzTargetListServiceDeploymentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListServiceDeploymentsErrorBody]:
        """This operation lists all the service deployments that meet the specified filter criteria. A service
        deployment happens when you release a software update for the service. You route traffic from the running
        service revisions to the new service revison and control the number of running tasks. This API returns the
        values that you use for the request parameters in DescribeServiceRevisions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListServiceDeployments"),
            headers=[
                param[XAmzTargetListServiceDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_service_deployments_error_mapper,
            request_options=request_options,
        )

    def stop_service_deployment(
        self, x_amz_target: XAmzTargetStopServiceDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopServiceDeploymentErrorBody]:
        """Stops an ongoing service deployment. The following stop types are avaiable: ROLLBACK - This option rolls back
        the service deployment to the previous service revision. You can use this option even if you didn't configure
        the service deployment for the rollback option. For more information, see Stopping Amazon ECS service
        deployments in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopServiceDeployment"),
            headers=[
                param[XAmzTargetStopServiceDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_service_deployment_error_mapper,
            request_options=request_options,
        )


class AsyncServiceDeploymentApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_service_deployments(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServiceDeploymentsErrorBody]:
        """Describes one or more of your service deployments. A service deployment happens when you release a software
        update for the service. For more information, see View service history using Amazon ECS service deployments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeServiceDeployments"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_service_deployments_error_mapper,
            request_options=request_options,
        )

    async def list_service_deployments(
        self,
        x_amz_target: XAmzTargetListServiceDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListServiceDeploymentsErrorBody]:
        """This operation lists all the service deployments that meet the specified filter criteria. A service
        deployment happens when you release a software update for the service. You route traffic from the running
        service revisions to the new service revison and control the number of running tasks. This API returns the
        values that you use for the request parameters in DescribeServiceRevisions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListServiceDeployments"),
            headers=[
                param[XAmzTargetListServiceDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_service_deployments_error_mapper,
            request_options=request_options,
        )

    async def stop_service_deployment(
        self,
        x_amz_target: XAmzTargetStopServiceDeploymentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopServiceDeploymentErrorBody]:
        """Stops an ongoing service deployment. The following stop types are avaiable: ROLLBACK - This option rolls back
        the service deployment to the previous service revision. You can use this option even if you didn't configure
        the service deployment for the rollback option. For more information, see Stopping Amazon ECS service
        deployments in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopServiceDeployment"),
            headers=[
                param[XAmzTargetStopServiceDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_service_deployment_error_mapper,
            request_options=request_options,
        )
