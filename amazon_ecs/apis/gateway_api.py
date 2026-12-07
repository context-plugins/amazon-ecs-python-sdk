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
from ..errors.associate_gateway_with_cluster_error import (
    AssociateGatewayWithClusterErrorBody,
    associate_gateway_with_cluster_error_mapper,
)
from ..errors.create_gateway_error import CreateGatewayErrorBody, create_gateway_error_mapper
from ..errors.delete_gateway_error import DeleteGatewayErrorBody, delete_gateway_error_mapper
from ..errors.describe_gateway_error import DescribeGatewayErrorBody, describe_gateway_error_mapper
from ..errors.disassociate_gateway_from_cluster_error import (
    DisassociateGatewayFromClusterErrorBody,
    disassociate_gateway_from_cluster_error_mapper,
)
from ..errors.list_gateways_error import ListGatewaysErrorBody, list_gateways_error_mapper
from ..errors.update_gateway_error import UpdateGatewayErrorBody, update_gateway_error_mapper
from ..models.enums.x_amz_target_amazon_ec2_container_service_gateway_api import (
    XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr,
)
from ..models.enums.x_amz_target_create_gateway import XAmzTargetCreateGatewayOrStr
from ..models.enums.x_amz_target_delete_gateway import XAmzTargetDeleteGatewayOrStr
from ..models.enums.x_amz_target_describe_gateway import XAmzTargetDescribeGatewayOrStr
from ..models.enums.x_amz_target_disassociate_gateway_from_cluster import XAmzTargetDisassociateGatewayFromClusterOrStr
from ..models.enums.x_amz_target_list_gateways import XAmzTargetListGatewaysOrStr
from ..models.enums.x_amz_target_update_gateway import XAmzTargetUpdateGatewayOrStr
from ..server.server import Server


class GatewayApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GatewayApiWithRawResponse(client, server, auth)

    def associate_gateway_with_cluster(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a gateway with an Amazon ECS cluster. After a cluster is associated with a gateway, services in
        that cluster can use the gateway for ingress. No changes take effect until you update a service in the cluster
        to use the gateway. A single cluster can be associated with up to 5 gateways.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; GatewayNotFoundException;
                InvalidParameterException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.associate_gateway_with_cluster(x_amz_target, request_options=request_options)
        )

    def create_gateway(
        self, x_amz_target: XAmzTargetCreateGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a gateway. A gateway defines and dynamically manages ingress paths for your Amazon ECS services,
        handling traffic routing and infrastructure across multiple services while optimizing infrastructure usage.
        CreateGateway is a synchronous operation and the gateway is returned with a status of ACTIVE. The load balancers
        and other infrastructure that a gateway manages aren't created until a service in an associated cluster begins
        using the gateway. To use this operation, you must have the iam:PassRole permission for the infrastructure role
        that you specify in infrastructureRoleArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; UnsupportedFeatureException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_gateway(x_amz_target, request_options=request_options))

    def delete_gateway(
        self, x_amz_target: XAmzTargetDeleteGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a gateway. Before you can delete a gateway, deletion protection must be disabled and the gateway must
        not have any cluster associations that are in the ACTIVE or DISASSOCIATING state. If associations exist, the
        operation fails; disassociate all clusters first. DeleteGateway is a synchronous operation. After you delete a
        gateway, subsequent requests for it return a GatewayNotFoundException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; GatewayNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_gateway(x_amz_target, request_options=request_options))

    def describe_gateway(
        self, x_amz_target: XAmzTargetDescribeGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes a gateway, including its configuration, status, and the type-specific infrastructure settings that
        it uses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; GatewayNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_gateway(x_amz_target, request_options=request_options))

    def disassociate_gateway_from_cluster(
        self,
        x_amz_target: XAmzTargetDisassociateGatewayFromClusterOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the association between a gateway and an Amazon ECS cluster. The association remains in the
        DISASSOCIATING state until you remove all of the gateway routes for the cluster by updating the associated
        services. You can use ListGatewayRoutes with a cluster filter to determine which routes are preventing
        disassociation. No infrastructure changes are made until the affected services are updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; GatewayNotFoundException;
                InvalidParameterException; ResourceNotFoundException; UnsupportedFeatureException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_gateway_from_cluster(x_amz_target, request_options=request_options)
        )

    def list_gateways(
        self, x_amz_target: XAmzTargetListGatewaysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of gateways in your account. You can filter the results by gateway name and status. The
        results are paginated. We recommend that you use pagination to ensure that the operation returns quickly and
        successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; UnsupportedFeatureException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_gateways(x_amz_target, request_options=request_options))

    def update_gateway(
        self, x_amz_target: XAmzTargetUpdateGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the configuration of a gateway. You can change only the properties that can be applied without
        interrupting traffic, and the configuration variant that you provide must match the gateway's type.
        UpdateGateway is an asynchronous operation: the changes are applied to each load balancer the gateway manages,
        and the gateway reports a status of UPDATE_IN_PROGRESS until the update completes. If Amazon ECS can't update
        one or more resources, it makes a best effort to update the rest and the gateway status changes to
        UPDATE_FAILED. Use DescribeGateway to inspect the gateway's statusReason and failures list, which gives the ARN
        of each load balancer that was not updated and the operation, error code, and message for each failure. If you
        specify infrastructureRoleArn, you must have the iam:PassRole permission for that role.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; GatewayNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_gateway(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> GatewayApiWithRawResponse:
        return self._with_raw_response


class AsyncGatewayApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGatewayApiWithRawResponse(client, server, auth)

    async def associate_gateway_with_cluster(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a gateway with an Amazon ECS cluster. After a cluster is associated with a gateway, services in
        that cluster can use the gateway for ingress. No changes take effect until you update a service in the cluster
        to use the gateway. A single cluster can be associated with up to 5 gateways.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; GatewayNotFoundException;
                InvalidParameterException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_gateway_with_cluster(x_amz_target, request_options=request_options)
        )

    async def create_gateway(
        self, x_amz_target: XAmzTargetCreateGatewayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a gateway. A gateway defines and dynamically manages ingress paths for your Amazon ECS services,
        handling traffic routing and infrastructure across multiple services while optimizing infrastructure usage.
        CreateGateway is a synchronous operation and the gateway is returned with a status of ACTIVE. The load balancers
        and other infrastructure that a gateway manages aren't created until a service in an associated cluster begins
        using the gateway. To use this operation, you must have the iam:PassRole permission for the infrastructure role
        that you specify in infrastructureRoleArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; UnsupportedFeatureException
                ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_gateway(x_amz_target, request_options=request_options))

    async def delete_gateway(
        self, x_amz_target: XAmzTargetDeleteGatewayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a gateway. Before you can delete a gateway, deletion protection must be disabled and the gateway must
        not have any cluster associations that are in the ACTIVE or DISASSOCIATING state. If associations exist, the
        operation fails; disassociate all clusters first. DeleteGateway is a synchronous operation. After you delete a
        gateway, subsequent requests for it return a GatewayNotFoundException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; GatewayNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_gateway(x_amz_target, request_options=request_options))

    async def describe_gateway(
        self, x_amz_target: XAmzTargetDescribeGatewayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes a gateway, including its configuration, status, and the type-specific infrastructure settings that
        it uses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; GatewayNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_gateway(x_amz_target, request_options=request_options))

    async def disassociate_gateway_from_cluster(
        self,
        x_amz_target: XAmzTargetDisassociateGatewayFromClusterOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the association between a gateway and an Amazon ECS cluster. The association remains in the
        DISASSOCIATING state until you remove all of the gateway routes for the cluster by updating the associated
        services. You can use ListGatewayRoutes with a cluster filter to determine which routes are preventing
        disassociation. No infrastructure changes are made until the affected services are updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; GatewayNotFoundException;
                InvalidParameterException; ResourceNotFoundException; UnsupportedFeatureException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_gateway_from_cluster(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_gateways(
        self, x_amz_target: XAmzTargetListGatewaysOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of gateways in your account. You can filter the results by gateway name and status. The
        results are paginated. We recommend that you use pagination to ensure that the operation returns quickly and
        successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; UnsupportedFeatureException
                ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_gateways(x_amz_target, request_options=request_options))

    async def update_gateway(
        self, x_amz_target: XAmzTargetUpdateGatewayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the configuration of a gateway. You can change only the properties that can be applied without
        interrupting traffic, and the configuration variant that you provide must match the gateway's type.
        UpdateGateway is an asynchronous operation: the changes are applied to each load balancer the gateway manages,
        and the gateway reports a status of UPDATE_IN_PROGRESS until the update completes. If Amazon ECS can't update
        one or more resources, it makes a best effort to update the rest and the gateway status changes to
        UPDATE_FAILED. Use DescribeGateway to inspect the gateway's statusReason and failures list, which gives the ARN
        of each load balancer that was not updated and the operation, error code, and message for each failure. If you
        specify infrastructureRoleArn, you must have the iam:PassRole permission for that role.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; GatewayNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_gateway(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGatewayApiWithRawResponse:
        return self._with_raw_response


class GatewayApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_gateway_with_cluster(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateGatewayWithClusterErrorBody]:
        """Associates a gateway with an Amazon ECS cluster. After a cluster is associated with a gateway, services in
        that cluster can use the gateway for ingress. No changes take effect until you update a service in the cluster
        to use the gateway. A single cluster can be associated with up to 5 gateways.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateGatewayWithCluster"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_gateway_with_cluster_error_mapper,
            request_options=request_options,
        )

    def create_gateway(
        self, x_amz_target: XAmzTargetCreateGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateGatewayErrorBody]:
        """Creates a gateway. A gateway defines and dynamically manages ingress paths for your Amazon ECS services,
        handling traffic routing and infrastructure across multiple services while optimizing infrastructure usage.
        CreateGateway is a synchronous operation and the gateway is returned with a status of ACTIVE. The load balancers
        and other infrastructure that a gateway manages aren't created until a service in an associated cluster begins
        using the gateway. To use this operation, you must have the iam:PassRole permission for the infrastructure role
        that you specify in infrastructureRoleArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGateway"),
            headers=[
                param[XAmzTargetCreateGatewayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_gateway_error_mapper,
            request_options=request_options,
        )

    def delete_gateway(
        self, x_amz_target: XAmzTargetDeleteGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteGatewayErrorBody]:
        """Deletes a gateway. Before you can delete a gateway, deletion protection must be disabled and the gateway must
        not have any cluster associations that are in the ACTIVE or DISASSOCIATING state. If associations exist, the
        operation fails; disassociate all clusters first. DeleteGateway is a synchronous operation. After you delete a
        gateway, subsequent requests for it return a GatewayNotFoundException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteGateway"),
            headers=[
                param[XAmzTargetDeleteGatewayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_gateway_error_mapper,
            request_options=request_options,
        )

    def describe_gateway(
        self, x_amz_target: XAmzTargetDescribeGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeGatewayErrorBody]:
        """Describes a gateway, including its configuration, status, and the type-specific infrastructure settings that
        it uses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeGateway"),
            headers=[
                param[XAmzTargetDescribeGatewayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_gateway_error_mapper,
            request_options=request_options,
        )

    def disassociate_gateway_from_cluster(
        self,
        x_amz_target: XAmzTargetDisassociateGatewayFromClusterOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateGatewayFromClusterErrorBody]:
        """Removes the association between a gateway and an Amazon ECS cluster. The association remains in the
        DISASSOCIATING state until you remove all of the gateway routes for the cluster by updating the associated
        services. You can use ListGatewayRoutes with a cluster filter to determine which routes are preventing
        disassociation. No infrastructure changes are made until the affected services are updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateGatewayFromCluster"),
            headers=[
                param[XAmzTargetDisassociateGatewayFromClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_gateway_from_cluster_error_mapper,
            request_options=request_options,
        )

    def list_gateways(
        self, x_amz_target: XAmzTargetListGatewaysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGatewaysErrorBody]:
        """Returns a list of gateways in your account. You can filter the results by gateway name and status. The
        results are paginated. We recommend that you use pagination to ensure that the operation returns quickly and
        successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGateways"),
            headers=[
                param[XAmzTargetListGatewaysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_gateways_error_mapper,
            request_options=request_options,
        )

    def update_gateway(
        self, x_amz_target: XAmzTargetUpdateGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateGatewayErrorBody]:
        """Modifies the configuration of a gateway. You can change only the properties that can be applied without
        interrupting traffic, and the configuration variant that you provide must match the gateway's type.
        UpdateGateway is an asynchronous operation: the changes are applied to each load balancer the gateway manages,
        and the gateway reports a status of UPDATE_IN_PROGRESS until the update completes. If Amazon ECS can't update
        one or more resources, it makes a best effort to update the rest and the gateway status changes to
        UPDATE_FAILED. Use DescribeGateway to inspect the gateway's statusReason and failures list, which gives the ARN
        of each load balancer that was not updated and the operation, error code, and message for each failure. If you
        specify infrastructureRoleArn, you must have the iam:PassRole permission for that role.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateGateway"),
            headers=[
                param[XAmzTargetUpdateGatewayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_gateway_error_mapper,
            request_options=request_options,
        )


class AsyncGatewayApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_gateway_with_cluster(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateGatewayWithClusterErrorBody]:
        """Associates a gateway with an Amazon ECS cluster. After a cluster is associated with a gateway, services in
        that cluster can use the gateway for ingress. No changes take effect until you update a service in the cluster
        to use the gateway. A single cluster can be associated with up to 5 gateways.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateGatewayWithCluster"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_gateway_with_cluster_error_mapper,
            request_options=request_options,
        )

    async def create_gateway(
        self, x_amz_target: XAmzTargetCreateGatewayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateGatewayErrorBody]:
        """Creates a gateway. A gateway defines and dynamically manages ingress paths for your Amazon ECS services,
        handling traffic routing and infrastructure across multiple services while optimizing infrastructure usage.
        CreateGateway is a synchronous operation and the gateway is returned with a status of ACTIVE. The load balancers
        and other infrastructure that a gateway manages aren't created until a service in an associated cluster begins
        using the gateway. To use this operation, you must have the iam:PassRole permission for the infrastructure role
        that you specify in infrastructureRoleArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGateway"),
            headers=[
                param[XAmzTargetCreateGatewayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_gateway_error_mapper,
            request_options=request_options,
        )

    async def delete_gateway(
        self, x_amz_target: XAmzTargetDeleteGatewayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteGatewayErrorBody]:
        """Deletes a gateway. Before you can delete a gateway, deletion protection must be disabled and the gateway must
        not have any cluster associations that are in the ACTIVE or DISASSOCIATING state. If associations exist, the
        operation fails; disassociate all clusters first. DeleteGateway is a synchronous operation. After you delete a
        gateway, subsequent requests for it return a GatewayNotFoundException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteGateway"),
            headers=[
                param[XAmzTargetDeleteGatewayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_gateway_error_mapper,
            request_options=request_options,
        )

    async def describe_gateway(
        self, x_amz_target: XAmzTargetDescribeGatewayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeGatewayErrorBody]:
        """Describes a gateway, including its configuration, status, and the type-specific infrastructure settings that
        it uses.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeGateway"),
            headers=[
                param[XAmzTargetDescribeGatewayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_gateway_error_mapper,
            request_options=request_options,
        )

    async def disassociate_gateway_from_cluster(
        self,
        x_amz_target: XAmzTargetDisassociateGatewayFromClusterOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateGatewayFromClusterErrorBody]:
        """Removes the association between a gateway and an Amazon ECS cluster. The association remains in the
        DISASSOCIATING state until you remove all of the gateway routes for the cluster by updating the associated
        services. You can use ListGatewayRoutes with a cluster filter to determine which routes are preventing
        disassociation. No infrastructure changes are made until the affected services are updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateGatewayFromCluster"),
            headers=[
                param[XAmzTargetDisassociateGatewayFromClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_gateway_from_cluster_error_mapper,
            request_options=request_options,
        )

    async def list_gateways(
        self, x_amz_target: XAmzTargetListGatewaysOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGatewaysErrorBody]:
        """Returns a list of gateways in your account. You can filter the results by gateway name and status. The
        results are paginated. We recommend that you use pagination to ensure that the operation returns quickly and
        successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGateways"),
            headers=[
                param[XAmzTargetListGatewaysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_gateways_error_mapper,
            request_options=request_options,
        )

    async def update_gateway(
        self, x_amz_target: XAmzTargetUpdateGatewayOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateGatewayErrorBody]:
        """Modifies the configuration of a gateway. You can change only the properties that can be applied without
        interrupting traffic, and the configuration variant that you provide must match the gateway's type.
        UpdateGateway is an asynchronous operation: the changes are applied to each load balancer the gateway manages,
        and the gateway reports a status of UPDATE_IN_PROGRESS until the update completes. If Amazon ECS can't update
        one or more resources, it makes a best effort to update the rest and the gateway status changes to
        UPDATE_FAILED. Use DescribeGateway to inspect the gateway's statusReason and failures list, which gives the ARN
        of each load balancer that was not updated and the operation, error code, and message for each failure. If you
        specify infrastructureRoleArn, you must have the iam:PassRole permission for that role.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateGateway"),
            headers=[
                param[XAmzTargetUpdateGatewayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_gateway_error_mapper,
            request_options=request_options,
        )
