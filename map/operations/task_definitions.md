<!-- Generated file — do not edit; regenerated with the SDK. -->

# TaskDefinitions — operations

Accessor: `client.task_definitions` · Source: `amazon_ecs/apis/task_definitions.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.task_definitions.delete_task_definitions

- **Route**: `POST /#DeleteTaskDefinitions`
- **Auth**: `sigv4`
- **Signature**: `def delete_task_definitions(x_amz_target: XAmzTargetDeleteTaskDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTaskDefinitionsErrorBody]`
- **Error**: `DeleteTaskDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTaskDefinitionsOrStr` | `amazon_ecs/models/enums/x_amz_target_delete_task_definitions.py` |
| `DeleteTaskDefinitionsErrorBody` | `amazon_ecs/errors/delete_task_definitions_error.py` |

### client.task_definitions.deregister_task_definition

- **Route**: `POST /#DeregisterTaskDefinition`
- **Auth**: `sigv4`
- **Signature**: `def deregister_task_definition(x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterTaskDefinitionErrorBody]`
- **Error**: `DeregisterTaskDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_task_definitions_api.py` |
| `DeregisterTaskDefinitionErrorBody` | `amazon_ecs/errors/deregister_task_definition_error.py` |

### client.task_definitions.describe_task_definition

- **Route**: `POST /#DescribeTaskDefinition`
- **Auth**: `sigv4`
- **Signature**: `def describe_task_definition(x_amz_target: XAmzTargetDescribeTaskDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTaskDefinitionErrorBody]`
- **Error**: `DescribeTaskDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTaskDefinitionOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_task_definition.py` |
| `DescribeTaskDefinitionErrorBody` | `amazon_ecs/errors/describe_task_definition_error.py` |

### client.task_definitions.list_tags_for_resource3

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource3(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResource3ErrorBody]`
- **Error**: `ListTagsForResource3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResource3ErrorBody` | `amazon_ecs/errors/list_tags_for_resource3_error.py` |

### client.task_definitions.list_task_definition_families2

- **Route**: `POST /#ListTaskDefinitionFamilies`
- **Auth**: `sigv4`
- **Signature**: `def list_task_definition_families2(x_amz_target: XAmzTargetListTaskDefinitionFamiliesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTaskDefinitionFamilies2ErrorBody]`
- **Error**: `ListTaskDefinitionFamilies2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTaskDefinitionFamiliesOrStr` | `amazon_ecs/models/enums/x_amz_target_list_task_definition_families.py` |
| `ListTaskDefinitionFamilies2ErrorBody` | `amazon_ecs/errors/list_task_definition_families2_error.py` |

### client.task_definitions.list_task_definitions

- **Route**: `POST /#ListTaskDefinitions`
- **Auth**: `sigv4`
- **Signature**: `def list_task_definitions(x_amz_target: XAmzTargetListTaskDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTaskDefinitionsErrorBody]`
- **Error**: `ListTaskDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTaskDefinitionsOrStr` | `amazon_ecs/models/enums/x_amz_target_list_task_definitions.py` |
| `ListTaskDefinitionsErrorBody` | `amazon_ecs/errors/list_task_definitions_error.py` |

### client.task_definitions.register_task_definition

- **Route**: `POST /#RegisterTaskDefinition`
- **Auth**: `sigv4`
- **Signature**: `def register_task_definition(x_amz_target: XAmzTargetRegisterTaskDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterTaskDefinitionErrorBody]`
- **Error**: `RegisterTaskDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterTaskDefinitionOrStr` | `amazon_ecs/models/enums/x_amz_target_register_task_definition.py` |
| `RegisterTaskDefinitionErrorBody` | `amazon_ecs/errors/register_task_definition_error.py` |

### client.task_definitions.tag_resource3

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource3(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResource3ErrorBody]`
- **Error**: `TagResource3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_tag_resource.py` |
| `TagResource3ErrorBody` | `amazon_ecs/errors/tag_resource3_error.py` |

### client.task_definitions.untag_resource3

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource3(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResource3ErrorBody]`
- **Error**: `UntagResource3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_untag_resource.py` |
| `UntagResource3ErrorBody` | `amazon_ecs/errors/untag_resource3_error.py` |

