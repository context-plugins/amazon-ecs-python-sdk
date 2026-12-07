<!-- Generated file — do not edit; regenerated with the SDK. -->

# ServiceDeploymentApi — operations

Accessor: `client.service_deployment_api` · Source: `amazon_ecs/apis/service_deployment_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.service_deployment_api.describe_service_deployments

- **Route**: `POST /#DescribeServiceDeployments`
- **Auth**: `sigv4`
- **Signature**: `def describe_service_deployments(x_amz_target: XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeServiceDeploymentsErrorBody]`
- **Error**: `DescribeServiceDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_service_deployment_api.py` |
| `DescribeServiceDeploymentsErrorBody` | `amazon_ecs/errors/describe_service_deployments_error.py` |

### client.service_deployment_api.list_service_deployments

- **Route**: `POST /#ListServiceDeployments`
- **Auth**: `sigv4`
- **Signature**: `def list_service_deployments(x_amz_target: XAmzTargetListServiceDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListServiceDeploymentsErrorBody]`
- **Error**: `ListServiceDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListServiceDeploymentsOrStr` | `amazon_ecs/models/enums/x_amz_target_list_service_deployments.py` |
| `ListServiceDeploymentsErrorBody` | `amazon_ecs/errors/list_service_deployments_error.py` |

### client.service_deployment_api.stop_service_deployment

- **Route**: `POST /#StopServiceDeployment`
- **Auth**: `sigv4`
- **Signature**: `def stop_service_deployment(x_amz_target: XAmzTargetStopServiceDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopServiceDeploymentErrorBody]`
- **Error**: `StopServiceDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopServiceDeploymentOrStr` | `amazon_ecs/models/enums/x_amz_target_stop_service_deployment.py` |
| `StopServiceDeploymentErrorBody` | `amazon_ecs/errors/stop_service_deployment_error.py` |

