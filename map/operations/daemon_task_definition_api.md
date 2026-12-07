<!-- Generated file — do not edit; regenerated with the SDK. -->

# DaemonTaskDefinitionApi — operations

Accessor: `client.daemon_task_definition_api` · Source: `amazon_ecs/apis/daemon_task_definition_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.daemon_task_definition_api.delete_daemon_task_definition

- **Route**: `POST /#DeleteDaemonTaskDefinition`
- **Auth**: `sigv4`
- **Signature**: `def delete_daemon_task_definition(x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDaemonTaskDefinitionErrorBody]`
- **Error**: `DeleteDaemonTaskDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_daemon_task_definition_api.py` |
| `DeleteDaemonTaskDefinitionErrorBody` | `amazon_ecs/errors/delete_daemon_task_definition_error.py` |

### client.daemon_task_definition_api.describe_daemon_task_definition

- **Route**: `POST /#DescribeDaemonTaskDefinition`
- **Auth**: `sigv4`
- **Signature**: `def describe_daemon_task_definition(x_amz_target: XAmzTargetDescribeDaemonTaskDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDaemonTaskDefinitionErrorBody]`
- **Error**: `DescribeDaemonTaskDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDaemonTaskDefinitionOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_daemon_task_definition.py` |
| `DescribeDaemonTaskDefinitionErrorBody` | `amazon_ecs/errors/describe_daemon_task_definition_error.py` |

### client.daemon_task_definition_api.list_daemon_task_definitions

- **Route**: `POST /#ListDaemonTaskDefinitions`
- **Auth**: `sigv4`
- **Signature**: `def list_daemon_task_definitions(x_amz_target: XAmzTargetListDaemonTaskDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDaemonTaskDefinitionsErrorBody]`
- **Error**: `ListDaemonTaskDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDaemonTaskDefinitionsOrStr` | `amazon_ecs/models/enums/x_amz_target_list_daemon_task_definitions.py` |
| `ListDaemonTaskDefinitionsErrorBody` | `amazon_ecs/errors/list_daemon_task_definitions_error.py` |

### client.daemon_task_definition_api.register_daemon_task_definition

- **Route**: `POST /#RegisterDaemonTaskDefinition`
- **Auth**: `sigv4`
- **Signature**: `def register_daemon_task_definition(x_amz_target: XAmzTargetRegisterDaemonTaskDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterDaemonTaskDefinitionErrorBody]`
- **Error**: `RegisterDaemonTaskDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterDaemonTaskDefinitionOrStr` | `amazon_ecs/models/enums/x_amz_target_register_daemon_task_definition.py` |
| `RegisterDaemonTaskDefinitionErrorBody` | `amazon_ecs/errors/register_daemon_task_definition_error.py` |

