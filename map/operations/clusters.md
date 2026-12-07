<!-- Generated file — do not edit; regenerated with the SDK. -->

# Clusters — operations

Accessor: `client.clusters` · Source: `amazon_ecs/apis/clusters.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.clusters.create_cluster

- **Route**: `POST /#CreateCluster`
- **Auth**: `sigv4`
- **Signature**: `def create_cluster(x_amz_target: XAmzTargetAmazonEc2ContainerServiceClustersApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateClusterErrorBody]`
- **Error**: `CreateClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEc2ContainerServiceClustersApiOrStr` | `amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_clusters_api.py` |
| `CreateClusterErrorBody` | `amazon_ecs/errors/create_cluster_error.py` |

### client.clusters.delete_cluster

- **Route**: `POST /#DeleteCluster`
- **Auth**: `sigv4`
- **Signature**: `def delete_cluster(x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteClusterErrorBody]`
- **Error**: `DeleteClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteClusterOrStr` | `amazon_ecs/models/enums/x_amz_target_delete_cluster.py` |
| `DeleteClusterErrorBody` | `amazon_ecs/errors/delete_cluster_error.py` |

### client.clusters.describe_clusters

- **Route**: `POST /#DescribeClusters`
- **Auth**: `sigv4`
- **Signature**: `def describe_clusters(x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeClustersErrorBody]`
- **Error**: `DescribeClustersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeClustersOrStr` | `amazon_ecs/models/enums/x_amz_target_describe_clusters.py` |
| `DescribeClustersErrorBody` | `amazon_ecs/errors/describe_clusters_error.py` |

### client.clusters.list_clusters

- **Route**: `POST /#ListClusters`
- **Auth**: `sigv4`
- **Signature**: `def list_clusters(x_amz_target: XAmzTargetListClustersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListClustersErrorBody]`
- **Error**: `ListClustersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListClustersOrStr` | `amazon_ecs/models/enums/x_amz_target_list_clusters.py` |
| `ListClustersErrorBody` | `amazon_ecs/errors/list_clusters_error.py` |

### client.clusters.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_ecs/errors/list_tags_for_resource_error.py` |

### client.clusters.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_ecs/errors/tag_resource_error.py` |

### client.clusters.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_ecs/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_ecs/errors/untag_resource_error.py` |

### client.clusters.update_cluster

- **Route**: `POST /#UpdateCluster`
- **Auth**: `sigv4`
- **Signature**: `def update_cluster(x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateClusterErrorBody]`
- **Error**: `UpdateClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateClusterOrStr` | `amazon_ecs/models/enums/x_amz_target_update_cluster.py` |
| `UpdateClusterErrorBody` | `amazon_ecs/errors/update_cluster_error.py` |

