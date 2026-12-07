<!-- Generated file — do not edit; regenerated with the SDK. -->

# AmazonEcsAmazonElasticContainerServiceEcsApi — operations

Accessor: `client.amazon_ecs_amazon_elastic_container_service_ecs_api` · Source: `amazon_ecs/apis/amazon_ecs_amazon_elastic_container_service_ecs_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amazon_ecs_amazon_elastic_container_service_ecs_api.create_service

- **Route**: `POST /#CreateService`
- **Auth**: `sigv4`
- **Signature**: `def create_service(x_amz_target: XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateServiceErrorBody]`
- **Error**: `CreateServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_amazon_ecs_amazon_elastic_container_service_ecs_api_api.py` |
| `CreateServiceErrorBody` | `amazon_ecs/errors/create_service_error.py` |

### client.amazon_ecs_amazon_elastic_container_service_ecs_api.delete_service

- **Route**: `POST /#DeleteService`
- **Auth**: `sigv4`
- **Signature**: `def delete_service(x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteServiceErrorBody]`
- **Error**: `DeleteServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteServiceOrStr` | `amazon_ecs/models/enums/x_amz_target_delete_service.py` |
| `DeleteServiceErrorBody` | `amazon_ecs/errors/delete_service_error.py` |

### client.amazon_ecs_amazon_elastic_container_service_ecs_api.describe_services

- **Route**: `POST /#DescribeServices`
- **Auth**: `sigv4`
- **Signature**: `def describe_services(x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeServicesErrorBody]`
- **Error**: `DescribeServicesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeServicesOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_services.py` |
| `DescribeServicesErrorBody` | `amazon_ecs/errors/describe_services_error.py` |

### client.amazon_ecs_amazon_elastic_container_service_ecs_api.list_services

- **Route**: `POST /#ListServices`
- **Auth**: `sigv4`
- **Signature**: `def list_services(x_amz_target: XAmzTargetListServicesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListServicesErrorBody]`
- **Error**: `ListServicesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListServicesOrStr` | `amazon_ecs/models/enums/x_amz_target_list_services.py` |
| `ListServicesErrorBody` | `amazon_ecs/errors/list_services_error.py` |

### client.amazon_ecs_amazon_elastic_container_service_ecs_api.update_service

- **Route**: `POST /#UpdateService`
- **Auth**: `sigv4`
- **Signature**: `def update_service(x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateServiceErrorBody]`
- **Error**: `UpdateServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateServiceOrStr` | `amazon_ecs/models/enums/x_amz_target_update_service.py` |
| `UpdateServiceErrorBody` | `amazon_ecs/errors/update_service_error.py` |

