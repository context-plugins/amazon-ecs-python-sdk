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
from ..errors.create_service_error import CreateServiceErrorBody, create_service_error_mapper
from ..errors.delete_service_error import DeleteServiceErrorBody, delete_service_error_mapper
from ..errors.describe_services_error import DescribeServicesErrorBody, describe_services_error_mapper
from ..errors.list_services_error import ListServicesErrorBody, list_services_error_mapper
from ..errors.update_service_error import UpdateServiceErrorBody, update_service_error_mapper
from ..models.enums.x_amz_target_amazon_ec2_container_service_amazon_ecs_amazon_elastic_container_service_ecs_api_api import (
    XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr,
)
from ..models.enums.x_amz_target_delete_service import XAmzTargetDeleteServiceOrStr
from ..models.enums.x_amz_target_describe_services import XAmzTargetDescribeServicesOrStr
from ..models.enums.x_amz_target_list_services import XAmzTargetListServicesOrStr
from ..models.enums.x_amz_target_update_service import XAmzTargetUpdateServiceOrStr
from ..server.server import Server


class AmazonEcsAmazonElasticContainerServiceEcsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AmazonEcsAmazonElasticContainerServiceEcsApiWithRawResponse(client, server, auth)

    def create_service(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Runs and maintains your desired number of tasks from a specified task definition. If the number of tasks
        running in a service drops below the desiredCount, Amazon ECS runs another copy of the task in the specified
        cluster. To update an existing service, use UpdateService. On March 21, 2024, a change was made to resolve the
        task definition revision before authorization. When a task definition revision is not specified, authorization
        will occur using the latest revision of a task definition. Amazon Elastic Inference (EI) is no longer available
        to customers. In addition to maintaining the desired count of tasks in your service, you can optionally run your
        service behind one or more load balancers. The load balancers distribute traffic across the tasks that are
        associated with the service. For more information, see Service load balancing in the Amazon Elastic Container
        Service Developer Guide. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when
        creating or updating a service. volumeConfigurations is only supported for REPLICA service and not DAEMON
        service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Gu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                NamespaceNotFoundException; PlatformTaskDefinitionIncompatibilityException; PlatformUnknownException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_service(x_amz_target, request_options=request_options))

    def delete_service(
        self, x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified service within a cluster. You can delete a service if you have no running tasks in it and
        the desired task count is zero. If the service is actively maintaining tasks, you can't delete it, and you must
        update the service to a desired task count of zero. For more information, see UpdateService. When you delete a
        service, if there are still running tasks that require cleanup, the service status moves from ACTIVE to
        DRAINING, and the service is no longer visible in the console or in the ListServices API operation. After all
        tasks have transitioned to either STOPPING or STOPPED status, the service status moves from DRAINING to
        INACTIVE. Services in the DRAINING or INACTIVE status can still be viewed with the DescribeServices API
        operation. However, in the future, INACTIVE services may be cleaned up and purged from Amazon ECS record
        keeping, and DescribeServices calls on those services return a ServiceNotFoundException error. If you attempt to
        create a new service with the same name as an existing service in either ACTIVE or DRAINING status, you receive
        an error.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_service(x_amz_target, request_options=request_options))

    def describe_services(
        self, x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified services running in your cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_services(x_amz_target, request_options=request_options))

    def list_services(
        self, x_amz_target: XAmzTargetListServicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of services. You can filter the results by cluster, launch type, and scheduling strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_services(x_amz_target, request_options=request_options))

    def update_service(
        self, x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the parameters of a service. On March 21, 2024, a change was made to resolve the task definition
        revision before authorization. When a task definition revision is not specified, authorization will occur using
        the latest revision of a task definition. For services using the rolling update (ECS) you can update the desired
        count, deployment configuration, network configuration, load balancers, service registries, enable ECS managed
        tags option, propagate tags option, task placement constraints and strategies, and task definition. When you
        update any of these parameters, Amazon ECS starts new tasks with the new configuration. You can attach Amazon
        EBS volumes to Amazon ECS tasks by configuring the volume when starting or running a task, or when creating or
        updating a service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service
        Developer Guide. You can update your volume configurations and trigger a new deployment. volumeConfigurations is
        only supported for REPLICA service and not DAEMON service. If you leave volumeConfigurations null, it doesn't
        trigger a new deployment. For more information on volumes, see Amazon EBS volumes in the Amazon Elas

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                NamespaceNotFoundException; PlatformTaskDefinitionIncompatibilityException; PlatformUnknownException;
                ServiceNotActiveException; ServiceNotFoundException; UnsupportedFeatureException ServerException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_service(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AmazonEcsAmazonElasticContainerServiceEcsApiWithRawResponse:
        return self._with_raw_response


class AsyncAmazonEcsAmazonElasticContainerServiceEcsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAmazonEcsAmazonElasticContainerServiceEcsApiWithRawResponse(client, server, auth)

    async def create_service(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Runs and maintains your desired number of tasks from a specified task definition. If the number of tasks
        running in a service drops below the desiredCount, Amazon ECS runs another copy of the task in the specified
        cluster. To update an existing service, use UpdateService. On March 21, 2024, a change was made to resolve the
        task definition revision before authorization. When a task definition revision is not specified, authorization
        will occur using the latest revision of a task definition. Amazon Elastic Inference (EI) is no longer available
        to customers. In addition to maintaining the desired count of tasks in your service, you can optionally run your
        service behind one or more load balancers. The load balancers distribute traffic across the tasks that are
        associated with the service. For more information, see Service load balancing in the Amazon Elastic Container
        Service Developer Guide. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when
        creating or updating a service. volumeConfigurations is only supported for REPLICA service and not DAEMON
        service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Gu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                NamespaceNotFoundException; PlatformTaskDefinitionIncompatibilityException; PlatformUnknownException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_service(x_amz_target, request_options=request_options))

    async def delete_service(
        self, x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified service within a cluster. You can delete a service if you have no running tasks in it and
        the desired task count is zero. If the service is actively maintaining tasks, you can't delete it, and you must
        update the service to a desired task count of zero. For more information, see UpdateService. When you delete a
        service, if there are still running tasks that require cleanup, the service status moves from ACTIVE to
        DRAINING, and the service is no longer visible in the console or in the ListServices API operation. After all
        tasks have transitioned to either STOPPING or STOPPED status, the service status moves from DRAINING to
        INACTIVE. Services in the DRAINING or INACTIVE status can still be viewed with the DescribeServices API
        operation. However, in the future, INACTIVE services may be cleaned up and purged from Amazon ECS record
        keeping, and DescribeServices calls on those services return a ServiceNotFoundException error. If you attempt to
        create a new service with the same name as an existing service in either ACTIVE or DRAINING status, you receive
        an error.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_service(x_amz_target, request_options=request_options))

    async def describe_services(
        self, x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified services running in your cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_services(x_amz_target, request_options=request_options))

    async def list_services(
        self, x_amz_target: XAmzTargetListServicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of services. You can filter the results by cluster, launch type, and scheduling strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_services(x_amz_target, request_options=request_options))

    async def update_service(
        self, x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the parameters of a service. On March 21, 2024, a change was made to resolve the task definition
        revision before authorization. When a task definition revision is not specified, authorization will occur using
        the latest revision of a task definition. For services using the rolling update (ECS) you can update the desired
        count, deployment configuration, network configuration, load balancers, service registries, enable ECS managed
        tags option, propagate tags option, task placement constraints and strategies, and task definition. When you
        update any of these parameters, Amazon ECS starts new tasks with the new configuration. You can attach Amazon
        EBS volumes to Amazon ECS tasks by configuring the volume when starting or running a task, or when creating or
        updating a service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service
        Developer Guide. You can update your volume configurations and trigger a new deployment. volumeConfigurations is
        only supported for REPLICA service and not DAEMON service. If you leave volumeConfigurations null, it doesn't
        trigger a new deployment. For more information on volumes, see Amazon EBS volumes in the Amazon Elas

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                NamespaceNotFoundException; PlatformTaskDefinitionIncompatibilityException; PlatformUnknownException;
                ServiceNotActiveException; ServiceNotFoundException; UnsupportedFeatureException ServerException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_service(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAmazonEcsAmazonElasticContainerServiceEcsApiWithRawResponse:
        return self._with_raw_response


class AmazonEcsAmazonElasticContainerServiceEcsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_service(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateServiceErrorBody]:
        """Runs and maintains your desired number of tasks from a specified task definition. If the number of tasks
        running in a service drops below the desiredCount, Amazon ECS runs another copy of the task in the specified
        cluster. To update an existing service, use UpdateService. On March 21, 2024, a change was made to resolve the
        task definition revision before authorization. When a task definition revision is not specified, authorization
        will occur using the latest revision of a task definition. Amazon Elastic Inference (EI) is no longer available
        to customers. In addition to maintaining the desired count of tasks in your service, you can optionally run your
        service behind one or more load balancers. The load balancers distribute traffic across the tasks that are
        associated with the service. For more information, see Service load balancing in the Amazon Elastic Container
        Service Developer Guide. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when
        creating or updating a service. volumeConfigurations is only supported for REPLICA service and not DAEMON
        service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Gu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateService"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_service_error_mapper,
            request_options=request_options,
        )

    def delete_service(
        self, x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteServiceErrorBody]:
        """Deletes a specified service within a cluster. You can delete a service if you have no running tasks in it and
        the desired task count is zero. If the service is actively maintaining tasks, you can't delete it, and you must
        update the service to a desired task count of zero. For more information, see UpdateService. When you delete a
        service, if there are still running tasks that require cleanup, the service status moves from ACTIVE to
        DRAINING, and the service is no longer visible in the console or in the ListServices API operation. After all
        tasks have transitioned to either STOPPING or STOPPED status, the service status moves from DRAINING to
        INACTIVE. Services in the DRAINING or INACTIVE status can still be viewed with the DescribeServices API
        operation. However, in the future, INACTIVE services may be cleaned up and purged from Amazon ECS record
        keeping, and DescribeServices calls on those services return a ServiceNotFoundException error. If you attempt to
        create a new service with the same name as an existing service in either ACTIVE or DRAINING status, you receive
        an error.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteService"),
            headers=[
                param[XAmzTargetDeleteServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_service_error_mapper,
            request_options=request_options,
        )

    def describe_services(
        self, x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeServicesErrorBody]:
        """Describes the specified services running in your cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeServices"),
            headers=[
                param[XAmzTargetDescribeServicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_services_error_mapper,
            request_options=request_options,
        )

    def list_services(
        self, x_amz_target: XAmzTargetListServicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListServicesErrorBody]:
        """Returns a list of services. You can filter the results by cluster, launch type, and scheduling strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListServices"),
            headers=[
                param[XAmzTargetListServicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_services_error_mapper,
            request_options=request_options,
        )

    def update_service(
        self, x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateServiceErrorBody]:
        """Modifies the parameters of a service. On March 21, 2024, a change was made to resolve the task definition
        revision before authorization. When a task definition revision is not specified, authorization will occur using
        the latest revision of a task definition. For services using the rolling update (ECS) you can update the desired
        count, deployment configuration, network configuration, load balancers, service registries, enable ECS managed
        tags option, propagate tags option, task placement constraints and strategies, and task definition. When you
        update any of these parameters, Amazon ECS starts new tasks with the new configuration. You can attach Amazon
        EBS volumes to Amazon ECS tasks by configuring the volume when starting or running a task, or when creating or
        updating a service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service
        Developer Guide. You can update your volume configurations and trigger a new deployment. volumeConfigurations is
        only supported for REPLICA service and not DAEMON service. If you leave volumeConfigurations null, it doesn't
        trigger a new deployment. For more information on volumes, see Amazon EBS volumes in the Amazon Elas

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateService"),
            headers=[
                param[XAmzTargetUpdateServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_service_error_mapper,
            request_options=request_options,
        )


class AsyncAmazonEcsAmazonElasticContainerServiceEcsApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_service(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateServiceErrorBody]:
        """Runs and maintains your desired number of tasks from a specified task definition. If the number of tasks
        running in a service drops below the desiredCount, Amazon ECS runs another copy of the task in the specified
        cluster. To update an existing service, use UpdateService. On March 21, 2024, a change was made to resolve the
        task definition revision before authorization. When a task definition revision is not specified, authorization
        will occur using the latest revision of a task definition. Amazon Elastic Inference (EI) is no longer available
        to customers. In addition to maintaining the desired count of tasks in your service, you can optionally run your
        service behind one or more load balancers. The load balancers distribute traffic across the tasks that are
        associated with the service. For more information, see Service load balancing in the Amazon Elastic Container
        Service Developer Guide. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when
        creating or updating a service. volumeConfigurations is only supported for REPLICA service and not DAEMON
        service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Gu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateService"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_service_error_mapper,
            request_options=request_options,
        )

    async def delete_service(
        self, x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteServiceErrorBody]:
        """Deletes a specified service within a cluster. You can delete a service if you have no running tasks in it and
        the desired task count is zero. If the service is actively maintaining tasks, you can't delete it, and you must
        update the service to a desired task count of zero. For more information, see UpdateService. When you delete a
        service, if there are still running tasks that require cleanup, the service status moves from ACTIVE to
        DRAINING, and the service is no longer visible in the console or in the ListServices API operation. After all
        tasks have transitioned to either STOPPING or STOPPED status, the service status moves from DRAINING to
        INACTIVE. Services in the DRAINING or INACTIVE status can still be viewed with the DescribeServices API
        operation. However, in the future, INACTIVE services may be cleaned up and purged from Amazon ECS record
        keeping, and DescribeServices calls on those services return a ServiceNotFoundException error. If you attempt to
        create a new service with the same name as an existing service in either ACTIVE or DRAINING status, you receive
        an error.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteService"),
            headers=[
                param[XAmzTargetDeleteServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_service_error_mapper,
            request_options=request_options,
        )

    async def describe_services(
        self, x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeServicesErrorBody]:
        """Describes the specified services running in your cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeServices"),
            headers=[
                param[XAmzTargetDescribeServicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_services_error_mapper,
            request_options=request_options,
        )

    async def list_services(
        self, x_amz_target: XAmzTargetListServicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListServicesErrorBody]:
        """Returns a list of services. You can filter the results by cluster, launch type, and scheduling strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListServices"),
            headers=[
                param[XAmzTargetListServicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_services_error_mapper,
            request_options=request_options,
        )

    async def update_service(
        self, x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateServiceErrorBody]:
        """Modifies the parameters of a service. On March 21, 2024, a change was made to resolve the task definition
        revision before authorization. When a task definition revision is not specified, authorization will occur using
        the latest revision of a task definition. For services using the rolling update (ECS) you can update the desired
        count, deployment configuration, network configuration, load balancers, service registries, enable ECS managed
        tags option, propagate tags option, task placement constraints and strategies, and task definition. When you
        update any of these parameters, Amazon ECS starts new tasks with the new configuration. You can attach Amazon
        EBS volumes to Amazon ECS tasks by configuring the volume when starting or running a task, or when creating or
        updating a service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service
        Developer Guide. You can update your volume configurations and trigger a new deployment. volumeConfigurations is
        only supported for REPLICA service and not DAEMON service. If you leave volumeConfigurations null, it doesn't
        trigger a new deployment. For more information on volumes, see Amazon EBS volumes in the Amazon Elas

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateService"),
            headers=[
                param[XAmzTargetUpdateServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_service_error_mapper,
            request_options=request_options,
        )
