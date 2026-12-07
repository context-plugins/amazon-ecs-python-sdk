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
from ..errors.create_cluster_error import CreateClusterErrorBody, create_cluster_error_mapper
from ..errors.delete_cluster_error import DeleteClusterErrorBody, delete_cluster_error_mapper
from ..errors.describe_clusters_error import DescribeClustersErrorBody, describe_clusters_error_mapper
from ..errors.list_clusters_error import ListClustersErrorBody, list_clusters_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_cluster_error import UpdateClusterErrorBody, update_cluster_error_mapper
from ..models.enums.x_amz_target_amazon_ec2_container_service_clusters_api import (
    XAmzTargetAmazonEc2ContainerServiceClustersApiOrStr,
)
from ..models.enums.x_amz_target_delete_cluster import XAmzTargetDeleteClusterOrStr
from ..models.enums.x_amz_target_describe_clusters import XAmzTargetDescribeClustersOrStr
from ..models.enums.x_amz_target_list_clusters import XAmzTargetListClustersOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_cluster import XAmzTargetUpdateClusterOrStr
from ..server.server import Server


class Clusters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClustersWithRawResponse(client, server, auth)

    def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceClustersApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new Amazon ECS cluster. By default, your account receives a default cluster when you launch your
        first container instance. However, you can create your own cluster with a unique name. When you call the
        CreateCluster API operation, Amazon ECS attempts to create the Amazon ECS service-linked role for your account.
        This is so that it can manage required resources in other Amazon Web Services services on your behalf. However,
        if the user that makes the call doesn't have permissions to create the service-linked role, it isn't created.
        For more information, see Using service-linked roles for Amazon ECS in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; NamespaceNotFoundException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_cluster(x_amz_target, request_options=request_options))

    def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified cluster. The cluster transitions to the INACTIVE state. Clusters with an INACTIVE
        status might remain discoverable in your account for a period of time. However, this behavior is subject to
        change in the future. We don't recommend that you rely on INACTIVE clusters persisting. You must deregister all
        container instances from this cluster before you may delete it. You can list the container instances in a
        cluster with ListContainerInstances and deregister them with DeregisterContainerInstance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterContainsCapacityProviderException;
                ClusterContainsContainerInstancesException; ClusterContainsServicesException;
                ClusterContainsTasksException; ClusterNotFoundException; InvalidParameterException;
                UpdateInProgressException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_cluster(x_amz_target, request_options=request_options))

    def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes one or more of your clusters. For CLI examples, see describe-clusters.rst on GitHub.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_clusters(x_amz_target, request_options=request_options))

    def list_clusters(
        self, x_amz_target: XAmzTargetListClustersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of existing clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_clusters(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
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
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def tag_resource(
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
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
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
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_cluster(
        self, x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                NamespaceNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ClustersWithRawResponse:
        return self._with_raw_response


class AsyncClusters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClustersWithRawResponse(client, server, auth)

    async def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceClustersApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new Amazon ECS cluster. By default, your account receives a default cluster when you launch your
        first container instance. However, you can create your own cluster with a unique name. When you call the
        CreateCluster API operation, Amazon ECS attempts to create the Amazon ECS service-linked role for your account.
        This is so that it can manage required resources in other Amazon Web Services services on your behalf. However,
        if the user that makes the call doesn't have permissions to create the service-linked role, it isn't created.
        For more information, see Using service-linked roles for Amazon ECS in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; NamespaceNotFoundException
                ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_cluster(x_amz_target, request_options=request_options))

    async def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified cluster. The cluster transitions to the INACTIVE state. Clusters with an INACTIVE
        status might remain discoverable in your account for a period of time. However, this behavior is subject to
        change in the future. We don't recommend that you rely on INACTIVE clusters persisting. You must deregister all
        container instances from this cluster before you may delete it. You can list the container instances in a
        cluster with ListContainerInstances and deregister them with DeregisterContainerInstance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterContainsCapacityProviderException;
                ClusterContainsContainerInstancesException; ClusterContainsServicesException;
                ClusterContainsTasksException; ClusterNotFoundException; InvalidParameterException;
                UpdateInProgressException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_cluster(x_amz_target, request_options=request_options))

    async def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes one or more of your clusters. For CLI examples, see describe-clusters.rst on GitHub.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_clusters(x_amz_target, request_options=request_options))

    async def list_clusters(
        self, x_amz_target: XAmzTargetListClustersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of existing clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_clusters(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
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
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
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
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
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
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_cluster(
        self, x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                NamespaceNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncClustersWithRawResponse:
        return self._with_raw_response


class ClustersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceClustersApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateClusterErrorBody]:
        """Creates a new Amazon ECS cluster. By default, your account receives a default cluster when you launch your
        first container instance. However, you can create your own cluster with a unique name. When you call the
        CreateCluster API operation, Amazon ECS attempts to create the Amazon ECS service-linked role for your account.
        This is so that it can manage required resources in other Amazon Web Services services on your behalf. However,
        if the user that makes the call doesn't have permissions to create the service-linked role, it isn't created.
        For more information, see Using service-linked roles for Amazon ECS in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCluster"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceClustersApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )

    def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteClusterErrorBody]:
        """Deletes the specified cluster. The cluster transitions to the INACTIVE state. Clusters with an INACTIVE
        status might remain discoverable in your account for a period of time. However, this behavior is subject to
        change in the future. We don't recommend that you rely on INACTIVE clusters persisting. You must deregister all
        container instances from this cluster before you may delete it. You can list the container instances in a
        cluster with ListContainerInstances and deregister them with DeregisterContainerInstance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCluster"),
            headers=[
                param[XAmzTargetDeleteClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )

    def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeClustersErrorBody]:
        """Describes one or more of your clusters. For CLI examples, see describe-clusters.rst on GitHub.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeClusters"),
            headers=[
                param[XAmzTargetDescribeClustersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_clusters_error_mapper,
            request_options=request_options,
        )

    def list_clusters(
        self, x_amz_target: XAmzTargetListClustersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListClustersErrorBody]:
        """Returns a list of existing clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListClusters"),
            headers=[
                param[XAmzTargetListClustersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_clusters_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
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
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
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
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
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
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_cluster(
        self, x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateClusterErrorBody]:
        """Updates the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCluster"),
            headers=[
                param[XAmzTargetUpdateClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncClustersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceClustersApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateClusterErrorBody]:
        """Creates a new Amazon ECS cluster. By default, your account receives a default cluster when you launch your
        first container instance. However, you can create your own cluster with a unique name. When you call the
        CreateCluster API operation, Amazon ECS attempts to create the Amazon ECS service-linked role for your account.
        This is so that it can manage required resources in other Amazon Web Services services on your behalf. However,
        if the user that makes the call doesn't have permissions to create the service-linked role, it isn't created.
        For more information, see Using service-linked roles for Amazon ECS in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCluster"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceClustersApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )

    async def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteClusterErrorBody]:
        """Deletes the specified cluster. The cluster transitions to the INACTIVE state. Clusters with an INACTIVE
        status might remain discoverable in your account for a period of time. However, this behavior is subject to
        change in the future. We don't recommend that you rely on INACTIVE clusters persisting. You must deregister all
        container instances from this cluster before you may delete it. You can list the container instances in a
        cluster with ListContainerInstances and deregister them with DeregisterContainerInstance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCluster"),
            headers=[
                param[XAmzTargetDeleteClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )

    async def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeClustersErrorBody]:
        """Describes one or more of your clusters. For CLI examples, see describe-clusters.rst on GitHub.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeClusters"),
            headers=[
                param[XAmzTargetDescribeClustersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_clusters_error_mapper,
            request_options=request_options,
        )

    async def list_clusters(
        self, x_amz_target: XAmzTargetListClustersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListClustersErrorBody]:
        """Returns a list of existing clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListClusters"),
            headers=[
                param[XAmzTargetListClustersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_clusters_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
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
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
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
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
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
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_cluster(
        self, x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateClusterErrorBody]:
        """Updates the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCluster"),
            headers=[
                param[XAmzTargetUpdateClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_cluster_error_mapper,
            request_options=request_options,
        )
