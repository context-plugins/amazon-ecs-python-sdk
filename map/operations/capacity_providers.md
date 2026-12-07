<!-- Generated file — do not edit; regenerated with the SDK. -->

# CapacityProviders — operations

Accessor: `client.capacity_providers` · Source: `amazon_ecs/apis/capacity_providers.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.capacity_providers.create_capacity_provider

- **Route**: `POST /#CreateCapacityProvider`
- **Auth**: `sigv4`
- **Signature**: `def create_capacity_provider(x_amz_target: XAmzTargetCreateCapacityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCapacityProviderErrorBody]`
- **Error**: `CreateCapacityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCapacityProviderOrStr` | `amazon_ecs/models/enums/x_amz_target_create_capacity_provider.py` |
| `CreateCapacityProviderErrorBody` | `amazon_ecs/errors/create_capacity_provider_error.py` |

### client.capacity_providers.delete_capacity_provider

- **Route**: `POST /#DeleteCapacityProvider`
- **Auth**: `sigv4`
- **Signature**: `def delete_capacity_provider(x_amz_target: XAmzTargetDeleteCapacityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCapacityProviderErrorBody]`
- **Error**: `DeleteCapacityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCapacityProviderOrStr` | `amazon_ecs/models/enums/x_amz_target_delete_capacity_provider.py` |
| `DeleteCapacityProviderErrorBody` | `amazon_ecs/errors/delete_capacity_provider_error.py` |

### client.capacity_providers.describe_capacity_providers

- **Route**: `POST /#DescribeCapacityProviders`
- **Auth**: `sigv4`
- **Signature**: `def describe_capacity_providers(x_amz_target: XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCapacityProvidersErrorBody]`
- **Error**: `DescribeCapacityProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_capacity_providers_api.py` |
| `DescribeCapacityProvidersErrorBody` | `amazon_ecs/errors/describe_capacity_providers_error.py` |

### client.capacity_providers.update_capacity_provider

- **Route**: `POST /#UpdateCapacityProvider`
- **Auth**: `sigv4`
- **Signature**: `def update_capacity_provider(x_amz_target: XAmzTargetUpdateCapacityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCapacityProviderErrorBody]`
- **Error**: `UpdateCapacityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateCapacityProviderOrStr` | `amazon_ecs/models/enums/x_amz_target_update_capacity_provider.py` |
| `UpdateCapacityProviderErrorBody` | `amazon_ecs/errors/update_capacity_provider_error.py` |

