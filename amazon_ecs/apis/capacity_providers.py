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
from ..errors.create_capacity_provider_error import (
    CreateCapacityProviderErrorBody,
    create_capacity_provider_error_mapper,
)
from ..errors.delete_capacity_provider_error import (
    DeleteCapacityProviderErrorBody,
    delete_capacity_provider_error_mapper,
)
from ..errors.describe_capacity_providers_error import (
    DescribeCapacityProvidersErrorBody,
    describe_capacity_providers_error_mapper,
)
from ..errors.update_capacity_provider_error import (
    UpdateCapacityProviderErrorBody,
    update_capacity_provider_error_mapper,
)
from ..models.enums.x_amz_target_amazon_ec2_container_service_capacity_providers_api import (
    XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr,
)
from ..models.enums.x_amz_target_create_capacity_provider import XAmzTargetCreateCapacityProviderOrStr
from ..models.enums.x_amz_target_delete_capacity_provider import XAmzTargetDeleteCapacityProviderOrStr
from ..models.enums.x_amz_target_update_capacity_provider import XAmzTargetUpdateCapacityProviderOrStr
from ..server.server import Server


class CapacityProviders:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CapacityProvidersWithRawResponse(client, server, auth)

    def create_capacity_provider(
        self,
        x_amz_target: XAmzTargetCreateCapacityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a capacity provider. Capacity providers are associated with a cluster and are used in capacity
        provider strategies to facilitate cluster auto scaling. You can create capacity providers for Amazon ECS Managed
        Instances and EC2 instances. Fargate has the predefined FARGATE and FARGATE_SPOT capacity providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                LimitExceededException; UnsupportedFeatureException; UpdateInProgressException ServerException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.create_capacity_provider(x_amz_target, request_options=request_options))

    def delete_capacity_provider(
        self,
        x_amz_target: XAmzTargetDeleteCapacityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified capacity provider. The FARGATE and FARGATE_SPOT capacity providers are reserved and
        can't be deleted. You can disassociate them from a cluster using either PutClusterCapacityProviders or by
        deleting the cluster. Prior to a capacity provider being deleted, the capacity provider must be removed from the
        capacity provider strategy from all services. The UpdateService API can be used to remove a capacity provider
        from a service's capacity provider strategy. When updating a service, the forceNewDeployment option can be used
        to ensure that any tasks using the Amazon EC2 instance capacity provided by the capacity provider are
        transitioned to use the capacity from the remaining capacity providers. Only capacity providers that aren't
        associated with a cluster can be deleted. To remove a capacity provider from a cluster, you can either use
        PutClusterCapacityProviders or delete the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UnsupportedFeatureException; UpdateInProgressException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_capacity_provider(x_amz_target, request_options=request_options))

    def describe_capacity_providers(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your capacity providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_capacity_providers(x_amz_target, request_options=request_options)
        )

    def update_capacity_provider(
        self,
        x_amz_target: XAmzTargetUpdateCapacityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters for a capacity provider. These changes only apply to new Amazon ECS Managed
        Instances, or EC2 instances, not existing ones.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_capacity_provider(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CapacityProvidersWithRawResponse:
        return self._with_raw_response


class AsyncCapacityProviders:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCapacityProvidersWithRawResponse(client, server, auth)

    async def create_capacity_provider(
        self,
        x_amz_target: XAmzTargetCreateCapacityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a capacity provider. Capacity providers are associated with a cluster and are used in capacity
        provider strategies to facilitate cluster auto scaling. You can create capacity providers for Amazon ECS Managed
        Instances and EC2 instances. Fargate has the predefined FARGATE and FARGATE_SPOT capacity providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                LimitExceededException; UnsupportedFeatureException; UpdateInProgressException ServerException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_capacity_provider(x_amz_target, request_options=request_options)
        )

    async def delete_capacity_provider(
        self,
        x_amz_target: XAmzTargetDeleteCapacityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified capacity provider. The FARGATE and FARGATE_SPOT capacity providers are reserved and
        can't be deleted. You can disassociate them from a cluster using either PutClusterCapacityProviders or by
        deleting the cluster. Prior to a capacity provider being deleted, the capacity provider must be removed from the
        capacity provider strategy from all services. The UpdateService API can be used to remove a capacity provider
        from a service's capacity provider strategy. When updating a service, the forceNewDeployment option can be used
        to ensure that any tasks using the Amazon EC2 instance capacity provided by the capacity provider are
        transitioned to use the capacity from the remaining capacity providers. Only capacity providers that aren't
        associated with a cluster can be deleted. To remove a capacity provider from a cluster, you can either use
        PutClusterCapacityProviders or delete the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UnsupportedFeatureException; UpdateInProgressException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_capacity_provider(x_amz_target, request_options=request_options)
        )

    async def describe_capacity_providers(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your capacity providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_capacity_providers(x_amz_target, request_options=request_options)
        )

    async def update_capacity_provider(
        self,
        x_amz_target: XAmzTargetUpdateCapacityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters for a capacity provider. These changes only apply to new Amazon ECS Managed
        Instances, or EC2 instances, not existing ones.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_capacity_provider(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCapacityProvidersWithRawResponse:
        return self._with_raw_response


class CapacityProvidersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_capacity_provider(
        self,
        x_amz_target: XAmzTargetCreateCapacityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCapacityProviderErrorBody]:
        """Creates a capacity provider. Capacity providers are associated with a cluster and are used in capacity
        provider strategies to facilitate cluster auto scaling. You can create capacity providers for Amazon ECS Managed
        Instances and EC2 instances. Fargate has the predefined FARGATE and FARGATE_SPOT capacity providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCapacityProvider"),
            headers=[
                param[XAmzTargetCreateCapacityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_capacity_provider_error_mapper,
            request_options=request_options,
        )

    def delete_capacity_provider(
        self,
        x_amz_target: XAmzTargetDeleteCapacityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCapacityProviderErrorBody]:
        """Deletes the specified capacity provider. The FARGATE and FARGATE_SPOT capacity providers are reserved and
        can't be deleted. You can disassociate them from a cluster using either PutClusterCapacityProviders or by
        deleting the cluster. Prior to a capacity provider being deleted, the capacity provider must be removed from the
        capacity provider strategy from all services. The UpdateService API can be used to remove a capacity provider
        from a service's capacity provider strategy. When updating a service, the forceNewDeployment option can be used
        to ensure that any tasks using the Amazon EC2 instance capacity provided by the capacity provider are
        transitioned to use the capacity from the remaining capacity providers. Only capacity providers that aren't
        associated with a cluster can be deleted. To remove a capacity provider from a cluster, you can either use
        PutClusterCapacityProviders or delete the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCapacityProvider"),
            headers=[
                param[XAmzTargetDeleteCapacityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_capacity_provider_error_mapper,
            request_options=request_options,
        )

    def describe_capacity_providers(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCapacityProvidersErrorBody]:
        """Describes one or more of your capacity providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCapacityProviders"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_capacity_providers_error_mapper,
            request_options=request_options,
        )

    def update_capacity_provider(
        self,
        x_amz_target: XAmzTargetUpdateCapacityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCapacityProviderErrorBody]:
        """Modifies the parameters for a capacity provider. These changes only apply to new Amazon ECS Managed
        Instances, or EC2 instances, not existing ones.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCapacityProvider"),
            headers=[
                param[XAmzTargetUpdateCapacityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_capacity_provider_error_mapper,
            request_options=request_options,
        )


class AsyncCapacityProvidersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_capacity_provider(
        self,
        x_amz_target: XAmzTargetCreateCapacityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCapacityProviderErrorBody]:
        """Creates a capacity provider. Capacity providers are associated with a cluster and are used in capacity
        provider strategies to facilitate cluster auto scaling. You can create capacity providers for Amazon ECS Managed
        Instances and EC2 instances. Fargate has the predefined FARGATE and FARGATE_SPOT capacity providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCapacityProvider"),
            headers=[
                param[XAmzTargetCreateCapacityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_capacity_provider_error_mapper,
            request_options=request_options,
        )

    async def delete_capacity_provider(
        self,
        x_amz_target: XAmzTargetDeleteCapacityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCapacityProviderErrorBody]:
        """Deletes the specified capacity provider. The FARGATE and FARGATE_SPOT capacity providers are reserved and
        can't be deleted. You can disassociate them from a cluster using either PutClusterCapacityProviders or by
        deleting the cluster. Prior to a capacity provider being deleted, the capacity provider must be removed from the
        capacity provider strategy from all services. The UpdateService API can be used to remove a capacity provider
        from a service's capacity provider strategy. When updating a service, the forceNewDeployment option can be used
        to ensure that any tasks using the Amazon EC2 instance capacity provided by the capacity provider are
        transitioned to use the capacity from the remaining capacity providers. Only capacity providers that aren't
        associated with a cluster can be deleted. To remove a capacity provider from a cluster, you can either use
        PutClusterCapacityProviders or delete the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCapacityProvider"),
            headers=[
                param[XAmzTargetDeleteCapacityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_capacity_provider_error_mapper,
            request_options=request_options,
        )

    async def describe_capacity_providers(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCapacityProvidersErrorBody]:
        """Describes one or more of your capacity providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCapacityProviders"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_capacity_providers_error_mapper,
            request_options=request_options,
        )

    async def update_capacity_provider(
        self,
        x_amz_target: XAmzTargetUpdateCapacityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCapacityProviderErrorBody]:
        """Modifies the parameters for a capacity provider. These changes only apply to new Amazon ECS Managed
        Instances, or EC2 instances, not existing ones.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCapacityProvider"),
            headers=[
                param[XAmzTargetUpdateCapacityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_capacity_provider_error_mapper,
            request_options=request_options,
        )
