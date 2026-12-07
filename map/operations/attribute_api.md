<!-- Generated file — do not edit; regenerated with the SDK. -->

# AttributeApi — operations

Accessor: `client.attribute_api` · Source: `amazon_ecs/apis/attribute_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.attribute_api.delete_attributes

- **Route**: `POST /#DeleteAttributes`
- **Auth**: `sigv4`
- **Signature**: `def delete_attributes(x_amz_target: XAmzTargetDeleteAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAttributesErrorBody]`
- **Error**: `DeleteAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAttributesOrStr` | `amazon_ecs/models/enums/x_amz_target_delete_attributes.py` |
| `DeleteAttributesErrorBody` | `amazon_ecs/errors/delete_attributes_error.py` |

### client.attribute_api.list_attributes

- **Route**: `POST /#ListAttributes`
- **Auth**: `sigv4`
- **Signature**: `def list_attributes(x_amz_target: XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAttributesErrorBody]`
- **Error**: `ListAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_attribute_api.py` |
| `ListAttributesErrorBody` | `amazon_ecs/errors/list_attributes_error.py` |

### client.attribute_api.put_attributes

- **Route**: `POST /#PutAttributes`
- **Auth**: `sigv4`
- **Signature**: `def put_attributes(x_amz_target: XAmzTargetPutAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAttributesErrorBody]`
- **Error**: `PutAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutAttributesOrStr` | `amazon_ecs/models/enums/x_amz_target_put_attributes.py` |
| `PutAttributesErrorBody` | `amazon_ecs/errors/put_attributes_error.py` |

