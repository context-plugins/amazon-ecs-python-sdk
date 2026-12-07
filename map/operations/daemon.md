<!-- Generated file — do not edit; regenerated with the SDK. -->

# Daemon — operations

Accessor: `client.daemon` · Source: `amazon_ecs/apis/daemon.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.daemon.create_daemon

- **Route**: `POST /#CreateDaemon`
- **Auth**: `sigv4`
- **Signature**: `def create_daemon(x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDaemonErrorBody]`
- **Error**: `CreateDaemonErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_daemon_api.py` |
| `CreateDaemonErrorBody` | `amazon_ecs/errors/create_daemon_error.py` |

### client.daemon.delete_daemon

- **Route**: `POST /#DeleteDaemon`
- **Auth**: `sigv4`
- **Signature**: `def delete_daemon(x_amz_target: XAmzTargetDeleteDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDaemonErrorBody]`
- **Error**: `DeleteDaemonErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDaemonOrStr` | `amazon_ecs/models/enums/x_amz_target_delete_daemon.py` |
| `DeleteDaemonErrorBody` | `amazon_ecs/errors/delete_daemon_error.py` |

### client.daemon.describe_daemon

- **Route**: `POST /#DescribeDaemon`
- **Auth**: `sigv4`
- **Signature**: `def describe_daemon(x_amz_target: XAmzTargetDescribeDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDaemonErrorBody]`
- **Error**: `DescribeDaemonErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDaemonOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_daemon.py` |
| `DescribeDaemonErrorBody` | `amazon_ecs/errors/describe_daemon_error.py` |

### client.daemon.list_daemons

- **Route**: `POST /#ListDaemons`
- **Auth**: `sigv4`
- **Signature**: `def list_daemons(x_amz_target: XAmzTargetListDaemonsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDaemonsErrorBody]`
- **Error**: `ListDaemonsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDaemonsOrStr` | `amazon_ecs/models/enums/x_amz_target_list_daemons.py` |
| `ListDaemonsErrorBody` | `amazon_ecs/errors/list_daemons_error.py` |

### client.daemon.update_daemon

- **Route**: `POST /#UpdateDaemon`
- **Auth**: `sigv4`
- **Signature**: `def update_daemon(x_amz_target: XAmzTargetUpdateDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDaemonErrorBody]`
- **Error**: `UpdateDaemonErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDaemonOrStr` | `amazon_ecs/models/enums/x_amz_target_update_daemon.py` |
| `UpdateDaemonErrorBody` | `amazon_ecs/errors/update_daemon_error.py` |

