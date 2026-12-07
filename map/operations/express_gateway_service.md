<!-- Generated file — do not edit; regenerated with the SDK. -->

# ExpressGatewayService — operations

Accessor: `client.express_gateway_service` · Source: `amazon_ecs/apis/express_gateway_service.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.express_gateway_service.create_express_gateway_service

- **Route**: `POST /#CreateExpressGatewayService`
- **Auth**: `sigv4`
- **Signature**: `def create_express_gateway_service(x_amz_target: XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateExpressGatewayServiceErrorBody]`
- **Error**: `CreateExpressGatewayServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_express_gateway_service_api.py` |
| `CreateExpressGatewayServiceErrorBody` | `amazon_ecs/errors/create_express_gateway_service_error.py` |

### client.express_gateway_service.delete_express_gateway_service

- **Route**: `POST /#DeleteExpressGatewayService`
- **Auth**: `sigv4`
- **Signature**: `def delete_express_gateway_service(x_amz_target: XAmzTargetDeleteExpressGatewayServiceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteExpressGatewayServiceErrorBody]`
- **Error**: `DeleteExpressGatewayServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteExpressGatewayServiceOrStr` | `amazon_ecs/models/enums/x_amz_target_delete_express_gateway_service.py` |
| `DeleteExpressGatewayServiceErrorBody` | `amazon_ecs/errors/delete_express_gateway_service_error.py` |

### client.express_gateway_service.describe_express_gateway_service

- **Route**: `POST /#DescribeExpressGatewayService`
- **Auth**: `sigv4`
- **Signature**: `def describe_express_gateway_service(x_amz_target: XAmzTargetDescribeExpressGatewayServiceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeExpressGatewayServiceErrorBody]`
- **Error**: `DescribeExpressGatewayServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeExpressGatewayServiceOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_express_gateway_service.py` |
| `DescribeExpressGatewayServiceErrorBody` | `amazon_ecs/errors/describe_express_gateway_service_error.py` |

### client.express_gateway_service.update_express_gateway_service

- **Route**: `POST /#UpdateExpressGatewayService`
- **Auth**: `sigv4`
- **Signature**: `def update_express_gateway_service(x_amz_target: XAmzTargetUpdateExpressGatewayServiceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateExpressGatewayServiceErrorBody]`
- **Error**: `UpdateExpressGatewayServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateExpressGatewayServiceOrStr` | `amazon_ecs/models/enums/x_amz_target_update_express_gateway_service.py` |
| `UpdateExpressGatewayServiceErrorBody` | `amazon_ecs/errors/update_express_gateway_service_error.py` |

