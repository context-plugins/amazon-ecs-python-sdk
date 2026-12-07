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
from ..errors.continue_service_deployment_error import (
    ContinueServiceDeploymentErrorBody,
    continue_service_deployment_error_mapper,
)
from ..errors.describe_daemon_deployments_error import (
    DescribeDaemonDeploymentsErrorBody,
    describe_daemon_deployments_error_mapper,
)
from ..errors.describe_daemon_revisions_error import (
    DescribeDaemonRevisionsErrorBody,
    describe_daemon_revisions_error_mapper,
)
from ..errors.describe_gateway_resources_error import (
    DescribeGatewayResourcesErrorBody,
    describe_gateway_resources_error_mapper,
)
from ..errors.describe_gateway_route_error import DescribeGatewayRouteErrorBody, describe_gateway_route_error_mapper
from ..errors.describe_service_revisions_error import (
    DescribeServiceRevisionsErrorBody,
    describe_service_revisions_error_mapper,
)
from ..errors.discover_poll_endpoint_error import DiscoverPollEndpointErrorBody, discover_poll_endpoint_error_mapper
from ..errors.execute_command_error import ExecuteCommandErrorBody, execute_command_error_mapper
from ..errors.get_task_protection_error import GetTaskProtectionErrorBody, get_task_protection_error_mapper
from ..errors.list_daemon_deployments_error import ListDaemonDeploymentsErrorBody, list_daemon_deployments_error_mapper
from ..errors.list_gateway_cluster_associations_error import (
    ListGatewayClusterAssociationsErrorBody,
    list_gateway_cluster_associations_error_mapper,
)
from ..errors.list_gateway_routes_error import ListGatewayRoutesErrorBody, list_gateway_routes_error_mapper
from ..errors.list_services_by_namespace_error import (
    ListServicesByNamespaceErrorBody,
    list_services_by_namespace_error_mapper,
)
from ..errors.list_tags_for_resource2_error import ListTagsForResource2ErrorBody, list_tags_for_resource2_error_mapper
from ..errors.list_task_definition_families_error import (
    ListTaskDefinitionFamiliesErrorBody,
    list_task_definition_families_error_mapper,
)
from ..errors.put_account_setting_default_error import (
    PutAccountSettingDefaultErrorBody,
    put_account_setting_default_error_mapper,
)
from ..errors.put_cluster_capacity_providers_error import (
    PutClusterCapacityProvidersErrorBody,
    put_cluster_capacity_providers_error_mapper,
)
from ..errors.submit_attachment_state_changes_error import (
    SubmitAttachmentStateChangesErrorBody,
    submit_attachment_state_changes_error_mapper,
)
from ..errors.submit_container_state_change_error import (
    SubmitContainerStateChangeErrorBody,
    submit_container_state_change_error_mapper,
)
from ..errors.submit_task_state_change_error import (
    SubmitTaskStateChangeErrorBody,
    submit_task_state_change_error_mapper,
)
from ..errors.tag_resource2_error import TagResource2ErrorBody, tag_resource2_error_mapper
from ..errors.untag_resource2_error import UntagResource2ErrorBody, untag_resource2_error_mapper
from ..errors.update_cluster_settings_error import UpdateClusterSettingsErrorBody, update_cluster_settings_error_mapper
from ..errors.update_container_agent_error import UpdateContainerAgentErrorBody, update_container_agent_error_mapper
from ..errors.update_container_instances_state_error import (
    UpdateContainerInstancesStateErrorBody,
    update_container_instances_state_error_mapper,
)
from ..errors.update_service_primary_task_set_error import (
    UpdateServicePrimaryTaskSetErrorBody,
    update_service_primary_task_set_error_mapper,
)
from ..errors.update_task_protection_error import UpdateTaskProtectionErrorBody, update_task_protection_error_mapper
from ..models.enums.x_amz_target_amazon_ec2_container_service_operations_api import (
    XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr,
)
from ..models.enums.x_amz_target_describe_daemon_deployments import XAmzTargetDescribeDaemonDeploymentsOrStr
from ..models.enums.x_amz_target_describe_daemon_revisions import XAmzTargetDescribeDaemonRevisionsOrStr
from ..models.enums.x_amz_target_describe_gateway_resources import XAmzTargetDescribeGatewayResourcesOrStr
from ..models.enums.x_amz_target_describe_gateway_route import XAmzTargetDescribeGatewayRouteOrStr
from ..models.enums.x_amz_target_describe_service_revisions import XAmzTargetDescribeServiceRevisionsOrStr
from ..models.enums.x_amz_target_discover_poll_endpoint import XAmzTargetDiscoverPollEndpointOrStr
from ..models.enums.x_amz_target_execute_command import XAmzTargetExecuteCommandOrStr
from ..models.enums.x_amz_target_get_task_protection import XAmzTargetGetTaskProtectionOrStr
from ..models.enums.x_amz_target_list_daemon_deployments import XAmzTargetListDaemonDeploymentsOrStr
from ..models.enums.x_amz_target_list_gateway_cluster_associations import XAmzTargetListGatewayClusterAssociationsOrStr
from ..models.enums.x_amz_target_list_gateway_routes import XAmzTargetListGatewayRoutesOrStr
from ..models.enums.x_amz_target_list_services_by_namespace import XAmzTargetListServicesByNamespaceOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_list_task_definition_families import XAmzTargetListTaskDefinitionFamiliesOrStr
from ..models.enums.x_amz_target_put_account_setting_default import XAmzTargetPutAccountSettingDefaultOrStr
from ..models.enums.x_amz_target_put_cluster_capacity_providers import XAmzTargetPutClusterCapacityProvidersOrStr
from ..models.enums.x_amz_target_submit_attachment_state_changes import XAmzTargetSubmitAttachmentStateChangesOrStr
from ..models.enums.x_amz_target_submit_container_state_change import XAmzTargetSubmitContainerStateChangeOrStr
from ..models.enums.x_amz_target_submit_task_state_change import XAmzTargetSubmitTaskStateChangeOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_cluster_settings import XAmzTargetUpdateClusterSettingsOrStr
from ..models.enums.x_amz_target_update_container_agent import XAmzTargetUpdateContainerAgentOrStr
from ..models.enums.x_amz_target_update_container_instances_state import XAmzTargetUpdateContainerInstancesStateOrStr
from ..models.enums.x_amz_target_update_service_primary_task_set import XAmzTargetUpdateServicePrimaryTaskSetOrStr
from ..models.enums.x_amz_target_update_task_protection import XAmzTargetUpdateTaskProtectionOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def continue_service_deployment(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Continues or rolls back an Amazon ECS service deployment that is paused at a lifecycle hook. When a service
        deployment reaches a lifecycle stage that has a PAUSE hook configured, the deployment pauses and waits for an
        explicit action. Use this API to either continue the deployment to the next stage or roll back to the previous
        service revision. To find the hookId of the paused hook, call DescribeServiceDeployments and inspect the
        lifecycleHookDetails field. For more information, see Continuing Amazon ECS service deployments in the Amazon
        Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException;
                ServiceDeploymentNotFoundException; UnsupportedFeatureException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.continue_service_deployment(x_amz_target, request_options=request_options)
        )

    def describe_daemon_deployments(
        self,
        x_amz_target: XAmzTargetDescribeDaemonDeploymentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your daemon deployments. A daemon deployment orchestrates the progressive rollout of
        daemon task updates across container instances managed by the daemon's capacity providers. Each deployment
        includes circuit breaker and alarm-based rollback capabilities.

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
            self._with_raw_response.describe_daemon_deployments(x_amz_target, request_options=request_options)
        )

    def describe_daemon_revisions(
        self,
        x_amz_target: XAmzTargetDescribeDaemonRevisionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your daemon revisions. A daemon revision is a snapshot of a daemon's configuration
        at the time a deployment was initiated. It captures the daemon task definition, container images, tag
        propagation, and execute command settings. Daemon revisions are immutable.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_daemon_revisions(x_amz_target, request_options=request_options))

    def describe_gateway_resources(
        self,
        x_amz_target: XAmzTargetDescribeGatewayResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the infrastructure that a gateway has created and manages, so that you can follow the traffic path
        from top-level shared resources, such as load balancers, to the service-specific resources represented as
        gateway routes. Responses include only the Amazon Resource Names (ARNs) of gateway-managed infrastructure. For
        the current state of a resource, describe it with the corresponding Amazon Web Services service (Elastic Load
        Balancing, Amazon EC2, or Amazon Web Services Certificate Manager). The results are paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; GatewayNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_gateway_resources(x_amz_target, request_options=request_options))

    def describe_gateway_route(
        self, x_amz_target: XAmzTargetDescribeGatewayRouteOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes a gateway route, including its status, the service it routes traffic to, and the service-specific
        infrastructure, such as target groups and listener rules, that the gateway manages for it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; ResourceNotFoundException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_gateway_route(x_amz_target, request_options=request_options))

    def describe_service_revisions(
        self,
        x_amz_target: XAmzTargetDescribeServiceRevisionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more service revisions. A service revision is a version of the service that includes the
        values for the Amazon ECS resources (for example, task definition) and the environment resources (for example,
        load balancers, subnets, and security groups). For more information, see Amazon ECS service revisions. You can't
        describe a service revision that was created before October 25, 2024.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_service_revisions(x_amz_target, request_options=request_options))

    def discover_poll_endpoint(
        self, x_amz_target: XAmzTargetDiscoverPollEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.
        Returns an endpoint for the Amazon ECS agent to poll for updates.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.discover_poll_endpoint(x_amz_target, request_options=request_options))

    def execute_command(
        self, x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Runs a command remotely on a container within a task. If you use a condition key in your IAM policy to refine
        the conditions for the policy statement, for example limit the actions to a specific cluster, you receive an
        AccessDeniedException when there is a mismatch between the condition key value and the corresponding parameter
        value. For information about required permissions and considerations, see Using Amazon ECS Exec for debugging in
        the Amazon ECS Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                TargetNotConnectedException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.execute_command(x_amz_target, request_options=request_options))

    def get_task_protection(
        self, x_amz_target: XAmzTargetGetTaskProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the protection status of tasks in an Amazon ECS service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ResourceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_task_protection(x_amz_target, request_options=request_options))

    def list_daemon_deployments(
        self, x_amz_target: XAmzTargetListDaemonDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of daemon deployments for a specified daemon. You can filter the results by status or creation
        time.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_daemon_deployments(x_amz_target, request_options=request_options))

    def list_gateway_cluster_associations(
        self,
        x_amz_target: XAmzTargetListGatewayClusterAssociationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of the associations between gateways and clusters. You can filter the results by gateway,
        cluster, and status. The results are paginated. We recommend that you use pagination to ensure that the
        operation returns quickly and successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; UnsupportedFeatureException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_gateway_cluster_associations(x_amz_target, request_options=request_options)
        )

    def list_gateway_routes(
        self, x_amz_target: XAmzTargetListGatewayRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of gateway routes. A gateway route represents the association between a service and a gateway
        and the service-specific infrastructure the gateway manages for it. You can filter the results by gateway,
        cluster, service, container port name, and status. The results are paginated. We recommend that you use
        pagination to ensure that the operation returns quickly and successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; GatewayNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_gateway_routes(x_amz_target, request_options=request_options))

    def list_services_by_namespace(
        self,
        x_amz_target: XAmzTargetListServicesByNamespaceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This operation lists all of the services that are associated with a Cloud Map namespace. This list might
        include services in different clusters. In contrast, ListServices can only list services in one cluster at a
        time. If you need to filter the list of services in a single cluster by various parameters, use ListServices.
        For more information, see Service Connect in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; NamespaceNotFoundException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_services_by_namespace(x_amz_target, request_options=request_options))

    def list_tags_for_resource2(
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
        return unwrap(self._with_raw_response.list_tags_for_resource2(x_amz_target, request_options=request_options))

    def list_task_definition_families(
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
            self._with_raw_response.list_task_definition_families(x_amz_target, request_options=request_options)
        )

    def put_account_setting_default(
        self,
        x_amz_target: XAmzTargetPutAccountSettingDefaultOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an account setting for all users on an account for whom no individual account setting has been
        specified. Account settings are set on a per-Region basis.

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
            self._with_raw_response.put_account_setting_default(x_amz_target, request_options=request_options)
        )

    def put_cluster_capacity_providers(
        self,
        x_amz_target: XAmzTargetPutClusterCapacityProvidersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the available capacity providers and the default capacity provider strategy for a cluster. You must
        specify both the available capacity providers and a default capacity provider strategy for the cluster. If the
        specified cluster has existing capacity providers associated with it, you must specify all existing capacity
        providers in addition to any new ones you want to add. Any existing capacity providers that are associated with
        a cluster that are omitted from a PutClusterCapacityProviders API call will be disassociated with the cluster.
        You can only disassociate an existing capacity provider from a cluster if it's not being used by any existing
        tasks. When creating a service or running a task on a cluster, if no capacity provider or launch type is
        specified, then the cluster's default capacity provider strategy is used. We recommend that you define a default
        capacity provider strategy for your cluster. However, you must specify an empty array ([]) to bypass defining a
        default strategy. Amazon ECS Managed Instances doesn't support this, because when you create a capacity provider
        with Amazon ECS Managed Instances, it becomes available only within the specified cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ResourceInUseException; UpdateInProgressException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_cluster_capacity_providers(x_amz_target, request_options=request_options)
        )

    def submit_attachment_state_changes(
        self,
        x_amz_target: XAmzTargetSubmitAttachmentStateChangesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that an attachment changed states.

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
            self._with_raw_response.submit_attachment_state_changes(x_amz_target, request_options=request_options)
        )

    def submit_container_state_change(
        self,
        x_amz_target: XAmzTargetSubmitContainerStateChangeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that a container changed states.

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
            self._with_raw_response.submit_container_state_change(x_amz_target, request_options=request_options)
        )

    def submit_task_state_change(
        self, x_amz_target: XAmzTargetSubmitTaskStateChangeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that a task changed states.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.submit_task_state_change(x_amz_target, request_options=request_options))

    def tag_resource2(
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
        return unwrap(self._with_raw_response.tag_resource2(x_amz_target, request_options=request_options))

    def untag_resource2(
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
        return unwrap(self._with_raw_response.untag_resource2(x_amz_target, request_options=request_options))

    def update_cluster_settings(
        self, x_amz_target: XAmzTargetUpdateClusterSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the settings to use for a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UpdateInProgressException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_cluster_settings(x_amz_target, request_options=request_options))

    def update_container_agent(
        self, x_amz_target: XAmzTargetUpdateContainerAgentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the Amazon ECS container agent on a specified container instance. Updating the Amazon ECS container
        agent doesn't interrupt running tasks or services on the container instance. The process for updating the agent
        differs depending on whether your container instance was launched with the Amazon ECS-optimized AMI or another
        operating system. The UpdateContainerAgent API isn't supported for container instances using the Amazon
        ECS-optimized Amazon Linux 2 (arm64) AMI. To update the container agent, you can update the ecs-init package.
        This updates the agent. For more information, see Updating the Amazon ECS container agent in the Amazon Elastic
        Container Service Developer Guide. Agent updates with the UpdateContainerAgent API operation do not apply to
        Windows container instances. We recommend that you launch new container instances to update the agent version in
        your Windows clusters. The UpdateContainerAgent API requires an Amazon ECS-optimized AMI or Amazon Linux AMI
        with the ecs-init service installed and running. For help updating the Amazon ECS container agent on other
        operating systems, see Manually updating the Amazon ECS container agent in the Amazon Elastic Container S

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                MissingVersionException; NoUpdateAvailableException; UpdateInProgressException ServerException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.update_container_agent(x_amz_target, request_options=request_options))

    def update_container_instances_state(
        self,
        x_amz_target: XAmzTargetUpdateContainerInstancesStateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the status of an Amazon ECS container instance. Once a container instance has reached an ACTIVE
        state, you can change the status of a container instance to DRAINING to manually remove an instance from a
        cluster, for example to perform system updates, update the Docker daemon, or scale down the cluster size. A
        container instance can't be changed to DRAINING until it has reached an ACTIVE status. If the instance is in any
        other status, an error will be received. When you set a container instance to DRAINING, Amazon ECS prevents new
        tasks from being scheduled for placement on the container instance and replacement service tasks are started on
        other container instances in the cluster if the resources are available. Service tasks on the container instance
        that are in the PENDING state are stopped immediately. Service tasks on the container instance that are in the
        RUNNING state are stopped and replaced according to the service's deployment configuration parameters,
        minimumHealthyPercent and maximumPercent. You can change the deployment configuration of your service using
        UpdateService. If minimumHealthyPercent is below 100%, the scheduler can ignore desiredCount temporarily dur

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
            self._with_raw_response.update_container_instances_state(x_amz_target, request_options=request_options)
        )

    def update_service_primary_task_set(
        self,
        x_amz_target: XAmzTargetUpdateServicePrimaryTaskSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies which task set in a service is the primary task set. Any parameters that are updated on the primary
        task set in a service will transition to the service. This is used when a service uses the EXTERNAL deployment
        controller type. For more information, see Amazon ECS Deployment Types in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotActiveException; ServiceNotFoundException; TaskSetNotFoundException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_service_primary_task_set(x_amz_target, request_options=request_options)
        )

    def update_task_protection(
        self, x_amz_target: XAmzTargetUpdateTaskProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the protection status of a task. You can set protectionEnabled to true to protect your task from
        termination during scale-in events from Service Autoscaling or deployments. Task-protection, by default, expires
        after 2 hours at which point Amazon ECS clears the protectionEnabled property making the task eligible for
        termination by a subsequent scale-in event. You can specify a custom expiration period for task protection from
        1 minute to up to 2,880 minutes (48 hours). To specify the custom expiration period, set the expiresInMinutes
        property. The expiresInMinutes property is always reset when you invoke this operation for a task that already
        has protectionEnabled set to true. You can keep extending the protection expiration period of a task by invoking
        this operation repeatedly. To learn more about Amazon ECS task protection, see Task scale-in protection in the
        Amazon Elastic Container Service Developer Guide . This operation is only supported for tasks belonging to an
        Amazon ECS service. Invoking this operation for a standalone task will result in an TASK_NOT_VALID failure. For
        more information, see API failure reasons. If you prefer to set task protection from within the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ResourceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_task_protection(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def continue_service_deployment(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Continues or rolls back an Amazon ECS service deployment that is paused at a lifecycle hook. When a service
        deployment reaches a lifecycle stage that has a PAUSE hook configured, the deployment pauses and waits for an
        explicit action. Use this API to either continue the deployment to the next stage or roll back to the previous
        service revision. To find the hookId of the paused hook, call DescribeServiceDeployments and inspect the
        lifecycleHookDetails field. For more information, see Continuing Amazon ECS service deployments in the Amazon
        Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException;
                ServiceDeploymentNotFoundException; UnsupportedFeatureException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.continue_service_deployment(x_amz_target, request_options=request_options)
        )

    async def describe_daemon_deployments(
        self,
        x_amz_target: XAmzTargetDescribeDaemonDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your daemon deployments. A daemon deployment orchestrates the progressive rollout of
        daemon task updates across container instances managed by the daemon's capacity providers. Each deployment
        includes circuit breaker and alarm-based rollback capabilities.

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
            await self._with_raw_response.describe_daemon_deployments(x_amz_target, request_options=request_options)
        )

    async def describe_daemon_revisions(
        self,
        x_amz_target: XAmzTargetDescribeDaemonRevisionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your daemon revisions. A daemon revision is a snapshot of a daemon's configuration
        at the time a deployment was initiated. It captures the daemon task definition, container images, tag
        propagation, and execute command settings. Daemon revisions are immutable.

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
            await self._with_raw_response.describe_daemon_revisions(x_amz_target, request_options=request_options)
        )

    async def describe_gateway_resources(
        self,
        x_amz_target: XAmzTargetDescribeGatewayResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the infrastructure that a gateway has created and manages, so that you can follow the traffic path
        from top-level shared resources, such as load balancers, to the service-specific resources represented as
        gateway routes. Responses include only the Amazon Resource Names (ARNs) of gateway-managed infrastructure. For
        the current state of a resource, describe it with the corresponding Amazon Web Services service (Elastic Load
        Balancing, Amazon EC2, or Amazon Web Services Certificate Manager). The results are paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; GatewayNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_gateway_resources(x_amz_target, request_options=request_options)
        )

    async def describe_gateway_route(
        self,
        x_amz_target: XAmzTargetDescribeGatewayRouteOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a gateway route, including its status, the service it routes traffic to, and the service-specific
        infrastructure, such as target groups and listener rules, that the gateway manages for it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; ResourceNotFoundException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_gateway_route(x_amz_target, request_options=request_options)
        )

    async def describe_service_revisions(
        self,
        x_amz_target: XAmzTargetDescribeServiceRevisionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more service revisions. A service revision is a version of the service that includes the
        values for the Amazon ECS resources (for example, task definition) and the environment resources (for example,
        load balancers, subnets, and security groups). For more information, see Amazon ECS service revisions. You can't
        describe a service revision that was created before October 25, 2024.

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
            await self._with_raw_response.describe_service_revisions(x_amz_target, request_options=request_options)
        )

    async def discover_poll_endpoint(
        self,
        x_amz_target: XAmzTargetDiscoverPollEndpointOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.
        Returns an endpoint for the Amazon ECS agent to poll for updates.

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
            await self._with_raw_response.discover_poll_endpoint(x_amz_target, request_options=request_options)
        )

    async def execute_command(
        self, x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Runs a command remotely on a container within a task. If you use a condition key in your IAM policy to refine
        the conditions for the policy statement, for example limit the actions to a specific cluster, you receive an
        AccessDeniedException when there is a mismatch between the condition key value and the corresponding parameter
        value. For information about required permissions and considerations, see Using Amazon ECS Exec for debugging in
        the Amazon ECS Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                TargetNotConnectedException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.execute_command(x_amz_target, request_options=request_options))

    async def get_task_protection(
        self,
        x_amz_target: XAmzTargetGetTaskProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the protection status of tasks in an Amazon ECS service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ResourceNotFoundException; UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_task_protection(x_amz_target, request_options=request_options))

    async def list_daemon_deployments(
        self,
        x_amz_target: XAmzTargetListDaemonDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of daemon deployments for a specified daemon. You can filter the results by status or creation
        time.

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
            await self._with_raw_response.list_daemon_deployments(x_amz_target, request_options=request_options)
        )

    async def list_gateway_cluster_associations(
        self,
        x_amz_target: XAmzTargetListGatewayClusterAssociationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of the associations between gateways and clusters. You can filter the results by gateway,
        cluster, and status. The results are paginated. We recommend that you use pagination to ensure that the
        operation returns quickly and successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; UnsupportedFeatureException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_gateway_cluster_associations(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_gateway_routes(
        self,
        x_amz_target: XAmzTargetListGatewayRoutesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of gateway routes. A gateway route represents the association between a service and a gateway
        and the service-specific infrastructure the gateway manages for it. You can filter the results by gateway,
        cluster, service, container port name, and status. The results are paginated. We recommend that you use
        pagination to ensure that the operation returns quickly and successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; GatewayNotFoundException; InvalidParameterException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_gateway_routes(x_amz_target, request_options=request_options))

    async def list_services_by_namespace(
        self,
        x_amz_target: XAmzTargetListServicesByNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This operation lists all of the services that are associated with a Cloud Map namespace. This list might
        include services in different clusters. In contrast, ListServices can only list services in one cluster at a
        time. If you need to filter the list of services in a single cluster by various parameters, use ListServices.
        For more information, see Service Connect in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException; NamespaceNotFoundException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_services_by_namespace(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource2(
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
            await self._with_raw_response.list_tags_for_resource2(x_amz_target, request_options=request_options)
        )

    async def list_task_definition_families(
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
            await self._with_raw_response.list_task_definition_families(x_amz_target, request_options=request_options)
        )

    async def put_account_setting_default(
        self,
        x_amz_target: XAmzTargetPutAccountSettingDefaultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an account setting for all users on an account for whom no individual account setting has been
        specified. Account settings are set on a per-Region basis.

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
            await self._with_raw_response.put_account_setting_default(x_amz_target, request_options=request_options)
        )

    async def put_cluster_capacity_providers(
        self,
        x_amz_target: XAmzTargetPutClusterCapacityProvidersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the available capacity providers and the default capacity provider strategy for a cluster. You must
        specify both the available capacity providers and a default capacity provider strategy for the cluster. If the
        specified cluster has existing capacity providers associated with it, you must specify all existing capacity
        providers in addition to any new ones you want to add. Any existing capacity providers that are associated with
        a cluster that are omitted from a PutClusterCapacityProviders API call will be disassociated with the cluster.
        You can only disassociate an existing capacity provider from a cluster if it's not being used by any existing
        tasks. When creating a service or running a task on a cluster, if no capacity provider or launch type is
        specified, then the cluster's default capacity provider strategy is used. We recommend that you define a default
        capacity provider strategy for your cluster. However, you must specify an empty array ([]) to bypass defining a
        default strategy. Amazon ECS Managed Instances doesn't support this, because when you create a capacity provider
        with Amazon ECS Managed Instances, it becomes available only within the specified cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ResourceInUseException; UpdateInProgressException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_cluster_capacity_providers(x_amz_target, request_options=request_options)
        )

    async def submit_attachment_state_changes(
        self,
        x_amz_target: XAmzTargetSubmitAttachmentStateChangesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that an attachment changed states.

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
            await self._with_raw_response.submit_attachment_state_changes(x_amz_target, request_options=request_options)
        )

    async def submit_container_state_change(
        self,
        x_amz_target: XAmzTargetSubmitContainerStateChangeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that a container changed states.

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
            await self._with_raw_response.submit_container_state_change(x_amz_target, request_options=request_options)
        )

    async def submit_task_state_change(
        self,
        x_amz_target: XAmzTargetSubmitTaskStateChangeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that a task changed states.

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
            await self._with_raw_response.submit_task_state_change(x_amz_target, request_options=request_options)
        )

    async def tag_resource2(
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
        return unwrap(await self._with_raw_response.tag_resource2(x_amz_target, request_options=request_options))

    async def untag_resource2(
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
        return unwrap(await self._with_raw_response.untag_resource2(x_amz_target, request_options=request_options))

    async def update_cluster_settings(
        self,
        x_amz_target: XAmzTargetUpdateClusterSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the settings to use for a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                UpdateInProgressException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_cluster_settings(x_amz_target, request_options=request_options)
        )

    async def update_container_agent(
        self,
        x_amz_target: XAmzTargetUpdateContainerAgentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the Amazon ECS container agent on a specified container instance. Updating the Amazon ECS container
        agent doesn't interrupt running tasks or services on the container instance. The process for updating the agent
        differs depending on whether your container instance was launched with the Amazon ECS-optimized AMI or another
        operating system. The UpdateContainerAgent API isn't supported for container instances using the Amazon
        ECS-optimized Amazon Linux 2 (arm64) AMI. To update the container agent, you can update the ecs-init package.
        This updates the agent. For more information, see Updating the Amazon ECS container agent in the Amazon Elastic
        Container Service Developer Guide. Agent updates with the UpdateContainerAgent API operation do not apply to
        Windows container instances. We recommend that you launch new container instances to update the agent version in
        your Windows clusters. The UpdateContainerAgent API requires an Amazon ECS-optimized AMI or Amazon Linux AMI
        with the ecs-init service installed and running. For help updating the Amazon ECS container agent on other
        operating systems, see Manually updating the Amazon ECS container agent in the Amazon Elastic Container S

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                MissingVersionException; NoUpdateAvailableException; UpdateInProgressException ServerException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_container_agent(x_amz_target, request_options=request_options)
        )

    async def update_container_instances_state(
        self,
        x_amz_target: XAmzTargetUpdateContainerInstancesStateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the status of an Amazon ECS container instance. Once a container instance has reached an ACTIVE
        state, you can change the status of a container instance to DRAINING to manually remove an instance from a
        cluster, for example to perform system updates, update the Docker daemon, or scale down the cluster size. A
        container instance can't be changed to DRAINING until it has reached an ACTIVE status. If the instance is in any
        other status, an error will be received. When you set a container instance to DRAINING, Amazon ECS prevents new
        tasks from being scheduled for placement on the container instance and replacement service tasks are started on
        other container instances in the cluster if the resources are available. Service tasks on the container instance
        that are in the PENDING state are stopped immediately. Service tasks on the container instance that are in the
        RUNNING state are stopped and replaced according to the service's deployment configuration parameters,
        minimumHealthyPercent and maximumPercent. You can change the deployment configuration of your service using
        UpdateService. If minimumHealthyPercent is below 100%, the scheduler can ignore desiredCount temporarily dur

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
            await self._with_raw_response.update_container_instances_state(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_service_primary_task_set(
        self,
        x_amz_target: XAmzTargetUpdateServicePrimaryTaskSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies which task set in a service is the primary task set. Any parameters that are updated on the primary
        task set in a service will transition to the service. This is used when a service uses the EXTERNAL deployment
        controller type. For more information, see Amazon ECS Deployment Types in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; ClusterNotFoundException; InvalidParameterException;
                ServiceNotActiveException; ServiceNotFoundException; TaskSetNotFoundException;
                UnsupportedFeatureException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_service_primary_task_set(x_amz_target, request_options=request_options)
        )

    async def update_task_protection(
        self,
        x_amz_target: XAmzTargetUpdateTaskProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the protection status of a task. You can set protectionEnabled to true to protect your task from
        termination during scale-in events from Service Autoscaling or deployments. Task-protection, by default, expires
        after 2 hours at which point Amazon ECS clears the protectionEnabled property making the task eligible for
        termination by a subsequent scale-in event. You can specify a custom expiration period for task protection from
        1 minute to up to 2,880 minutes (48 hours). To specify the custom expiration period, set the expiresInMinutes
        property. The expiresInMinutes property is always reset when you invoke this operation for a task that already
        has protectionEnabled set to true. You can keep extending the protection expiration period of a task by invoking
        this operation repeatedly. To learn more about Amazon ECS task protection, see Task scale-in protection in the
        Amazon Elastic Container Service Developer Guide . This operation is only supported for tasks belonging to an
        Amazon ECS service. Invoking this operation for a standalone task will result in an TASK_NOT_VALID failure. For
        more information, see API failure reasons. If you prefer to set task protection from within the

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
            await self._with_raw_response.update_task_protection(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def continue_service_deployment(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ContinueServiceDeploymentErrorBody]:
        """Continues or rolls back an Amazon ECS service deployment that is paused at a lifecycle hook. When a service
        deployment reaches a lifecycle stage that has a PAUSE hook configured, the deployment pauses and waits for an
        explicit action. Use this API to either continue the deployment to the next stage or roll back to the previous
        service revision. To find the hookId of the paused hook, call DescribeServiceDeployments and inspect the
        lifecycleHookDetails field. For more information, see Continuing Amazon ECS service deployments in the Amazon
        Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ContinueServiceDeployment"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=continue_service_deployment_error_mapper,
            request_options=request_options,
        )

    def describe_daemon_deployments(
        self,
        x_amz_target: XAmzTargetDescribeDaemonDeploymentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDaemonDeploymentsErrorBody]:
        """Describes one or more of your daemon deployments. A daemon deployment orchestrates the progressive rollout of
        daemon task updates across container instances managed by the daemon's capacity providers. Each deployment
        includes circuit breaker and alarm-based rollback capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDaemonDeployments"),
            headers=[
                param[XAmzTargetDescribeDaemonDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_daemon_deployments_error_mapper,
            request_options=request_options,
        )

    def describe_daemon_revisions(
        self,
        x_amz_target: XAmzTargetDescribeDaemonRevisionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDaemonRevisionsErrorBody]:
        """Describes one or more of your daemon revisions. A daemon revision is a snapshot of a daemon's configuration
        at the time a deployment was initiated. It captures the daemon task definition, container images, tag
        propagation, and execute command settings. Daemon revisions are immutable.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDaemonRevisions"),
            headers=[
                param[XAmzTargetDescribeDaemonRevisionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_daemon_revisions_error_mapper,
            request_options=request_options,
        )

    def describe_gateway_resources(
        self,
        x_amz_target: XAmzTargetDescribeGatewayResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGatewayResourcesErrorBody]:
        """Returns the infrastructure that a gateway has created and manages, so that you can follow the traffic path
        from top-level shared resources, such as load balancers, to the service-specific resources represented as
        gateway routes. Responses include only the Amazon Resource Names (ARNs) of gateway-managed infrastructure. For
        the current state of a resource, describe it with the corresponding Amazon Web Services service (Elastic Load
        Balancing, Amazon EC2, or Amazon Web Services Certificate Manager). The results are paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeGatewayResources"),
            headers=[
                param[XAmzTargetDescribeGatewayResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_gateway_resources_error_mapper,
            request_options=request_options,
        )

    def describe_gateway_route(
        self, x_amz_target: XAmzTargetDescribeGatewayRouteOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeGatewayRouteErrorBody]:
        """Describes a gateway route, including its status, the service it routes traffic to, and the service-specific
        infrastructure, such as target groups and listener rules, that the gateway manages for it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeGatewayRoute"),
            headers=[
                param[XAmzTargetDescribeGatewayRouteOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_gateway_route_error_mapper,
            request_options=request_options,
        )

    def describe_service_revisions(
        self,
        x_amz_target: XAmzTargetDescribeServiceRevisionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServiceRevisionsErrorBody]:
        """Describes one or more service revisions. A service revision is a version of the service that includes the
        values for the Amazon ECS resources (for example, task definition) and the environment resources (for example,
        load balancers, subnets, and security groups). For more information, see Amazon ECS service revisions. You can't
        describe a service revision that was created before October 25, 2024.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeServiceRevisions"),
            headers=[
                param[XAmzTargetDescribeServiceRevisionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_service_revisions_error_mapper,
            request_options=request_options,
        )

    def discover_poll_endpoint(
        self, x_amz_target: XAmzTargetDiscoverPollEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DiscoverPollEndpointErrorBody]:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.
        Returns an endpoint for the Amazon ECS agent to poll for updates.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DiscoverPollEndpoint"),
            headers=[
                param[XAmzTargetDiscoverPollEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=discover_poll_endpoint_error_mapper,
            request_options=request_options,
        )

    def execute_command(
        self, x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ExecuteCommandErrorBody]:
        """Runs a command remotely on a container within a task. If you use a condition key in your IAM policy to refine
        the conditions for the policy statement, for example limit the actions to a specific cluster, you receive an
        AccessDeniedException when there is a mismatch between the condition key value and the corresponding parameter
        value. For information about required permissions and considerations, see Using Amazon ECS Exec for debugging in
        the Amazon ECS Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExecuteCommand"),
            headers=[
                param[XAmzTargetExecuteCommandOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=execute_command_error_mapper,
            request_options=request_options,
        )

    def get_task_protection(
        self, x_amz_target: XAmzTargetGetTaskProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTaskProtectionErrorBody]:
        """Retrieves the protection status of tasks in an Amazon ECS service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTaskProtection"),
            headers=[
                param[XAmzTargetGetTaskProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_task_protection_error_mapper,
            request_options=request_options,
        )

    def list_daemon_deployments(
        self, x_amz_target: XAmzTargetListDaemonDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDaemonDeploymentsErrorBody]:
        """Returns a list of daemon deployments for a specified daemon. You can filter the results by status or creation
        time.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDaemonDeployments"),
            headers=[
                param[XAmzTargetListDaemonDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_daemon_deployments_error_mapper,
            request_options=request_options,
        )

    def list_gateway_cluster_associations(
        self,
        x_amz_target: XAmzTargetListGatewayClusterAssociationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGatewayClusterAssociationsErrorBody]:
        """Returns a list of the associations between gateways and clusters. You can filter the results by gateway,
        cluster, and status. The results are paginated. We recommend that you use pagination to ensure that the
        operation returns quickly and successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGatewayClusterAssociations"),
            headers=[
                param[XAmzTargetListGatewayClusterAssociationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_gateway_cluster_associations_error_mapper,
            request_options=request_options,
        )

    def list_gateway_routes(
        self, x_amz_target: XAmzTargetListGatewayRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGatewayRoutesErrorBody]:
        """Returns a list of gateway routes. A gateway route represents the association between a service and a gateway
        and the service-specific infrastructure the gateway manages for it. You can filter the results by gateway,
        cluster, service, container port name, and status. The results are paginated. We recommend that you use
        pagination to ensure that the operation returns quickly and successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGatewayRoutes"),
            headers=[
                param[XAmzTargetListGatewayRoutesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_gateway_routes_error_mapper,
            request_options=request_options,
        )

    def list_services_by_namespace(
        self,
        x_amz_target: XAmzTargetListServicesByNamespaceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListServicesByNamespaceErrorBody]:
        """This operation lists all of the services that are associated with a Cloud Map namespace. This list might
        include services in different clusters. In contrast, ListServices can only list services in one cluster at a
        time. If you need to filter the list of services in a single cluster by various parameters, use ListServices.
        For more information, see Service Connect in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListServicesByNamespace"),
            headers=[
                param[XAmzTargetListServicesByNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_services_by_namespace_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource2(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResource2ErrorBody]:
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
            error_mapper=list_tags_for_resource2_error_mapper,
            request_options=request_options,
        )

    def list_task_definition_families(
        self,
        x_amz_target: XAmzTargetListTaskDefinitionFamiliesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTaskDefinitionFamiliesErrorBody]:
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
            error_mapper=list_task_definition_families_error_mapper,
            request_options=request_options,
        )

    def put_account_setting_default(
        self,
        x_amz_target: XAmzTargetPutAccountSettingDefaultOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutAccountSettingDefaultErrorBody]:
        """Modifies an account setting for all users on an account for whom no individual account setting has been
        specified. Account settings are set on a per-Region basis.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAccountSettingDefault"),
            headers=[
                param[XAmzTargetPutAccountSettingDefaultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_account_setting_default_error_mapper,
            request_options=request_options,
        )

    def put_cluster_capacity_providers(
        self,
        x_amz_target: XAmzTargetPutClusterCapacityProvidersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutClusterCapacityProvidersErrorBody]:
        """Modifies the available capacity providers and the default capacity provider strategy for a cluster. You must
        specify both the available capacity providers and a default capacity provider strategy for the cluster. If the
        specified cluster has existing capacity providers associated with it, you must specify all existing capacity
        providers in addition to any new ones you want to add. Any existing capacity providers that are associated with
        a cluster that are omitted from a PutClusterCapacityProviders API call will be disassociated with the cluster.
        You can only disassociate an existing capacity provider from a cluster if it's not being used by any existing
        tasks. When creating a service or running a task on a cluster, if no capacity provider or launch type is
        specified, then the cluster's default capacity provider strategy is used. We recommend that you define a default
        capacity provider strategy for your cluster. However, you must specify an empty array ([]) to bypass defining a
        default strategy. Amazon ECS Managed Instances doesn't support this, because when you create a capacity provider
        with Amazon ECS Managed Instances, it becomes available only within the specified cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutClusterCapacityProviders"),
            headers=[
                param[XAmzTargetPutClusterCapacityProvidersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_cluster_capacity_providers_error_mapper,
            request_options=request_options,
        )

    def submit_attachment_state_changes(
        self,
        x_amz_target: XAmzTargetSubmitAttachmentStateChangesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SubmitAttachmentStateChangesErrorBody]:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that an attachment changed states.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SubmitAttachmentStateChanges"),
            headers=[
                param[XAmzTargetSubmitAttachmentStateChangesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=submit_attachment_state_changes_error_mapper,
            request_options=request_options,
        )

    def submit_container_state_change(
        self,
        x_amz_target: XAmzTargetSubmitContainerStateChangeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SubmitContainerStateChangeErrorBody]:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that a container changed states.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SubmitContainerStateChange"),
            headers=[
                param[XAmzTargetSubmitContainerStateChangeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=submit_container_state_change_error_mapper,
            request_options=request_options,
        )

    def submit_task_state_change(
        self, x_amz_target: XAmzTargetSubmitTaskStateChangeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SubmitTaskStateChangeErrorBody]:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that a task changed states.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SubmitTaskStateChange"),
            headers=[
                param[XAmzTargetSubmitTaskStateChangeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=submit_task_state_change_error_mapper,
            request_options=request_options,
        )

    def tag_resource2(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResource2ErrorBody]:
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
            error_mapper=tag_resource2_error_mapper,
            request_options=request_options,
        )

    def untag_resource2(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResource2ErrorBody]:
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
            error_mapper=untag_resource2_error_mapper,
            request_options=request_options,
        )

    def update_cluster_settings(
        self, x_amz_target: XAmzTargetUpdateClusterSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateClusterSettingsErrorBody]:
        """Modifies the settings to use for a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateClusterSettings"),
            headers=[
                param[XAmzTargetUpdateClusterSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_cluster_settings_error_mapper,
            request_options=request_options,
        )

    def update_container_agent(
        self, x_amz_target: XAmzTargetUpdateContainerAgentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateContainerAgentErrorBody]:
        """Updates the Amazon ECS container agent on a specified container instance. Updating the Amazon ECS container
        agent doesn't interrupt running tasks or services on the container instance. The process for updating the agent
        differs depending on whether your container instance was launched with the Amazon ECS-optimized AMI or another
        operating system. The UpdateContainerAgent API isn't supported for container instances using the Amazon
        ECS-optimized Amazon Linux 2 (arm64) AMI. To update the container agent, you can update the ecs-init package.
        This updates the agent. For more information, see Updating the Amazon ECS container agent in the Amazon Elastic
        Container Service Developer Guide. Agent updates with the UpdateContainerAgent API operation do not apply to
        Windows container instances. We recommend that you launch new container instances to update the agent version in
        your Windows clusters. The UpdateContainerAgent API requires an Amazon ECS-optimized AMI or Amazon Linux AMI
        with the ecs-init service installed and running. For help updating the Amazon ECS container agent on other
        operating systems, see Manually updating the Amazon ECS container agent in the Amazon Elastic Container S

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerAgent"),
            headers=[
                param[XAmzTargetUpdateContainerAgentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_container_agent_error_mapper,
            request_options=request_options,
        )

    def update_container_instances_state(
        self,
        x_amz_target: XAmzTargetUpdateContainerInstancesStateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContainerInstancesStateErrorBody]:
        """Modifies the status of an Amazon ECS container instance. Once a container instance has reached an ACTIVE
        state, you can change the status of a container instance to DRAINING to manually remove an instance from a
        cluster, for example to perform system updates, update the Docker daemon, or scale down the cluster size. A
        container instance can't be changed to DRAINING until it has reached an ACTIVE status. If the instance is in any
        other status, an error will be received. When you set a container instance to DRAINING, Amazon ECS prevents new
        tasks from being scheduled for placement on the container instance and replacement service tasks are started on
        other container instances in the cluster if the resources are available. Service tasks on the container instance
        that are in the PENDING state are stopped immediately. Service tasks on the container instance that are in the
        RUNNING state are stopped and replaced according to the service's deployment configuration parameters,
        minimumHealthyPercent and maximumPercent. You can change the deployment configuration of your service using
        UpdateService. If minimumHealthyPercent is below 100%, the scheduler can ignore desiredCount temporarily dur

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerInstancesState"),
            headers=[
                param[XAmzTargetUpdateContainerInstancesStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_container_instances_state_error_mapper,
            request_options=request_options,
        )

    def update_service_primary_task_set(
        self,
        x_amz_target: XAmzTargetUpdateServicePrimaryTaskSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateServicePrimaryTaskSetErrorBody]:
        """Modifies which task set in a service is the primary task set. Any parameters that are updated on the primary
        task set in a service will transition to the service. This is used when a service uses the EXTERNAL deployment
        controller type. For more information, see Amazon ECS Deployment Types in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateServicePrimaryTaskSet"),
            headers=[
                param[XAmzTargetUpdateServicePrimaryTaskSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_service_primary_task_set_error_mapper,
            request_options=request_options,
        )

    def update_task_protection(
        self, x_amz_target: XAmzTargetUpdateTaskProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTaskProtectionErrorBody]:
        """Updates the protection status of a task. You can set protectionEnabled to true to protect your task from
        termination during scale-in events from Service Autoscaling or deployments. Task-protection, by default, expires
        after 2 hours at which point Amazon ECS clears the protectionEnabled property making the task eligible for
        termination by a subsequent scale-in event. You can specify a custom expiration period for task protection from
        1 minute to up to 2,880 minutes (48 hours). To specify the custom expiration period, set the expiresInMinutes
        property. The expiresInMinutes property is always reset when you invoke this operation for a task that already
        has protectionEnabled set to true. You can keep extending the protection expiration period of a task by invoking
        this operation repeatedly. To learn more about Amazon ECS task protection, see Task scale-in protection in the
        Amazon Elastic Container Service Developer Guide . This operation is only supported for tasks belonging to an
        Amazon ECS service. Invoking this operation for a standalone task will result in an TASK_NOT_VALID failure. For
        more information, see API failure reasons. If you prefer to set task protection from within the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTaskProtection"),
            headers=[
                param[XAmzTargetUpdateTaskProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_task_protection_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def continue_service_deployment(
        self,
        x_amz_target: XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ContinueServiceDeploymentErrorBody]:
        """Continues or rolls back an Amazon ECS service deployment that is paused at a lifecycle hook. When a service
        deployment reaches a lifecycle stage that has a PAUSE hook configured, the deployment pauses and waits for an
        explicit action. Use this API to either continue the deployment to the next stage or roll back to the previous
        service revision. To find the hookId of the paused hook, call DescribeServiceDeployments and inspect the
        lifecycleHookDetails field. For more information, see Continuing Amazon ECS service deployments in the Amazon
        Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ContinueServiceDeployment"),
            headers=[
                param[XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=continue_service_deployment_error_mapper,
            request_options=request_options,
        )

    async def describe_daemon_deployments(
        self,
        x_amz_target: XAmzTargetDescribeDaemonDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDaemonDeploymentsErrorBody]:
        """Describes one or more of your daemon deployments. A daemon deployment orchestrates the progressive rollout of
        daemon task updates across container instances managed by the daemon's capacity providers. Each deployment
        includes circuit breaker and alarm-based rollback capabilities.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDaemonDeployments"),
            headers=[
                param[XAmzTargetDescribeDaemonDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_daemon_deployments_error_mapper,
            request_options=request_options,
        )

    async def describe_daemon_revisions(
        self,
        x_amz_target: XAmzTargetDescribeDaemonRevisionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDaemonRevisionsErrorBody]:
        """Describes one or more of your daemon revisions. A daemon revision is a snapshot of a daemon's configuration
        at the time a deployment was initiated. It captures the daemon task definition, container images, tag
        propagation, and execute command settings. Daemon revisions are immutable.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDaemonRevisions"),
            headers=[
                param[XAmzTargetDescribeDaemonRevisionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_daemon_revisions_error_mapper,
            request_options=request_options,
        )

    async def describe_gateway_resources(
        self,
        x_amz_target: XAmzTargetDescribeGatewayResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGatewayResourcesErrorBody]:
        """Returns the infrastructure that a gateway has created and manages, so that you can follow the traffic path
        from top-level shared resources, such as load balancers, to the service-specific resources represented as
        gateway routes. Responses include only the Amazon Resource Names (ARNs) of gateway-managed infrastructure. For
        the current state of a resource, describe it with the corresponding Amazon Web Services service (Elastic Load
        Balancing, Amazon EC2, or Amazon Web Services Certificate Manager). The results are paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeGatewayResources"),
            headers=[
                param[XAmzTargetDescribeGatewayResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_gateway_resources_error_mapper,
            request_options=request_options,
        )

    async def describe_gateway_route(
        self,
        x_amz_target: XAmzTargetDescribeGatewayRouteOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGatewayRouteErrorBody]:
        """Describes a gateway route, including its status, the service it routes traffic to, and the service-specific
        infrastructure, such as target groups and listener rules, that the gateway manages for it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeGatewayRoute"),
            headers=[
                param[XAmzTargetDescribeGatewayRouteOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_gateway_route_error_mapper,
            request_options=request_options,
        )

    async def describe_service_revisions(
        self,
        x_amz_target: XAmzTargetDescribeServiceRevisionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServiceRevisionsErrorBody]:
        """Describes one or more service revisions. A service revision is a version of the service that includes the
        values for the Amazon ECS resources (for example, task definition) and the environment resources (for example,
        load balancers, subnets, and security groups). For more information, see Amazon ECS service revisions. You can't
        describe a service revision that was created before October 25, 2024.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeServiceRevisions"),
            headers=[
                param[XAmzTargetDescribeServiceRevisionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_service_revisions_error_mapper,
            request_options=request_options,
        )

    async def discover_poll_endpoint(
        self,
        x_amz_target: XAmzTargetDiscoverPollEndpointOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DiscoverPollEndpointErrorBody]:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.
        Returns an endpoint for the Amazon ECS agent to poll for updates.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DiscoverPollEndpoint"),
            headers=[
                param[XAmzTargetDiscoverPollEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=discover_poll_endpoint_error_mapper,
            request_options=request_options,
        )

    async def execute_command(
        self, x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ExecuteCommandErrorBody]:
        """Runs a command remotely on a container within a task. If you use a condition key in your IAM policy to refine
        the conditions for the policy statement, for example limit the actions to a specific cluster, you receive an
        AccessDeniedException when there is a mismatch between the condition key value and the corresponding parameter
        value. For information about required permissions and considerations, see Using Amazon ECS Exec for debugging in
        the Amazon ECS Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ExecuteCommand"),
            headers=[
                param[XAmzTargetExecuteCommandOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=execute_command_error_mapper,
            request_options=request_options,
        )

    async def get_task_protection(
        self,
        x_amz_target: XAmzTargetGetTaskProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTaskProtectionErrorBody]:
        """Retrieves the protection status of tasks in an Amazon ECS service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTaskProtection"),
            headers=[
                param[XAmzTargetGetTaskProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_task_protection_error_mapper,
            request_options=request_options,
        )

    async def list_daemon_deployments(
        self,
        x_amz_target: XAmzTargetListDaemonDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDaemonDeploymentsErrorBody]:
        """Returns a list of daemon deployments for a specified daemon. You can filter the results by status or creation
        time.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDaemonDeployments"),
            headers=[
                param[XAmzTargetListDaemonDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_daemon_deployments_error_mapper,
            request_options=request_options,
        )

    async def list_gateway_cluster_associations(
        self,
        x_amz_target: XAmzTargetListGatewayClusterAssociationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGatewayClusterAssociationsErrorBody]:
        """Returns a list of the associations between gateways and clusters. You can filter the results by gateway,
        cluster, and status. The results are paginated. We recommend that you use pagination to ensure that the
        operation returns quickly and successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGatewayClusterAssociations"),
            headers=[
                param[XAmzTargetListGatewayClusterAssociationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_gateway_cluster_associations_error_mapper,
            request_options=request_options,
        )

    async def list_gateway_routes(
        self,
        x_amz_target: XAmzTargetListGatewayRoutesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGatewayRoutesErrorBody]:
        """Returns a list of gateway routes. A gateway route represents the association between a service and a gateway
        and the service-specific infrastructure the gateway manages for it. You can filter the results by gateway,
        cluster, service, container port name, and status. The results are paginated. We recommend that you use
        pagination to ensure that the operation returns quickly and successfully.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGatewayRoutes"),
            headers=[
                param[XAmzTargetListGatewayRoutesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_gateway_routes_error_mapper,
            request_options=request_options,
        )

    async def list_services_by_namespace(
        self,
        x_amz_target: XAmzTargetListServicesByNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListServicesByNamespaceErrorBody]:
        """This operation lists all of the services that are associated with a Cloud Map namespace. This list might
        include services in different clusters. In contrast, ListServices can only list services in one cluster at a
        time. If you need to filter the list of services in a single cluster by various parameters, use ListServices.
        For more information, see Service Connect in the Amazon Elastic Container Service Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListServicesByNamespace"),
            headers=[
                param[XAmzTargetListServicesByNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_services_by_namespace_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource2(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResource2ErrorBody]:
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
            error_mapper=list_tags_for_resource2_error_mapper,
            request_options=request_options,
        )

    async def list_task_definition_families(
        self,
        x_amz_target: XAmzTargetListTaskDefinitionFamiliesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTaskDefinitionFamiliesErrorBody]:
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
            error_mapper=list_task_definition_families_error_mapper,
            request_options=request_options,
        )

    async def put_account_setting_default(
        self,
        x_amz_target: XAmzTargetPutAccountSettingDefaultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutAccountSettingDefaultErrorBody]:
        """Modifies an account setting for all users on an account for whom no individual account setting has been
        specified. Account settings are set on a per-Region basis.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAccountSettingDefault"),
            headers=[
                param[XAmzTargetPutAccountSettingDefaultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_account_setting_default_error_mapper,
            request_options=request_options,
        )

    async def put_cluster_capacity_providers(
        self,
        x_amz_target: XAmzTargetPutClusterCapacityProvidersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutClusterCapacityProvidersErrorBody]:
        """Modifies the available capacity providers and the default capacity provider strategy for a cluster. You must
        specify both the available capacity providers and a default capacity provider strategy for the cluster. If the
        specified cluster has existing capacity providers associated with it, you must specify all existing capacity
        providers in addition to any new ones you want to add. Any existing capacity providers that are associated with
        a cluster that are omitted from a PutClusterCapacityProviders API call will be disassociated with the cluster.
        You can only disassociate an existing capacity provider from a cluster if it's not being used by any existing
        tasks. When creating a service or running a task on a cluster, if no capacity provider or launch type is
        specified, then the cluster's default capacity provider strategy is used. We recommend that you define a default
        capacity provider strategy for your cluster. However, you must specify an empty array ([]) to bypass defining a
        default strategy. Amazon ECS Managed Instances doesn't support this, because when you create a capacity provider
        with Amazon ECS Managed Instances, it becomes available only within the specified cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutClusterCapacityProviders"),
            headers=[
                param[XAmzTargetPutClusterCapacityProvidersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_cluster_capacity_providers_error_mapper,
            request_options=request_options,
        )

    async def submit_attachment_state_changes(
        self,
        x_amz_target: XAmzTargetSubmitAttachmentStateChangesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SubmitAttachmentStateChangesErrorBody]:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that an attachment changed states.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SubmitAttachmentStateChanges"),
            headers=[
                param[XAmzTargetSubmitAttachmentStateChangesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=submit_attachment_state_changes_error_mapper,
            request_options=request_options,
        )

    async def submit_container_state_change(
        self,
        x_amz_target: XAmzTargetSubmitContainerStateChangeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SubmitContainerStateChangeErrorBody]:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that a container changed states.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SubmitContainerStateChange"),
            headers=[
                param[XAmzTargetSubmitContainerStateChangeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=submit_container_state_change_error_mapper,
            request_options=request_options,
        )

    async def submit_task_state_change(
        self,
        x_amz_target: XAmzTargetSubmitTaskStateChangeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SubmitTaskStateChangeErrorBody]:
        """This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent
        to acknowledge that a task changed states.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SubmitTaskStateChange"),
            headers=[
                param[XAmzTargetSubmitTaskStateChangeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=submit_task_state_change_error_mapper,
            request_options=request_options,
        )

    async def tag_resource2(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResource2ErrorBody]:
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
            error_mapper=tag_resource2_error_mapper,
            request_options=request_options,
        )

    async def untag_resource2(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResource2ErrorBody]:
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
            error_mapper=untag_resource2_error_mapper,
            request_options=request_options,
        )

    async def update_cluster_settings(
        self,
        x_amz_target: XAmzTargetUpdateClusterSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateClusterSettingsErrorBody]:
        """Modifies the settings to use for a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateClusterSettings"),
            headers=[
                param[XAmzTargetUpdateClusterSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_cluster_settings_error_mapper,
            request_options=request_options,
        )

    async def update_container_agent(
        self,
        x_amz_target: XAmzTargetUpdateContainerAgentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContainerAgentErrorBody]:
        """Updates the Amazon ECS container agent on a specified container instance. Updating the Amazon ECS container
        agent doesn't interrupt running tasks or services on the container instance. The process for updating the agent
        differs depending on whether your container instance was launched with the Amazon ECS-optimized AMI or another
        operating system. The UpdateContainerAgent API isn't supported for container instances using the Amazon
        ECS-optimized Amazon Linux 2 (arm64) AMI. To update the container agent, you can update the ecs-init package.
        This updates the agent. For more information, see Updating the Amazon ECS container agent in the Amazon Elastic
        Container Service Developer Guide. Agent updates with the UpdateContainerAgent API operation do not apply to
        Windows container instances. We recommend that you launch new container instances to update the agent version in
        your Windows clusters. The UpdateContainerAgent API requires an Amazon ECS-optimized AMI or Amazon Linux AMI
        with the ecs-init service installed and running. For help updating the Amazon ECS container agent on other
        operating systems, see Manually updating the Amazon ECS container agent in the Amazon Elastic Container S

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerAgent"),
            headers=[
                param[XAmzTargetUpdateContainerAgentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_container_agent_error_mapper,
            request_options=request_options,
        )

    async def update_container_instances_state(
        self,
        x_amz_target: XAmzTargetUpdateContainerInstancesStateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContainerInstancesStateErrorBody]:
        """Modifies the status of an Amazon ECS container instance. Once a container instance has reached an ACTIVE
        state, you can change the status of a container instance to DRAINING to manually remove an instance from a
        cluster, for example to perform system updates, update the Docker daemon, or scale down the cluster size. A
        container instance can't be changed to DRAINING until it has reached an ACTIVE status. If the instance is in any
        other status, an error will be received. When you set a container instance to DRAINING, Amazon ECS prevents new
        tasks from being scheduled for placement on the container instance and replacement service tasks are started on
        other container instances in the cluster if the resources are available. Service tasks on the container instance
        that are in the PENDING state are stopped immediately. Service tasks on the container instance that are in the
        RUNNING state are stopped and replaced according to the service's deployment configuration parameters,
        minimumHealthyPercent and maximumPercent. You can change the deployment configuration of your service using
        UpdateService. If minimumHealthyPercent is below 100%, the scheduler can ignore desiredCount temporarily dur

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerInstancesState"),
            headers=[
                param[XAmzTargetUpdateContainerInstancesStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_container_instances_state_error_mapper,
            request_options=request_options,
        )

    async def update_service_primary_task_set(
        self,
        x_amz_target: XAmzTargetUpdateServicePrimaryTaskSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateServicePrimaryTaskSetErrorBody]:
        """Modifies which task set in a service is the primary task set. Any parameters that are updated on the primary
        task set in a service will transition to the service. This is used when a service uses the EXTERNAL deployment
        controller type. For more information, see Amazon ECS Deployment Types in the Amazon Elastic Container Service
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateServicePrimaryTaskSet"),
            headers=[
                param[XAmzTargetUpdateServicePrimaryTaskSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_service_primary_task_set_error_mapper,
            request_options=request_options,
        )

    async def update_task_protection(
        self,
        x_amz_target: XAmzTargetUpdateTaskProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateTaskProtectionErrorBody]:
        """Updates the protection status of a task. You can set protectionEnabled to true to protect your task from
        termination during scale-in events from Service Autoscaling or deployments. Task-protection, by default, expires
        after 2 hours at which point Amazon ECS clears the protectionEnabled property making the task eligible for
        termination by a subsequent scale-in event. You can specify a custom expiration period for task protection from
        1 minute to up to 2,880 minutes (48 hours). To specify the custom expiration period, set the expiresInMinutes
        property. The expiresInMinutes property is always reset when you invoke this operation for a task that already
        has protectionEnabled set to true. You can keep extending the protection expiration period of a task by invoking
        this operation repeatedly. To learn more about Amazon ECS task protection, see Task scale-in protection in the
        Amazon Elastic Container Service Developer Guide . This operation is only supported for tasks belonging to an
        Amazon ECS service. Invoking this operation for a standalone task will result in an TASK_NOT_VALID failure. For
        more information, see API failure reasons. If you prefer to set task protection from within the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTaskProtection"),
            headers=[
                param[XAmzTargetUpdateTaskProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_task_protection_error_mapper,
            request_options=request_options,
        )
