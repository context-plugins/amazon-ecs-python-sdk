<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tasks — operations

Accessor: `client.tasks` · Source: `amazon_ecs/apis/tasks.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tasks.describe_tasks

- **Route**: `POST /#DescribeTasks`
- **Auth**: `sigv4`
- **Signature**: `def describe_tasks(x_amz_target: XAmzTargetDescribeTasksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTasksErrorBody]`
- **Error**: `DescribeTasksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTasksOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_tasks.py` |
| `DescribeTasksErrorBody` | `amazon_ecs/errors/describe_tasks_error.py` |

### client.tasks.execute_command2

- **Route**: `POST /#ExecuteCommand`
- **Auth**: `sigv4`
- **Signature**: `def execute_command2(x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExecuteCommand2ErrorBody]`
- **Error**: `ExecuteCommand2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExecuteCommandOrStr` | `amazon_ecs/models/enums/x_amz_target_execute_command.py` |
| `ExecuteCommand2ErrorBody` | `amazon_ecs/errors/execute_command2_error.py` |

### client.tasks.list_tags_for_resource4

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource4(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResource4ErrorBody]`
- **Error**: `ListTagsForResource4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResource4ErrorBody` | `amazon_ecs/errors/list_tags_for_resource4_error.py` |

### client.tasks.list_tasks

- **Route**: `POST /#ListTasks`
- **Auth**: `sigv4`
- **Signature**: `def list_tasks(x_amz_target: XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTasksErrorBody]`
- **Error**: `ListTasksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_tasks_api.py` |
| `ListTasksErrorBody` | `amazon_ecs/errors/list_tasks_error.py` |

### client.tasks.run_task

- **Route**: `POST /#RunTask`
- **Auth**: `sigv4`
- **Signature**: `def run_task(x_amz_target: XAmzTargetRunTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RunTaskErrorBody]`
- **Error**: `RunTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRunTaskOrStr` | `amazon_ecs/models/enums/x_amz_target_run_task.py` |
| `RunTaskErrorBody` | `amazon_ecs/errors/run_task_error.py` |

### client.tasks.start_task

- **Route**: `POST /#StartTask`
- **Auth**: `sigv4`
- **Signature**: `def start_task(x_amz_target: XAmzTargetStartTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartTaskErrorBody]`
- **Error**: `StartTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartTaskOrStr` | `amazon_ecs/models/enums/x_amz_target_start_task.py` |
| `StartTaskErrorBody` | `amazon_ecs/errors/start_task_error.py` |

### client.tasks.stop_task

- **Route**: `POST /#StopTask`
- **Auth**: `sigv4`
- **Signature**: `def stop_task(x_amz_target: XAmzTargetStopTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopTaskErrorBody]`
- **Error**: `StopTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopTaskOrStr` | `amazon_ecs/models/enums/x_amz_target_stop_task.py` |
| `StopTaskErrorBody` | `amazon_ecs/errors/stop_task_error.py` |

### client.tasks.tag_resource4

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource4(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResource4ErrorBody]`
- **Error**: `TagResource4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_tag_resource.py` |
| `TagResource4ErrorBody` | `amazon_ecs/errors/tag_resource4_error.py` |

### client.tasks.untag_resource4

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource4(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResource4ErrorBody]`
- **Error**: `UntagResource4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_untag_resource.py` |
| `UntagResource4ErrorBody` | `amazon_ecs/errors/untag_resource4_error.py` |

