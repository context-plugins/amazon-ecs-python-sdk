<!-- Generated file — do not edit; regenerated with the SDK. -->

# GatewayApi — operations

Accessor: `client.gateway_api` · Source: `amazon_ecs/apis/gateway_api.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.gateway_api.associate_gateway_with_cluster

- **Route**: `POST /#AssociateGatewayWithCluster`
- **Auth**: `sigv4`
- **Signature**: `def associate_gateway_with_cluster(x_amz_target: XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateGatewayWithClusterErrorBody]`
- **Error**: `AssociateGatewayWithClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_gateway_api.py` |
| `AssociateGatewayWithClusterErrorBody` | `amazon_ecs/errors/associate_gateway_with_cluster_error.py` |

### client.gateway_api.create_gateway

- **Route**: `POST /#CreateGateway`
- **Auth**: `sigv4`
- **Signature**: `def create_gateway(x_amz_target: XAmzTargetCreateGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGatewayErrorBody]`
- **Error**: `CreateGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateGatewayOrStr` | `amazon_ecs/models/enums/x_amz_target_create_gateway.py` |
| `CreateGatewayErrorBody` | `amazon_ecs/errors/create_gateway_error.py` |

### client.gateway_api.delete_gateway

- **Route**: `POST /#DeleteGateway`
- **Auth**: `sigv4`
- **Signature**: `def delete_gateway(x_amz_target: XAmzTargetDeleteGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGatewayErrorBody]`
- **Error**: `DeleteGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteGatewayOrStr` | `amazon_ecs/models/enums/x_amz_target_delete_gateway.py` |
| `DeleteGatewayErrorBody` | `amazon_ecs/errors/delete_gateway_error.py` |

### client.gateway_api.describe_gateway

- **Route**: `POST /#DescribeGateway`
- **Auth**: `sigv4`
- **Signature**: `def describe_gateway(x_amz_target: XAmzTargetDescribeGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGatewayErrorBody]`
- **Error**: `DescribeGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGatewayOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_gateway.py` |
| `DescribeGatewayErrorBody` | `amazon_ecs/errors/describe_gateway_error.py` |

### client.gateway_api.disassociate_gateway_from_cluster

- **Route**: `POST /#DisassociateGatewayFromCluster`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_gateway_from_cluster(x_amz_target: XAmzTargetDisassociateGatewayFromClusterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateGatewayFromClusterErrorBody]`
- **Error**: `DisassociateGatewayFromClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateGatewayFromClusterOrStr` | `amazon_ecs/models/enums/x_amz_target_disassociate_gateway_from_cluster.py` |
| `DisassociateGatewayFromClusterErrorBody` | `amazon_ecs/errors/disassociate_gateway_from_cluster_error.py` |

### client.gateway_api.list_gateways

- **Route**: `POST /#ListGateways`
- **Auth**: `sigv4`
- **Signature**: `def list_gateways(x_amz_target: XAmzTargetListGatewaysOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGatewaysErrorBody]`
- **Error**: `ListGatewaysErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGatewaysOrStr` | `amazon_ecs/models/enums/x_amz_target_list_gateways.py` |
| `ListGatewaysErrorBody` | `amazon_ecs/errors/list_gateways_error.py` |

### client.gateway_api.update_gateway

- **Route**: `POST /#UpdateGateway`
- **Auth**: `sigv4`
- **Signature**: `def update_gateway(x_amz_target: XAmzTargetUpdateGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateGatewayErrorBody]`
- **Error**: `UpdateGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateGatewayOrStr` | `amazon_ecs/models/enums/x_amz_target_update_gateway.py` |
| `UpdateGatewayErrorBody` | `amazon_ecs/errors/update_gateway_error.py` |

