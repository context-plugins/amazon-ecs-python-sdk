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
from ..errors.create_daemon_error import CreateDaemonErrorBody, create_daemon_error_mapper
from ..errors.delete_daemon_error import DeleteDaemonErrorBody, delete_daemon_error_mapper
from ..errors.describe_daemon_error import DescribeDaemonErrorBody, describe_daemon_error_mapper
from ..errors.list_daemons_error import ListDaemonsErrorBody, list_daemons_error_mapper
from ..errors.update_daemon_error import UpdateDaemonErrorBody, update_daemon_error_mapper
from ..models.enums.x_amz_target_amazon_ec2_container_service_daemon_api import (
    XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr,
)
from ..models.enums.x_amz_target_delete_daemon import XAmzTargetDeleteDaemonOrStr
from ..models.enums.x_amz_target_describe_daemon import XAmzTargetDescribeDaemonOrStr
from ..models.enums.x_amz_target_list_daemons import XAmzTargetListDaemonsOrStr
from ..models.enums.x_amz_target_update_daemon import XAmzTargetUpdateDaemonOrStr
from ..server.server import Server


class Daemon:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DaemonWithRawResponse(client, server, auth)

    def create_daemon(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new daemon in the specified cluster and capacity providers. A daemon deploys cross-cutting software
        agents such as security monitoring, telemetry, and logging independently across your Amazon ECS infrastructure.
        Amazon ECS deploys exactly one daemon task on each container instance of the specified capacity providers. When
        a container instance registers with the cluster, Amazon ECS automatically starts daemon tasks. Amazon ECS starts
        a daemon task before scheduling other tasks. Daemons are essential for instance health - if a daemon task stops,
        Amazon ECS automatically drains and replaces that container instance. ECS Managed Daemons is only supported for
        Amazon ECS Managed Instances Capacity Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                PlatformUnknownException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_daemon(x_amz_target, request_options=request_options))

    def delete_daemon(
        self, x_amz_target: XAmzTargetDeleteDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified daemon. The daemon must be in an ACTIVE state to be deleted. Deleting a daemon stops
        all running daemon tasks on the associated container instances. Amazon ECS drains existing container instances
        and provisions new instances without the deleted daemon. Amazon ECS automatically launches replacement tasks for
        your Amazon ECS services. ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity
        Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; DaemonNotActiveException;
                DaemonNotFoundException; InvalidParameterException; UnsupportedFeatureException ServerException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_daemon(x_amz_target, request_options=request_options))

    def describe_daemon(
        self, x_amz_target: XAmzTargetDescribeDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified daemon.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; DaemonNotFoundException;
                InvalidParameterException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_daemon(x_amz_target, request_options=request_options))

    def list_daemons(
        self, x_amz_target: XAmzTargetListDaemonsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of daemons. You can filter the results by cluster or capacity provider.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_daemons(x_amz_target, request_options=request_options))

    def update_daemon(
        self, x_amz_target: XAmzTargetUpdateDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified daemon. When you update a daemon, a new deployment is triggered that progressively
        rolls out the changes to the container instances associated with the daemon's capacity providers. For more
        information, see Daemon deployments in the Amazon Elastic Container Service Developer Guide. Amazon ECS drains
        existing container instances and provisions new instances with the updated daemon. Amazon ECS automatically
        launches replacement tasks for your services. Updating a daemon triggers a rolling deployment that drains and
        replaces container instances. Plan updates during maintenance windows to minimize impact on running services.
        ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; DaemonNotActiveException;
                DaemonNotFoundException; InvalidParameterException; PlatformUnknownException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_daemon(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DaemonWithRawResponse:
        return self._with_raw_response


class AsyncDaemon:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDaemonWithRawResponse(client, server, auth)

    async def create_daemon(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new daemon in the specified cluster and capacity providers. A daemon deploys cross-cutting software
        agents such as security monitoring, telemetry, and logging independently across your Amazon ECS infrastructure.
        Amazon ECS deploys exactly one daemon task on each container instance of the specified capacity providers. When
        a container instance registers with the cluster, Amazon ECS automatically starts daemon tasks. Amazon ECS starts
        a daemon task before scheduling other tasks. Daemons are essential for instance health - if a daemon task stops,
        Amazon ECS automatically drains and replaces that container instance. ECS Managed Daemons is only supported for
        Amazon ECS Managed Instances Capacity Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                PlatformUnknownException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_daemon(x_amz_target, request_options=request_options))

    async def delete_daemon(
        self, x_amz_target: XAmzTargetDeleteDaemonOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified daemon. The daemon must be in an ACTIVE state to be deleted. Deleting a daemon stops
        all running daemon tasks on the associated container instances. Amazon ECS drains existing container instances
        and provisions new instances without the deleted daemon. Amazon ECS automatically launches replacement tasks for
        your Amazon ECS services. ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity
        Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; DaemonNotActiveException;
                DaemonNotFoundException; InvalidParameterException; UnsupportedFeatureException ServerException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_daemon(x_amz_target, request_options=request_options))

    async def describe_daemon(
        self, x_amz_target: XAmzTargetDescribeDaemonOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified daemon.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; DaemonNotFoundException;
                InvalidParameterException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_daemon(x_amz_target, request_options=request_options))

    async def list_daemons(
        self, x_amz_target: XAmzTargetListDaemonsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of daemons. You can filter the results by cluster or capacity provider.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_daemons(x_amz_target, request_options=request_options))

    async def update_daemon(
        self, x_amz_target: XAmzTargetUpdateDaemonOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified daemon. When you update a daemon, a new deployment is triggered that progressively
        rolls out the changes to the container instances associated with the daemon's capacity providers. For more
        information, see Daemon deployments in the Amazon Elastic Container Service Developer Guide. Amazon ECS drains
        existing container instances and provisions new instances with the updated daemon. Amazon ECS automatically
        launches replacement tasks for your services. Updating a daemon triggers a rolling deployment that drains and
        replaces container instances. Plan updates during maintenance windows to minimize impact on running services.
        ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; DaemonNotActiveException;
                DaemonNotFoundException; InvalidParameterException; PlatformUnknownException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_daemon(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDaemonWithRawResponse:
        return self._with_raw_response


class DaemonWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_daemon(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDaemonErrorBody]:
        """Creates a new daemon in the specified cluster and capacity providers. A daemon deploys cross-cutting software
        agents such as security monitoring, telemetry, and logging independently across your Amazon ECS infrastructure.
        Amazon ECS deploys exactly one daemon task on each container instance of the specified capacity providers. When
        a container instance registers with the cluster, Amazon ECS automatically starts daemon tasks. Amazon ECS starts
        a daemon task before scheduling other tasks. Daemons are essential for instance health - if a daemon task stops,
        Amazon ECS automatically drains and replaces that container instance. ECS Managed Daemons is only supported for
        Amazon ECS Managed Instances Capacity Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDaemon"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_daemon_error_mapper,
            request_options=request_options,
        )

    def delete_daemon(
        self, x_amz_target: XAmzTargetDeleteDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDaemonErrorBody]:
        """Deletes the specified daemon. The daemon must be in an ACTIVE state to be deleted. Deleting a daemon stops
        all running daemon tasks on the associated container instances. Amazon ECS drains existing container instances
        and provisions new instances without the deleted daemon. Amazon ECS automatically launches replacement tasks for
        your Amazon ECS services. ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity
        Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDaemon"),
            headers=[
                param[XAmzTargetDeleteDaemonOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_daemon_error_mapper,
            request_options=request_options,
        )

    def describe_daemon(
        self, x_amz_target: XAmzTargetDescribeDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeDaemonErrorBody]:
        """Describes the specified daemon.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDaemon"),
            headers=[
                param[XAmzTargetDescribeDaemonOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_daemon_error_mapper,
            request_options=request_options,
        )

    def list_daemons(
        self, x_amz_target: XAmzTargetListDaemonsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDaemonsErrorBody]:
        """Returns a list of daemons. You can filter the results by cluster or capacity provider.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDaemons"),
            headers=[
                param[XAmzTargetListDaemonsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_daemons_error_mapper,
            request_options=request_options,
        )

    def update_daemon(
        self, x_amz_target: XAmzTargetUpdateDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDaemonErrorBody]:
        """Updates the specified daemon. When you update a daemon, a new deployment is triggered that progressively
        rolls out the changes to the container instances associated with the daemon's capacity providers. For more
        information, see Daemon deployments in the Amazon Elastic Container Service Developer Guide. Amazon ECS drains
        existing container instances and provisions new instances with the updated daemon. Amazon ECS automatically
        launches replacement tasks for your services. Updating a daemon triggers a rolling deployment that drains and
        replaces container instances. Plan updates during maintenance windows to minimize impact on running services.
        ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDaemon"),
            headers=[
                param[XAmzTargetUpdateDaemonOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_daemon_error_mapper,
            request_options=request_options,
        )


class AsyncDaemonWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_daemon(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDaemonErrorBody]:
        """Creates a new daemon in the specified cluster and capacity providers. A daemon deploys cross-cutting software
        agents such as security monitoring, telemetry, and logging independently across your Amazon ECS infrastructure.
        Amazon ECS deploys exactly one daemon task on each container instance of the specified capacity providers. When
        a container instance registers with the cluster, Amazon ECS automatically starts daemon tasks. Amazon ECS starts
        a daemon task before scheduling other tasks. Daemons are essential for instance health - if a daemon task stops,
        Amazon ECS automatically drains and replaces that container instance. ECS Managed Daemons is only supported for
        Amazon ECS Managed Instances Capacity Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDaemon"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_daemon_error_mapper,
            request_options=request_options,
        )

    async def delete_daemon(
        self, x_amz_target: XAmzTargetDeleteDaemonOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDaemonErrorBody]:
        """Deletes the specified daemon. The daemon must be in an ACTIVE state to be deleted. Deleting a daemon stops
        all running daemon tasks on the associated container instances. Amazon ECS drains existing container instances
        and provisions new instances without the deleted daemon. Amazon ECS automatically launches replacement tasks for
        your Amazon ECS services. ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity
        Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDaemon"),
            headers=[
                param[XAmzTargetDeleteDaemonOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_daemon_error_mapper,
            request_options=request_options,
        )

    async def describe_daemon(
        self, x_amz_target: XAmzTargetDescribeDaemonOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeDaemonErrorBody]:
        """Describes the specified daemon.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDaemon"),
            headers=[
                param[XAmzTargetDescribeDaemonOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_daemon_error_mapper,
            request_options=request_options,
        )

    async def list_daemons(
        self, x_amz_target: XAmzTargetListDaemonsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDaemonsErrorBody]:
        """Returns a list of daemons. You can filter the results by cluster or capacity provider.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDaemons"),
            headers=[
                param[XAmzTargetListDaemonsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_daemons_error_mapper,
            request_options=request_options,
        )

    async def update_daemon(
        self, x_amz_target: XAmzTargetUpdateDaemonOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDaemonErrorBody]:
        """Updates the specified daemon. When you update a daemon, a new deployment is triggered that progressively
        rolls out the changes to the container instances associated with the daemon's capacity providers. For more
        information, see Daemon deployments in the Amazon Elastic Container Service Developer Guide. Amazon ECS drains
        existing container instances and provisions new instances with the updated daemon. Amazon ECS automatically
        launches replacement tasks for your services. Updating a daemon triggers a rolling deployment that drains and
        replaces container instances. Plan updates during maintenance windows to minimize impact on running services.
        ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity Providers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDaemon"),
            headers=[
                param[XAmzTargetUpdateDaemonOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_daemon_error_mapper,
            request_options=request_options,
        )
