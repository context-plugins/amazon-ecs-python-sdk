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
from ..errors.delete_task_definitions_error import DeleteTaskDefinitionsErrorBody, delete_task_definitions_error_mapper
from ..errors.deregister_task_definition_error import (
    DeregisterTaskDefinitionErrorBody,
    deregister_task_definition_error_mapper,
)
from ..errors.describe_task_definition_error import (
    DescribeTaskDefinitionErrorBody,
    describe_task_definition_error_mapper,
)
from ..errors.list_tags_for_resource3_error import ListTagsForResource3ErrorBody, list_tags_for_resource3_error_mapper
from ..errors.list_task_definition_families2_error import (
    ListTaskDefinitionFamilies2ErrorBody,
    list_task_definition_families2_error_mapper,
)
from ..errors.list_task_definitions_error import ListTaskDefinitionsErrorBody, list_task_definitions_error_mapper
from ..errors.register_task_definition_error import (
    RegisterTaskDefinitionErrorBody,
    register_task_definition_error_mapper,
)
from ..errors.tag_resource3_error import TagResource3ErrorBody, tag_resource3_error_mapper
from ..errors.untag_resource3_error import UntagResource3ErrorBody, untag_resource3_error_mapper
from ..models.enums.x_amz_target_amazon_ec2_container_service_task_definitions_api import (
    XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
)
from ..models.enums.x_amz_target_delete_task_definitions import XAmzTargetDeleteTaskDefinitionsOrStr
from ..models.enums.x_amz_target_describe_task_definition import XAmzTargetDescribeTaskDefinitionOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_list_task_definition_families import XAmzTargetListTaskDefinitionFamiliesOrStr
from ..models.enums.x_amz_target_list_task_definitions import XAmzTargetListTaskDefinitionsOrStr
from ..models.enums.x_amz_target_register_task_definition import XAmzTargetRegisterTaskDefinitionOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..server.server import Server


class TaskDefinitions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TaskDefinitionsWithRawResponse(client, server, auth)

    def delete_task_definitions(
        self, x_amz_target: XAmzTargetDeleteTaskDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes one or more task definitions. You must deregister a task definition revision before you delete it.
        For more information, see DeregisterTaskDefinition. When you delete a task definition revision, it is
        immediately transitions from the INACTIVE to DELETE_IN_PROGRESS. Existing tasks and services that reference a
        DELETE_IN_PROGRESS task definition revision continue to run without disruption. Existing services that reference
        a DELETE_IN_PROGRESS task definition revision can still scale up or down by modifying the service's desired
        count. You can't use a DELETE_IN_PROGRESS task definition revision to run new tasks or create new services. You
        also can't update an existing service to reference a DELETE_IN_PROGRESS task definition revision. A task
        definition revision will stay in DELETE_IN_PROGRESS status until all the associated tasks and services have been
        terminated. When you delete all INACTIVE task definition revisions, the task definition name is not displayed in
        the console and not returned in the API. If a task definition revisions are in the DELETE_IN_PROGRESS state, the
        task definition name is displayed in the console and returned in the API. The task definition name is re

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_task_definitions(x_amz_target, request_options=request_options))

    def deregister_task_definition(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters the specified task definition by family and revision. Upon deregistration, the task definition is
        marked as INACTIVE. Existing tasks and services that reference an INACTIVE task definition continue to run
        without disruption. Existing services that reference an INACTIVE task definition can still scale up or down by
        modifying the service's desired count. If you want to delete a task definition revision, you must first
        deregister the task definition revision. You can't use an INACTIVE task definition to run new tasks or create
        new services, and you can't update an existing service to reference an INACTIVE task definition. However, there
        may be up to a 10-minute window following deregistration where these restrictions have not yet taken effect. At
        this time, INACTIVE task definitions remain discoverable in your account indefinitely. However, this behavior is
        subject to change in the future. We don't recommend that you rely on INACTIVE task definitions persisting beyond
        the lifecycle of any associated tasks and services. You must deregister a task definition revision before you
        delete it. For more information, see DeleteTaskDefinitions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.deregister_task_definition(x_amz_target, request_options=request_options))

    def describe_task_definition(
        self,
        x_amz_target: XAmzTargetDescribeTaskDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a task definition. You can specify a family and revision to find information about a specific task
        definition, or you can simply specify the family to find the latest ACTIVE revision in that family. You can only
        describe INACTIVE task definitions while an active task or service references them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_task_definition(x_amz_target, request_options=request_options))

    def list_tags_for_resource3(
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
        return unwrap(self._with_raw_response.list_tags_for_resource3(x_amz_target, request_options=request_options))

    def list_task_definition_families2(
        self,
        x_amz_target: XAmzTargetListTaskDefinitionFamiliesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of task definition families that are registered to your account. This list includes task
        definition families that no longer have any ACTIVE task definition revisions. You can filter out task definition
        families that don't contain any ACTIVE task definition revisions by setting the status parameter to ACTIVE. You
        can also filter the results with the familyPrefix parameter.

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
            self._with_raw_response.list_task_definition_families2(x_amz_target, request_options=request_options)
        )

    def list_task_definitions(
        self, x_amz_target: XAmzTargetListTaskDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of task definitions that are registered to your account. You can filter the results by family
        name with the familyPrefix parameter or by status with the status parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_task_definitions(x_amz_target, request_options=request_options))

    def register_task_definition(
        self,
        x_amz_target: XAmzTargetRegisterTaskDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers a new task definition from the supplied family and containerDefinitions. Optionally, you can add
        data volumes to your containers with the volumes parameter. For more information about task definition
        parameters and defaults, see Amazon ECS Task Definitions in the Amazon Elastic Container Service Developer
        Guide. You can specify a role for your task with the taskRoleArn parameter. When you specify a role for a task,
        its containers can then use the latest versions of the CLI or SDKs to make API requests to the Amazon Web
        Services services that are specified in the policy that's associated with the role. For more information, see
        IAM Roles for Tasks in the Amazon Elastic Container Service Developer Guide. You can specify a Docker networking
        mode for the containers in your task definition with the networkMode parameter. If you specify the awsvpc
        network mode, the task is allocated an elastic network interface, and you must specify a NetworkConfiguration
        when you create a service or run a task with the task definition. For more information, see Task Networking in
        the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; LimitExceededException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.register_task_definition(x_amz_target, request_options=request_options))

    def tag_resource3(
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
        return unwrap(self._with_raw_response.tag_resource3(x_amz_target, request_options=request_options))

    def untag_resource3(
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
        return unwrap(self._with_raw_response.untag_resource3(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TaskDefinitionsWithRawResponse:
        return self._with_raw_response


class AsyncTaskDefinitions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTaskDefinitionsWithRawResponse(client, server, auth)

    async def delete_task_definitions(
        self,
        x_amz_target: XAmzTargetDeleteTaskDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes one or more task definitions. You must deregister a task definition revision before you delete it.
        For more information, see DeregisterTaskDefinition. When you delete a task definition revision, it is
        immediately transitions from the INACTIVE to DELETE_IN_PROGRESS. Existing tasks and services that reference a
        DELETE_IN_PROGRESS task definition revision continue to run without disruption. Existing services that reference
        a DELETE_IN_PROGRESS task definition revision can still scale up or down by modifying the service's desired
        count. You can't use a DELETE_IN_PROGRESS task definition revision to run new tasks or create new services. You
        also can't update an existing service to reference a DELETE_IN_PROGRESS task definition revision. A task
        definition revision will stay in DELETE_IN_PROGRESS status until all the associated tasks and services have been
        terminated. When you delete all INACTIVE task definition revisions, the task definition name is not displayed in
        the console and not returned in the API. If a task definition revisions are in the DELETE_IN_PROGRESS state, the
        task definition name is displayed in the console and returned in the API. The task definition name is re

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
            await self._with_raw_response.delete_task_definitions(x_amz_target, request_options=request_options)
        )

    async def deregister_task_definition(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters the specified task definition by family and revision. Upon deregistration, the task definition is
        marked as INACTIVE. Existing tasks and services that reference an INACTIVE task definition continue to run
        without disruption. Existing services that reference an INACTIVE task definition can still scale up or down by
        modifying the service's desired count. If you want to delete a task definition revision, you must first
        deregister the task definition revision. You can't use an INACTIVE task definition to run new tasks or create
        new services, and you can't update an existing service to reference an INACTIVE task definition. However, there
        may be up to a 10-minute window following deregistration where these restrictions have not yet taken effect. At
        this time, INACTIVE task definitions remain discoverable in your account indefinitely. However, this behavior is
        subject to change in the future. We don't recommend that you rely on INACTIVE task definitions persisting beyond
        the lifecycle of any associated tasks and services. You must deregister a task definition revision before you
        delete it. For more information, see DeleteTaskDefinitions.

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
            await self._with_raw_response.deregister_task_definition(x_amz_target, request_options=request_options)
        )

    async def describe_task_definition(
        self,
        x_amz_target: XAmzTargetDescribeTaskDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a task definition. You can specify a family and revision to find information about a specific task
        definition, or you can simply specify the family to find the latest ACTIVE revision in that family. You can only
        describe INACTIVE task definitions while an active task or service references them.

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
            await self._with_raw_response.describe_task_definition(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource3(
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
            await self._with_raw_response.list_tags_for_resource3(x_amz_target, request_options=request_options)
        )

    async def list_task_definition_families2(
        self,
        x_amz_target: XAmzTargetListTaskDefinitionFamiliesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of task definition families that are registered to your account. This list includes task
        definition families that no longer have any ACTIVE task definition revisions. You can filter out task definition
        families that don't contain any ACTIVE task definition revisions by setting the status parameter to ACTIVE. You
        can also filter the results with the familyPrefix parameter.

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
            await self._with_raw_response.list_task_definition_families2(x_amz_target, request_options=request_options)
        )

    async def list_task_definitions(
        self,
        x_amz_target: XAmzTargetListTaskDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of task definitions that are registered to your account. You can filter the results by family
        name with the familyPrefix parameter or by status with the status parameter.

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
            await self._with_raw_response.list_task_definitions(x_amz_target, request_options=request_options)
        )

    async def register_task_definition(
        self,
        x_amz_target: XAmzTargetRegisterTaskDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers a new task definition from the supplied family and containerDefinitions. Optionally, you can add
        data volumes to your containers with the volumes parameter. For more information about task definition
        parameters and defaults, see Amazon ECS Task Definitions in the Amazon Elastic Container Service Developer
        Guide. You can specify a role for your task with the taskRoleArn parameter. When you specify a role for a task,
        its containers can then use the latest versions of the CLI or SDKs to make API requests to the Amazon Web
        Services services that are specified in the policy that's associated with the role. For more information, see
        IAM Roles for Tasks in the Amazon Elastic Container Service Developer Guide. You can specify a Docker networking
        mode for the containers in your task definition with the networkMode parameter. If you specify the awsvpc
        network mode, the task is allocated an elastic network interface, and you must specify a NetworkConfiguration
        when you create a service or run a task with the task definition. For more information, see Task Networking in
        the Amazon Elastic Container Service Developer Guide.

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
            await self._with_raw_response.register_task_definition(x_amz_target, request_options=request_options)
        )

    async def tag_resource3(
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
        return unwrap(await self._with_raw_response.tag_resource3(x_amz_target, request_options=request_options))

    async def untag_resource3(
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
        return unwrap(await self._with_raw_response.untag_resource3(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTaskDefinitionsWithRawResponse:
        return self._with_raw_response


class TaskDefinitionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_task_definitions(
        self, x_amz_target: XAmzTargetDeleteTaskDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTaskDefinitionsErrorBody]:
        """Deletes one or more task definitions. You must deregister a task definition revision before you delete it.
        For more information, see DeregisterTaskDefinition. When you delete a task definition revision, it is
        immediately transitions from the INACTIVE to DELETE_IN_PROGRESS. Existing tasks and services that reference a
        DELETE_IN_PROGRESS task definition revision continue to run without disruption. Existing services that reference
        a DELETE_IN_PROGRESS task definition revision can still scale up or down by modifying the service's desired
        count. You can't use a DELETE_IN_PROGRESS task definition revision to run new tasks or create new services. You
        also can't update an existing service to reference a DELETE_IN_PROGRESS task definition revision. A task
        definition revision will stay in DELETE_IN_PROGRESS status until all the associated tasks and services have been
        terminated. When you delete all INACTIVE task definition revisions, the task definition name is not displayed in
        the console and not returned in the API. If a task definition revisions are in the DELETE_IN_PROGRESS state, the
        task definition name is displayed in the console and returned in the API. The task definition name is re

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTaskDefinitions"),
            headers=[
                param[XAmzTargetDeleteTaskDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_task_definitions_error_mapper,
            request_options=request_options,
        )

    def deregister_task_definition(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterTaskDefinitionErrorBody]:
        """Deregisters the specified task definition by family and revision. Upon deregistration, the task definition is
        marked as INACTIVE. Existing tasks and services that reference an INACTIVE task definition continue to run
        without disruption. Existing services that reference an INACTIVE task definition can still scale up or down by
        modifying the service's desired count. If you want to delete a task definition revision, you must first
        deregister the task definition revision. You can't use an INACTIVE task definition to run new tasks or create
        new services, and you can't update an existing service to reference an INACTIVE task definition. However, there
        may be up to a 10-minute window following deregistration where these restrictions have not yet taken effect. At
        this time, INACTIVE task definitions remain discoverable in your account indefinitely. However, this behavior is
        subject to change in the future. We don't recommend that you rely on INACTIVE task definitions persisting beyond
        the lifecycle of any associated tasks and services. You must deregister a task definition revision before you
        delete it. For more information, see DeleteTaskDefinitions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterTaskDefinition"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_task_definition_error_mapper,
            request_options=request_options,
        )

    def describe_task_definition(
        self,
        x_amz_target: XAmzTargetDescribeTaskDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTaskDefinitionErrorBody]:
        """Describes a task definition. You can specify a family and revision to find information about a specific task
        definition, or you can simply specify the family to find the latest ACTIVE revision in that family. You can only
        describe INACTIVE task definitions while an active task or service references them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTaskDefinition"),
            headers=[
                param[XAmzTargetDescribeTaskDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_task_definition_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource3(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResource3ErrorBody]:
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
            error_mapper=list_tags_for_resource3_error_mapper,
            request_options=request_options,
        )

    def list_task_definition_families2(
        self,
        x_amz_target: XAmzTargetListTaskDefinitionFamiliesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTaskDefinitionFamilies2ErrorBody]:
        """Returns a list of task definition families that are registered to your account. This list includes task
        definition families that no longer have any ACTIVE task definition revisions. You can filter out task definition
        families that don't contain any ACTIVE task definition revisions by setting the status parameter to ACTIVE. You
        can also filter the results with the familyPrefix parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTaskDefinitionFamilies"),
            headers=[
                param[XAmzTargetListTaskDefinitionFamiliesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_task_definition_families2_error_mapper,
            request_options=request_options,
        )

    def list_task_definitions(
        self, x_amz_target: XAmzTargetListTaskDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTaskDefinitionsErrorBody]:
        """Returns a list of task definitions that are registered to your account. You can filter the results by family
        name with the familyPrefix parameter or by status with the status parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTaskDefinitions"),
            headers=[
                param[XAmzTargetListTaskDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_task_definitions_error_mapper,
            request_options=request_options,
        )

    def register_task_definition(
        self,
        x_amz_target: XAmzTargetRegisterTaskDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterTaskDefinitionErrorBody]:
        """Registers a new task definition from the supplied family and containerDefinitions. Optionally, you can add
        data volumes to your containers with the volumes parameter. For more information about task definition
        parameters and defaults, see Amazon ECS Task Definitions in the Amazon Elastic Container Service Developer
        Guide. You can specify a role for your task with the taskRoleArn parameter. When you specify a role for a task,
        its containers can then use the latest versions of the CLI or SDKs to make API requests to the Amazon Web
        Services services that are specified in the policy that's associated with the role. For more information, see
        IAM Roles for Tasks in the Amazon Elastic Container Service Developer Guide. You can specify a Docker networking
        mode for the containers in your task definition with the networkMode parameter. If you specify the awsvpc
        network mode, the task is allocated an elastic network interface, and you must specify a NetworkConfiguration
        when you create a service or run a task with the task definition. For more information, see Task Networking in
        the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterTaskDefinition"),
            headers=[
                param[XAmzTargetRegisterTaskDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_task_definition_error_mapper,
            request_options=request_options,
        )

    def tag_resource3(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResource3ErrorBody]:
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
            error_mapper=tag_resource3_error_mapper,
            request_options=request_options,
        )

    def untag_resource3(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResource3ErrorBody]:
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
            error_mapper=untag_resource3_error_mapper,
            request_options=request_options,
        )


class AsyncTaskDefinitionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_task_definitions(
        self,
        x_amz_target: XAmzTargetDeleteTaskDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTaskDefinitionsErrorBody]:
        """Deletes one or more task definitions. You must deregister a task definition revision before you delete it.
        For more information, see DeregisterTaskDefinition. When you delete a task definition revision, it is
        immediately transitions from the INACTIVE to DELETE_IN_PROGRESS. Existing tasks and services that reference a
        DELETE_IN_PROGRESS task definition revision continue to run without disruption. Existing services that reference
        a DELETE_IN_PROGRESS task definition revision can still scale up or down by modifying the service's desired
        count. You can't use a DELETE_IN_PROGRESS task definition revision to run new tasks or create new services. You
        also can't update an existing service to reference a DELETE_IN_PROGRESS task definition revision. A task
        definition revision will stay in DELETE_IN_PROGRESS status until all the associated tasks and services have been
        terminated. When you delete all INACTIVE task definition revisions, the task definition name is not displayed in
        the console and not returned in the API. If a task definition revisions are in the DELETE_IN_PROGRESS state, the
        task definition name is displayed in the console and returned in the API. The task definition name is re

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTaskDefinitions"),
            headers=[
                param[XAmzTargetDeleteTaskDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_task_definitions_error_mapper,
            request_options=request_options,
        )

    async def deregister_task_definition(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterTaskDefinitionErrorBody]:
        """Deregisters the specified task definition by family and revision. Upon deregistration, the task definition is
        marked as INACTIVE. Existing tasks and services that reference an INACTIVE task definition continue to run
        without disruption. Existing services that reference an INACTIVE task definition can still scale up or down by
        modifying the service's desired count. If you want to delete a task definition revision, you must first
        deregister the task definition revision. You can't use an INACTIVE task definition to run new tasks or create
        new services, and you can't update an existing service to reference an INACTIVE task definition. However, there
        may be up to a 10-minute window following deregistration where these restrictions have not yet taken effect. At
        this time, INACTIVE task definitions remain discoverable in your account indefinitely. However, this behavior is
        subject to change in the future. We don't recommend that you rely on INACTIVE task definitions persisting beyond
        the lifecycle of any associated tasks and services. You must deregister a task definition revision before you
        delete it. For more information, see DeleteTaskDefinitions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterTaskDefinition"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_task_definition_error_mapper,
            request_options=request_options,
        )

    async def describe_task_definition(
        self,
        x_amz_target: XAmzTargetDescribeTaskDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTaskDefinitionErrorBody]:
        """Describes a task definition. You can specify a family and revision to find information about a specific task
        definition, or you can simply specify the family to find the latest ACTIVE revision in that family. You can only
        describe INACTIVE task definitions while an active task or service references them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTaskDefinition"),
            headers=[
                param[XAmzTargetDescribeTaskDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_task_definition_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource3(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResource3ErrorBody]:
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
            error_mapper=list_tags_for_resource3_error_mapper,
            request_options=request_options,
        )

    async def list_task_definition_families2(
        self,
        x_amz_target: XAmzTargetListTaskDefinitionFamiliesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTaskDefinitionFamilies2ErrorBody]:
        """Returns a list of task definition families that are registered to your account. This list includes task
        definition families that no longer have any ACTIVE task definition revisions. You can filter out task definition
        families that don't contain any ACTIVE task definition revisions by setting the status parameter to ACTIVE. You
        can also filter the results with the familyPrefix parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTaskDefinitionFamilies"),
            headers=[
                param[XAmzTargetListTaskDefinitionFamiliesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_task_definition_families2_error_mapper,
            request_options=request_options,
        )

    async def list_task_definitions(
        self,
        x_amz_target: XAmzTargetListTaskDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTaskDefinitionsErrorBody]:
        """Returns a list of task definitions that are registered to your account. You can filter the results by family
        name with the familyPrefix parameter or by status with the status parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTaskDefinitions"),
            headers=[
                param[XAmzTargetListTaskDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_task_definitions_error_mapper,
            request_options=request_options,
        )

    async def register_task_definition(
        self,
        x_amz_target: XAmzTargetRegisterTaskDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterTaskDefinitionErrorBody]:
        """Registers a new task definition from the supplied family and containerDefinitions. Optionally, you can add
        data volumes to your containers with the volumes parameter. For more information about task definition
        parameters and defaults, see Amazon ECS Task Definitions in the Amazon Elastic Container Service Developer
        Guide. You can specify a role for your task with the taskRoleArn parameter. When you specify a role for a task,
        its containers can then use the latest versions of the CLI or SDKs to make API requests to the Amazon Web
        Services services that are specified in the policy that's associated with the role. For more information, see
        IAM Roles for Tasks in the Amazon Elastic Container Service Developer Guide. You can specify a Docker networking
        mode for the containers in your task definition with the networkMode parameter. If you specify the awsvpc
        network mode, the task is allocated an elastic network interface, and you must specify a NetworkConfiguration
        when you create a service or run a task with the task definition. For more information, see Task Networking in
        the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterTaskDefinition"),
            headers=[
                param[XAmzTargetRegisterTaskDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_task_definition_error_mapper,
            request_options=request_options,
        )

    async def tag_resource3(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResource3ErrorBody]:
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
            error_mapper=tag_resource3_error_mapper,
            request_options=request_options,
        )

    async def untag_resource3(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResource3ErrorBody]:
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
            error_mapper=untag_resource3_error_mapper,
            request_options=request_options,
        )
