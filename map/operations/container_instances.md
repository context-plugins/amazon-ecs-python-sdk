<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContainerInstances — operations

Accessor: `client.container_instances` · Source: `amazon_ecs/apis/container_instances.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.container_instances.deregister_container_instance

- **Route**: `POST /#DeregisterContainerInstance`
- **Auth**: `sigv4`
- **Signature**: `def deregister_container_instance(x_amz_target: XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterContainerInstanceErrorBody]`
- **Error**: `DeregisterContainerInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_container_instances_api.py` |
| `DeregisterContainerInstanceErrorBody` | `amazon_ecs/errors/deregister_container_instance_error.py` |

### client.container_instances.describe_container_instances

- **Route**: `POST /#DescribeContainerInstances`
- **Auth**: `sigv4`
- **Signature**: `def describe_container_instances(x_amz_target: XAmzTargetDescribeContainerInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeContainerInstancesErrorBody]`
- **Error**: `DescribeContainerInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeContainerInstancesOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_container_instances.py` |
| `DescribeContainerInstancesErrorBody` | `amazon_ecs/errors/describe_container_instances_error.py` |

### client.container_instances.list_container_instances

- **Route**: `POST /#ListContainerInstances`
- **Auth**: `sigv4`
- **Signature**: `def list_container_instances(x_amz_target: XAmzTargetListContainerInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContainerInstancesErrorBody]`
- **Error**: `ListContainerInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContainerInstancesOrStr` | `amazon_ecs/models/enums/x_amz_target_list_container_instances.py` |
| `ListContainerInstancesErrorBody` | `amazon_ecs/errors/list_container_instances_error.py` |

### client.container_instances.register_container_instance

- **Route**: `POST /#RegisterContainerInstance`
- **Auth**: `sigv4`
- **Signature**: `def register_container_instance(x_amz_target: XAmzTargetRegisterContainerInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterContainerInstanceErrorBody]`
- **Error**: `RegisterContainerInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterContainerInstanceOrStr` | `amazon_ecs/models/enums/x_amz_target_register_container_instance.py` |
| `RegisterContainerInstanceErrorBody` | `amazon_ecs/errors/register_container_instance_error.py` |

