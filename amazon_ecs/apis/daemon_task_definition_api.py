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
from ..errors.delete_daemon_task_definition_error import (
    DeleteDaemonTaskDefinitionErrorBody,
    delete_daemon_task_definition_error_mapper,
)
from ..errors.describe_daemon_task_definition_error import (
    DescribeDaemonTaskDefinitionErrorBody,
    describe_daemon_task_definition_error_mapper,
)
from ..errors.list_daemon_task_definitions_error import (
    ListDaemonTaskDefinitionsErrorBody,
    list_daemon_task_definitions_error_mapper,
)
from ..errors.register_daemon_task_definition_error import (
    RegisterDaemonTaskDefinitionErrorBody,
    register_daemon_task_definition_error_mapper,
)
from ..models.enums.x_amz_target_amazon_ec2_container_service_daemon_task_definition_api import (
    XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr,
)
from ..models.enums.x_amz_target_describe_daemon_task_definition import XAmzTargetDescribeDaemonTaskDefinitionOrStr
from ..models.enums.x_amz_target_list_daemon_task_definitions import XAmzTargetListDaemonTaskDefinitionsOrStr
from ..models.enums.x_amz_target_register_daemon_task_definition import XAmzTargetRegisterDaemonTaskDefinitionOrStr
from ..server.server import Server


class DaemonTaskDefinitionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DaemonTaskDefinitionApiWithRawResponse(client, server, auth)

    def delete_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified daemon task definition. After a daemon task definition is deleted, no new daemons can
        be created using this definition. Existing daemons that reference the deleted daemon task definition continue to
        run. A daemon task definition must be in an ACTIVE state to be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_daemon_task_definition(x_amz_target, request_options=request_options)
        )

    def describe_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetDescribeDaemonTaskDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a daemon task definition. You can specify a family and revision to find information about a
        specific daemon task definition, or you can simply specify the family to find the latest ACTIVE revision in that
        family.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_daemon_task_definition(x_amz_target, request_options=request_options)
        )

    def list_daemon_task_definitions(
        self,
        x_amz_target: XAmzTargetListDaemonTaskDefinitionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of daemon task definitions that are registered to your account. You can filter the results by
        family name, status, or both to find daemon task definitions that match your criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_daemon_task_definitions(x_amz_target, request_options=request_options)
        )

    def register_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetRegisterDaemonTaskDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers a new daemon task definition from the supplied family and containerDefinitions. Optionally, you can
        add data volumes to your containers with the volumes parameter. For more information, see Daemon task
        definitions in the Amazon Elastic Container Service Developer Guide. A daemon task definition is a template that
        describes the containers that form a daemon. Daemons deploy cross-cutting software agents such as security
        monitoring, telemetry, and logging across your Amazon ECS infrastructure. Each time you call
        RegisterDaemonTaskDefinition, a new revision of the daemon task definition is created. You can't modify a
        revision after you register it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; LimitExceededException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.register_daemon_task_definition(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DaemonTaskDefinitionApiWithRawResponse:
        return self._with_raw_response


class AsyncDaemonTaskDefinitionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDaemonTaskDefinitionApiWithRawResponse(client, server, auth)

    async def delete_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified daemon task definition. After a daemon task definition is deleted, no new daemons can
        be created using this definition. Existing daemons that reference the deleted daemon task definition continue to
        run. A daemon task definition must be in an ACTIVE state to be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_daemon_task_definition(x_amz_target, request_options=request_options)
        )

    async def describe_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetDescribeDaemonTaskDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a daemon task definition. You can specify a family and revision to find information about a
        specific daemon task definition, or you can simply specify the family to find the latest ACTIVE revision in that
        family.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_daemon_task_definition(x_amz_target, request_options=request_options)
        )

    async def list_daemon_task_definitions(
        self,
        x_amz_target: XAmzTargetListDaemonTaskDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of daemon task definitions that are registered to your account. You can filter the results by
        family name, status, or both to find daemon task definitions that match your criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_daemon_task_definitions(x_amz_target, request_options=request_options)
        )

    async def register_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetRegisterDaemonTaskDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers a new daemon task definition from the supplied family and containerDefinitions. Optionally, you can
        add data volumes to your containers with the volumes parameter. For more information, see Daemon task
        definitions in the Amazon Elastic Container Service Developer Guide. A daemon task definition is a template that
        describes the containers that form a daemon. Daemons deploy cross-cutting software agents such as security
        monitoring, telemetry, and logging across your Amazon ECS infrastructure. Each time you call
        RegisterDaemonTaskDefinition, a new revision of the daemon task definition is created. You can't modify a
        revision after you register it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; LimitExceededException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.register_daemon_task_definition(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDaemonTaskDefinitionApiWithRawResponse:
        return self._with_raw_response


class DaemonTaskDefinitionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDaemonTaskDefinitionErrorBody]:
        """Deletes the specified daemon task definition. After a daemon task definition is deleted, no new daemons can
        be created using this definition. Existing daemons that reference the deleted daemon task definition continue to
        run. A daemon task definition must be in an ACTIVE state to be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDaemonTaskDefinition"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_daemon_task_definition_error_mapper,
            request_options=request_options,
        )

    def describe_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetDescribeDaemonTaskDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDaemonTaskDefinitionErrorBody]:
        """Describes a daemon task definition. You can specify a family and revision to find information about a
        specific daemon task definition, or you can simply specify the family to find the latest ACTIVE revision in that
        family.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDaemonTaskDefinition"),
            headers=[
                param[XAmzTargetDescribeDaemonTaskDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_daemon_task_definition_error_mapper,
            request_options=request_options,
        )

    def list_daemon_task_definitions(
        self,
        x_amz_target: XAmzTargetListDaemonTaskDefinitionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDaemonTaskDefinitionsErrorBody]:
        """Returns a list of daemon task definitions that are registered to your account. You can filter the results by
        family name, status, or both to find daemon task definitions that match your criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDaemonTaskDefinitions"),
            headers=[
                param[XAmzTargetListDaemonTaskDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_daemon_task_definitions_error_mapper,
            request_options=request_options,
        )

    def register_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetRegisterDaemonTaskDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterDaemonTaskDefinitionErrorBody]:
        """Registers a new daemon task definition from the supplied family and containerDefinitions. Optionally, you can
        add data volumes to your containers with the volumes parameter. For more information, see Daemon task
        definitions in the Amazon Elastic Container Service Developer Guide. A daemon task definition is a template that
        describes the containers that form a daemon. Daemons deploy cross-cutting software agents such as security
        monitoring, telemetry, and logging across your Amazon ECS infrastructure. Each time you call
        RegisterDaemonTaskDefinition, a new revision of the daemon task definition is created. You can't modify a
        revision after you register it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterDaemonTaskDefinition"),
            headers=[
                param[XAmzTargetRegisterDaemonTaskDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_daemon_task_definition_error_mapper,
            request_options=request_options,
        )


class AsyncDaemonTaskDefinitionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDaemonTaskDefinitionErrorBody]:
        """Deletes the specified daemon task definition. After a daemon task definition is deleted, no new daemons can
        be created using this definition. Existing daemons that reference the deleted daemon task definition continue to
        run. A daemon task definition must be in an ACTIVE state to be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDaemonTaskDefinition"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_daemon_task_definition_error_mapper,
            request_options=request_options,
        )

    async def describe_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetDescribeDaemonTaskDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDaemonTaskDefinitionErrorBody]:
        """Describes a daemon task definition. You can specify a family and revision to find information about a
        specific daemon task definition, or you can simply specify the family to find the latest ACTIVE revision in that
        family.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDaemonTaskDefinition"),
            headers=[
                param[XAmzTargetDescribeDaemonTaskDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_daemon_task_definition_error_mapper,
            request_options=request_options,
        )

    async def list_daemon_task_definitions(
        self,
        x_amz_target: XAmzTargetListDaemonTaskDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDaemonTaskDefinitionsErrorBody]:
        """Returns a list of daemon task definitions that are registered to your account. You can filter the results by
        family name, status, or both to find daemon task definitions that match your criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDaemonTaskDefinitions"),
            headers=[
                param[XAmzTargetListDaemonTaskDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_daemon_task_definitions_error_mapper,
            request_options=request_options,
        )

    async def register_daemon_task_definition(
        self,
        x_amz_target: XAmzTargetRegisterDaemonTaskDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterDaemonTaskDefinitionErrorBody]:
        """Registers a new daemon task definition from the supplied family and containerDefinitions. Optionally, you can
        add data volumes to your containers with the volumes parameter. For more information, see Daemon task
        definitions in the Amazon Elastic Container Service Developer Guide. A daemon task definition is a template that
        describes the containers that form a daemon. Daemons deploy cross-cutting software agents such as security
        monitoring, telemetry, and logging across your Amazon ECS infrastructure. Each time you call
        RegisterDaemonTaskDefinition, a new revision of the daemon task definition is created. You can't modify a
        revision after you register it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterDaemonTaskDefinition"),
            headers=[
                param[XAmzTargetRegisterDaemonTaskDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_daemon_task_definition_error_mapper,
            request_options=request_options,
        )
