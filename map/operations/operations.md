<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_ecs/apis/operations.py` · 27 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.continue_service_deployment

- **Route**: `POST /#ContinueServiceDeployment`
- **Auth**: `sigv4`
- **Signature**: `def continue_service_deployment(x_amz_target: XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ContinueServiceDeploymentErrorBody]`
- **Error**: `ContinueServiceDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_operations_api.py` |
| `ContinueServiceDeploymentErrorBody` | `amazon_ecs/errors/continue_service_deployment_error.py` |

### client.operations.describe_daemon_deployments

- **Route**: `POST /#DescribeDaemonDeployments`
- **Auth**: `sigv4`
- **Signature**: `def describe_daemon_deployments(x_amz_target: XAmzTargetDescribeDaemonDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDaemonDeploymentsErrorBody]`
- **Error**: `DescribeDaemonDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDaemonDeploymentsOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_daemon_deployments.py` |
| `DescribeDaemonDeploymentsErrorBody` | `amazon_ecs/errors/describe_daemon_deployments_error.py` |

### client.operations.describe_daemon_revisions

- **Route**: `POST /#DescribeDaemonRevisions`
- **Auth**: `sigv4`
- **Signature**: `def describe_daemon_revisions(x_amz_target: XAmzTargetDescribeDaemonRevisionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDaemonRevisionsErrorBody]`
- **Error**: `DescribeDaemonRevisionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDaemonRevisionsOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_daemon_revisions.py` |
| `DescribeDaemonRevisionsErrorBody` | `amazon_ecs/errors/describe_daemon_revisions_error.py` |

### client.operations.describe_gateway_resources

- **Route**: `POST /#DescribeGatewayResources`
- **Auth**: `sigv4`
- **Signature**: `def describe_gateway_resources(x_amz_target: XAmzTargetDescribeGatewayResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGatewayResourcesErrorBody]`
- **Error**: `DescribeGatewayResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGatewayResourcesOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_gateway_resources.py` |
| `DescribeGatewayResourcesErrorBody` | `amazon_ecs/errors/describe_gateway_resources_error.py` |

### client.operations.describe_gateway_route

- **Route**: `POST /#DescribeGatewayRoute`
- **Auth**: `sigv4`
- **Signature**: `def describe_gateway_route(x_amz_target: XAmzTargetDescribeGatewayRouteOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGatewayRouteErrorBody]`
- **Error**: `DescribeGatewayRouteErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGatewayRouteOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_gateway_route.py` |
| `DescribeGatewayRouteErrorBody` | `amazon_ecs/errors/describe_gateway_route_error.py` |

### client.operations.describe_service_revisions

- **Route**: `POST /#DescribeServiceRevisions`
- **Auth**: `sigv4`
- **Signature**: `def describe_service_revisions(x_amz_target: XAmzTargetDescribeServiceRevisionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeServiceRevisionsErrorBody]`
- **Error**: `DescribeServiceRevisionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeServiceRevisionsOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_service_revisions.py` |
| `DescribeServiceRevisionsErrorBody` | `amazon_ecs/errors/describe_service_revisions_error.py` |

### client.operations.discover_poll_endpoint

- **Route**: `POST /#DiscoverPollEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def discover_poll_endpoint(x_amz_target: XAmzTargetDiscoverPollEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DiscoverPollEndpointErrorBody]`
- **Error**: `DiscoverPollEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDiscoverPollEndpointOrStr` | `amazon_ecs/models/enums/x_amz_target_discover_poll_endpoint.py` |
| `DiscoverPollEndpointErrorBody` | `amazon_ecs/errors/discover_poll_endpoint_error.py` |

### client.operations.execute_command

- **Route**: `POST /#ExecuteCommand`
- **Auth**: `sigv4`
- **Signature**: `def execute_command(x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExecuteCommandErrorBody]`
- **Error**: `ExecuteCommandErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExecuteCommandOrStr` | `amazon_ecs/models/enums/x_amz_target_execute_command.py` |
| `ExecuteCommandErrorBody` | `amazon_ecs/errors/execute_command_error.py` |

### client.operations.get_task_protection

- **Route**: `POST /#GetTaskProtection`
- **Auth**: `sigv4`
- **Signature**: `def get_task_protection(x_amz_target: XAmzTargetGetTaskProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTaskProtectionErrorBody]`
- **Error**: `GetTaskProtectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTaskProtectionOrStr` | `amazon_ecs/models/enums/x_amz_target_get_task_protection.py` |
| `GetTaskProtectionErrorBody` | `amazon_ecs/errors/get_task_protection_error.py` |

### client.operations.list_daemon_deployments

- **Route**: `POST /#ListDaemonDeployments`
- **Auth**: `sigv4`
- **Signature**: `def list_daemon_deployments(x_amz_target: XAmzTargetListDaemonDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDaemonDeploymentsErrorBody]`
- **Error**: `ListDaemonDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDaemonDeploymentsOrStr` | `amazon_ecs/models/enums/x_amz_target_list_daemon_deployments.py` |
| `ListDaemonDeploymentsErrorBody` | `amazon_ecs/errors/list_daemon_deployments_error.py` |

### client.operations.list_gateway_cluster_associations

- **Route**: `POST /#ListGatewayClusterAssociations`
- **Auth**: `sigv4`
- **Signature**: `def list_gateway_cluster_associations(x_amz_target: XAmzTargetListGatewayClusterAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGatewayClusterAssociationsErrorBody]`
- **Error**: `ListGatewayClusterAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGatewayClusterAssociationsOrStr` | `amazon_ecs/models/enums/x_amz_target_list_gateway_cluster_associations.py` |
| `ListGatewayClusterAssociationsErrorBody` | `amazon_ecs/errors/list_gateway_cluster_associations_error.py` |

### client.operations.list_gateway_routes

- **Route**: `POST /#ListGatewayRoutes`
- **Auth**: `sigv4`
- **Signature**: `def list_gateway_routes(x_amz_target: XAmzTargetListGatewayRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGatewayRoutesErrorBody]`
- **Error**: `ListGatewayRoutesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGatewayRoutesOrStr` | `amazon_ecs/models/enums/x_amz_target_list_gateway_routes.py` |
| `ListGatewayRoutesErrorBody` | `amazon_ecs/errors/list_gateway_routes_error.py` |

### client.operations.list_services_by_namespace

- **Route**: `POST /#ListServicesByNamespace`
- **Auth**: `sigv4`
- **Signature**: `def list_services_by_namespace(x_amz_target: XAmzTargetListServicesByNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListServicesByNamespaceErrorBody]`
- **Error**: `ListServicesByNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListServicesByNamespaceOrStr` | `amazon_ecs/models/enums/x_amz_target_list_services_by_namespace.py` |
| `ListServicesByNamespaceErrorBody` | `amazon_ecs/errors/list_services_by_namespace_error.py` |

### client.operations.list_tags_for_resource2

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource2(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResource2ErrorBody]`
- **Error**: `ListTagsForResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResource2ErrorBody` | `amazon_ecs/errors/list_tags_for_resource2_error.py` |

### client.operations.list_task_definition_families

- **Route**: `POST /#ListTaskDefinitionFamilies`
- **Auth**: `sigv4`
- **Signature**: `def list_task_definition_families(x_amz_target: XAmzTargetListTaskDefinitionFamiliesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTaskDefinitionFamiliesErrorBody]`
- **Error**: `ListTaskDefinitionFamiliesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTaskDefinitionFamiliesOrStr` | `amazon_ecs/models/enums/x_amz_target_list_task_definition_families.py` |
| `ListTaskDefinitionFamiliesErrorBody` | `amazon_ecs/errors/list_task_definition_families_error.py` |

### client.operations.put_account_setting_default

- **Route**: `POST /#PutAccountSettingDefault`
- **Auth**: `sigv4`
- **Signature**: `def put_account_setting_default(x_amz_target: XAmzTargetPutAccountSettingDefaultOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAccountSettingDefaultErrorBody]`
- **Error**: `PutAccountSettingDefaultErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutAccountSettingDefaultOrStr` | `amazon_ecs/models/enums/x_amz_target_put_account_setting_default.py` |
| `PutAccountSettingDefaultErrorBody` | `amazon_ecs/errors/put_account_setting_default_error.py` |

### client.operations.put_cluster_capacity_providers

- **Route**: `POST /#PutClusterCapacityProviders`
- **Auth**: `sigv4`
- **Signature**: `def put_cluster_capacity_providers(x_amz_target: XAmzTargetPutClusterCapacityProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutClusterCapacityProvidersErrorBody]`
- **Error**: `PutClusterCapacityProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutClusterCapacityProvidersOrStr` | `amazon_ecs/models/enums/x_amz_target_put_cluster_capacity_providers.py` |
| `PutClusterCapacityProvidersErrorBody` | `amazon_ecs/errors/put_cluster_capacity_providers_error.py` |

### client.operations.submit_attachment_state_changes

- **Route**: `POST /#SubmitAttachmentStateChanges`
- **Auth**: `sigv4`
- **Signature**: `def submit_attachment_state_changes(x_amz_target: XAmzTargetSubmitAttachmentStateChangesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SubmitAttachmentStateChangesErrorBody]`
- **Error**: `SubmitAttachmentStateChangesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSubmitAttachmentStateChangesOrStr` | `amazon_ecs/models/enums/x_amz_target_submit_attachment_state_changes.py` |
| `SubmitAttachmentStateChangesErrorBody` | `amazon_ecs/errors/submit_attachment_state_changes_error.py` |

### client.operations.submit_container_state_change

- **Route**: `POST /#SubmitContainerStateChange`
- **Auth**: `sigv4`
- **Signature**: `def submit_container_state_change(x_amz_target: XAmzTargetSubmitContainerStateChangeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SubmitContainerStateChangeErrorBody]`
- **Error**: `SubmitContainerStateChangeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSubmitContainerStateChangeOrStr` | `amazon_ecs/models/enums/x_amz_target_submit_container_state_change.py` |
| `SubmitContainerStateChangeErrorBody` | `amazon_ecs/errors/submit_container_state_change_error.py` |

### client.operations.submit_task_state_change

- **Route**: `POST /#SubmitTaskStateChange`
- **Auth**: `sigv4`
- **Signature**: `def submit_task_state_change(x_amz_target: XAmzTargetSubmitTaskStateChangeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SubmitTaskStateChangeErrorBody]`
- **Error**: `SubmitTaskStateChangeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSubmitTaskStateChangeOrStr` | `amazon_ecs/models/enums/x_amz_target_submit_task_state_change.py` |
| `SubmitTaskStateChangeErrorBody` | `amazon_ecs/errors/submit_task_state_change_error.py` |

### client.operations.tag_resource2

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource2(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResource2ErrorBody]`
- **Error**: `TagResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_tag_resource.py` |
| `TagResource2ErrorBody` | `amazon_ecs/errors/tag_resource2_error.py` |

### client.operations.untag_resource2

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource2(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResource2ErrorBody]`
- **Error**: `UntagResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_untag_resource.py` |
| `UntagResource2ErrorBody` | `amazon_ecs/errors/untag_resource2_error.py` |

### client.operations.update_cluster_settings

- **Route**: `POST /#UpdateClusterSettings`
- **Auth**: `sigv4`
- **Signature**: `def update_cluster_settings(x_amz_target: XAmzTargetUpdateClusterSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateClusterSettingsErrorBody]`
- **Error**: `UpdateClusterSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateClusterSettingsOrStr` | `amazon_ecs/models/enums/x_amz_target_update_cluster_settings.py` |
| `UpdateClusterSettingsErrorBody` | `amazon_ecs/errors/update_cluster_settings_error.py` |

### client.operations.update_container_agent

- **Route**: `POST /#UpdateContainerAgent`
- **Auth**: `sigv4`
- **Signature**: `def update_container_agent(x_amz_target: XAmzTargetUpdateContainerAgentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateContainerAgentErrorBody]`
- **Error**: `UpdateContainerAgentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateContainerAgentOrStr` | `amazon_ecs/models/enums/x_amz_target_update_container_agent.py` |
| `UpdateContainerAgentErrorBody` | `amazon_ecs/errors/update_container_agent_error.py` |

### client.operations.update_container_instances_state

- **Route**: `POST /#UpdateContainerInstancesState`
- **Auth**: `sigv4`
- **Signature**: `def update_container_instances_state(x_amz_target: XAmzTargetUpdateContainerInstancesStateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateContainerInstancesStateErrorBody]`
- **Error**: `UpdateContainerInstancesStateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateContainerInstancesStateOrStr` | `amazon_ecs/models/enums/x_amz_target_update_container_instances_state.py` |
| `UpdateContainerInstancesStateErrorBody` | `amazon_ecs/errors/update_container_instances_state_error.py` |

### client.operations.update_service_primary_task_set

- **Route**: `POST /#UpdateServicePrimaryTaskSet`
- **Auth**: `sigv4`
- **Signature**: `def update_service_primary_task_set(x_amz_target: XAmzTargetUpdateServicePrimaryTaskSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateServicePrimaryTaskSetErrorBody]`
- **Error**: `UpdateServicePrimaryTaskSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateServicePrimaryTaskSetOrStr` | `amazon_ecs/models/enums/x_amz_target_update_service_primary_task_set.py` |
| `UpdateServicePrimaryTaskSetErrorBody` | `amazon_ecs/errors/update_service_primary_task_set_error.py` |

### client.operations.update_task_protection

- **Route**: `POST /#UpdateTaskProtection`
- **Auth**: `sigv4`
- **Signature**: `def update_task_protection(x_amz_target: XAmzTargetUpdateTaskProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTaskProtectionErrorBody]`
- **Error**: `UpdateTaskProtectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTaskProtectionOrStr` | `amazon_ecs/models/enums/x_amz_target_update_task_protection.py` |
| `UpdateTaskProtectionErrorBody` | `amazon_ecs/errors/update_task_protection_error.py` |

