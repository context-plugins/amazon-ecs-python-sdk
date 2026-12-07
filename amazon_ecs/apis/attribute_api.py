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
from ..errors.delete_attributes_error import DeleteAttributesErrorBody, delete_attributes_error_mapper
from ..errors.list_attributes_error import ListAttributesErrorBody, list_attributes_error_mapper
from ..errors.put_attributes_error import PutAttributesErrorBody, put_attributes_error_mapper
from ..models.enums.x_amz_target_amazon_ec2_container_service_attribute_api import (
    XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr,
)
from ..models.enums.x_amz_target_delete_attributes import XAmzTargetDeleteAttributesOrStr
from ..models.enums.x_amz_target_put_attributes import XAmzTargetPutAttributesOrStr
from ..server.server import Server


class AttributeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AttributeApiWithRawResponse(client, server, auth)

    def delete_attributes(
        self, x_amz_target: XAmzTargetDeleteAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes one or more custom attributes from an Amazon ECS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                TargetNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_attributes(x_amz_target, request_options=request_options))

    def list_attributes(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the attributes for Amazon ECS resources within a specified target type and cluster. When you specify a
        target type and cluster, ListAttributes returns a list of attribute objects, one for each attribute on each
        resource. You can filter the list of results to a single attribute name to only return results that have that
        name. You can also filter the results by attribute name and value. You can do this, for example, to see which
        container instances in a cluster are running a Linux AMI (ecs.os-type=linux).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_attributes(x_amz_target, request_options=request_options))

    def put_attributes(
        self, x_amz_target: XAmzTargetPutAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Create or update an attribute on an Amazon ECS resource. If the attribute doesn't exist, it's created. If the
        attribute exists, its value is replaced with the specified value. To delete an attribute, use DeleteAttributes.
        For more information, see Attributes in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AttributeLimitExceededException; ClientException; ClusterNotFoundException;
                InvalidParameterException; TargetNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_attributes(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AttributeApiWithRawResponse:
        return self._with_raw_response


class AsyncAttributeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAttributeApiWithRawResponse(client, server, auth)

    async def delete_attributes(
        self, x_amz_target: XAmzTargetDeleteAttributesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes one or more custom attributes from an Amazon ECS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                TargetNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_attributes(x_amz_target, request_options=request_options))

    async def list_attributes(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the attributes for Amazon ECS resources within a specified target type and cluster. When you specify a
        target type and cluster, ListAttributes returns a list of attribute objects, one for each attribute on each
        resource. You can filter the list of results to a single attribute name to only return results that have that
        name. You can also filter the results by attribute name and value. You can do this, for example, to see which
        container instances in a cluster are running a Linux AMI (ecs.os-type=linux).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_attributes(x_amz_target, request_options=request_options))

    async def put_attributes(
        self, x_amz_target: XAmzTargetPutAttributesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Create or update an attribute on an Amazon ECS resource. If the attribute doesn't exist, it's created. If the
        attribute exists, its value is replaced with the specified value. To delete an attribute, use DeleteAttributes.
        For more information, see Attributes in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AttributeLimitExceededException; ClientException; ClusterNotFoundException;
                InvalidParameterException; TargetNotFoundException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_attributes(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAttributeApiWithRawResponse:
        return self._with_raw_response


class AttributeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_attributes(
        self, x_amz_target: XAmzTargetDeleteAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAttributesErrorBody]:
        """Deletes one or more custom attributes from an Amazon ECS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAttributes"),
            headers=[
                param[XAmzTargetDeleteAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_attributes_error_mapper,
            request_options=request_options,
        )

    def list_attributes(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAttributesErrorBody]:
        """Lists the attributes for Amazon ECS resources within a specified target type and cluster. When you specify a
        target type and cluster, ListAttributes returns a list of attribute objects, one for each attribute on each
        resource. You can filter the list of results to a single attribute name to only return results that have that
        name. You can also filter the results by attribute name and value. You can do this, for example, to see which
        container instances in a cluster are running a Linux AMI (ecs.os-type=linux).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAttributes"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_attributes_error_mapper,
            request_options=request_options,
        )

    def put_attributes(
        self, x_amz_target: XAmzTargetPutAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAttributesErrorBody]:
        """Create or update an attribute on an Amazon ECS resource. If the attribute doesn't exist, it's created. If the
        attribute exists, its value is replaced with the specified value. To delete an attribute, use DeleteAttributes.
        For more information, see Attributes in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAttributes"),
            headers=[
                param[XAmzTargetPutAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_attributes_error_mapper,
            request_options=request_options,
        )


class AsyncAttributeApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_attributes(
        self, x_amz_target: XAmzTargetDeleteAttributesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAttributesErrorBody]:
        """Deletes one or more custom attributes from an Amazon ECS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAttributes"),
            headers=[
                param[XAmzTargetDeleteAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_attributes_error_mapper,
            request_options=request_options,
        )

    async def list_attributes(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAttributesErrorBody]:
        """Lists the attributes for Amazon ECS resources within a specified target type and cluster. When you specify a
        target type and cluster, ListAttributes returns a list of attribute objects, one for each attribute on each
        resource. You can filter the list of results to a single attribute name to only return results that have that
        name. You can also filter the results by attribute name and value. You can do this, for example, to see which
        container instances in a cluster are running a Linux AMI (ecs.os-type=linux).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAttributes"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_attributes_error_mapper,
            request_options=request_options,
        )

    async def put_attributes(
        self, x_amz_target: XAmzTargetPutAttributesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAttributesErrorBody]:
        """Create or update an attribute on an Amazon ECS resource. If the attribute doesn't exist, it's created. If the
        attribute exists, its value is replaced with the specified value. To delete an attribute, use DeleteAttributes.
        For more information, see Attributes in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAttributes"),
            headers=[
                param[XAmzTargetPutAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_attributes_error_mapper,
            request_options=request_options,
        )
