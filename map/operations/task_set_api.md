<!-- Generated file — do not edit; regenerated with the SDK. -->

# TaskSetApi — operations

Accessor: `client.task_set_api` · Source: `amazon_ecs/apis/task_set_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.task_set_api.create_task_set

- **Route**: `POST /#CreateTaskSet`
- **Auth**: `sigv4`
- **Signature**: `def create_task_set(x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTaskSetErrorBody]`
- **Error**: `CreateTaskSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_task_set_api.py` |
| `CreateTaskSetErrorBody` | `amazon_ecs/errors/create_task_set_error.py` |

### client.task_set_api.delete_task_set

- **Route**: `POST /#DeleteTaskSet`
- **Auth**: `sigv4`
- **Signature**: `def delete_task_set(x_amz_target: XAmzTargetDeleteTaskSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTaskSetErrorBody]`
- **Error**: `DeleteTaskSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTaskSetOrStr` | `amazon_ecs/models/enums/x_amz_target_delete_task_set.py` |
| `DeleteTaskSetErrorBody` | `amazon_ecs/errors/delete_task_set_error.py` |

### client.task_set_api.describe_task_sets

- **Route**: `POST /#DescribeTaskSets`
- **Auth**: `sigv4`
- **Signature**: `def describe_task_sets(x_amz_target: XAmzTargetDescribeTaskSetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTaskSetsErrorBody]`
- **Error**: `DescribeTaskSetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTaskSetsOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_task_sets.py` |
| `DescribeTaskSetsErrorBody` | `amazon_ecs/errors/describe_task_sets_error.py` |

### client.task_set_api.update_task_set

- **Route**: `POST /#UpdateTaskSet`
- **Auth**: `sigv4`
- **Signature**: `def update_task_set(x_amz_target: XAmzTargetUpdateTaskSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTaskSetErrorBody]`
- **Error**: `UpdateTaskSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTaskSetOrStr` | `amazon_ecs/models/enums/x_amz_target_update_task_set.py` |
| `UpdateTaskSetErrorBody` | `amazon_ecs/errors/update_task_set_error.py` |

