# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonEcsClient](amazon_ecs/client.py)

## AccountSetting

> Source: [AccountSetting](amazon_ecs/apis/account_setting.py)

<details>
<summary><code>def delete_account_setting(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccountSettingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables an account setting for a specified user, role, or the root user for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_setting.with_raw_response.delete_account_setting(
    XAmzTarget.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_ACCOUNT_SETTING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountSettingErrorBody
```

**Async**

```python
result = await async_client.account_setting.with_raw_response.delete_account_setting(
    XAmzTarget.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_ACCOUNT_SETTING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountSettingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_ecs/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeleteAccountSettingErrorBody](amazon_ecs/errors/delete_account_setting_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccountSettingErrorBody](amazon_ecs/errors/delete_account_setting_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_account_settings(x_amz_target: XAmzTargetListAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAccountSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the account settings for a specified principal.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_setting.with_raw_response.list_account_settings(
    XAmzTargetListAccountSettings.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_ACCOUNT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountSettingsErrorBody
```

**Async**

```python
result = await async_client.account_setting.with_raw_response.list_account_settings(
    XAmzTargetListAccountSettings.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_ACCOUNT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAccountSettingsOrStr](amazon_ecs/models/enums/x_amz_target_list_account_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListAccountSettingsErrorBody](amazon_ecs/errors/list_account_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAccountSettingsErrorBody](amazon_ecs/errors/list_account_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_account_setting(x_amz_target: XAmzTargetPutAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAccountSettingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an account setting. Account settings are set on a per-Region basis. If you change the root user account setting, the default settings are reset for users and roles that do not have specified individual account settings. For more information, see Account Settings in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_setting.with_raw_response.put_account_setting(
    XAmzTargetPutAccountSetting.AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_ACCOUNT_SETTING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountSettingErrorBody
```

**Async**

```python
result = await async_client.account_setting.with_raw_response.put_account_setting(
    XAmzTargetPutAccountSetting.AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_ACCOUNT_SETTING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountSettingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAccountSettingOrStr](amazon_ecs/models/enums/x_amz_target_put_account_setting.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [PutAccountSettingErrorBody](amazon_ecs/errors/put_account_setting_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAccountSettingErrorBody](amazon_ecs/errors/put_account_setting_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AmazonEcsAmazonElasticContainerServiceEcsApi

> Source: [AmazonEcsAmazonElasticContainerServiceEcsApi](amazon_ecs/apis/amazon_ecs_amazon_elastic_container_service_ecs_api.py)

<details>
<summary><code>def create_service(x_amz_target: XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Runs and maintains your desired number of tasks from a specified task definition. If the number of tasks running in a service drops below the desiredCount, Amazon ECS runs another copy of the task in the specified cluster. To update an existing service, use UpdateService. On March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task definition revision is not specified, authorization will occur using the latest revision of a task definition. Amazon Elastic Inference (EI) is no longer available to customers. In addition to maintaining the desired count of tasks in your service, you can optionally run your service behind one or more load balancers. The load balancers distribute traffic across the tasks that are associated with the service. For more information, see Service load balancing in the Amazon Elastic Container Service Developer Guide. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when creating or updating a service. volumeConfigurations is only supported for REPLICA service and not DAEMON service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Gu

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_ecs_amazon_elastic_container_service_ecs_api.with_raw_response.create_service(
    XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_SERVICE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceErrorBody
```

**Async**

```python
result = await async_client.amazon_ecs_amazon_elastic_container_service_ecs_api.with_raw_response.create_service(
    XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_SERVICE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_amazon_ecs_amazon_elastic_container_service_ecs_api_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [CreateServiceErrorBody](amazon_ecs/errors/create_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateServiceErrorBody](amazon_ecs/errors/create_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_service(x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified service within a cluster. You can delete a service if you have no running tasks in it and the desired task count is zero. If the service is actively maintaining tasks, you can't delete it, and you must update the service to a desired task count of zero. For more information, see UpdateService. When you delete a service, if there are still running tasks that require cleanup, the service status moves from ACTIVE to DRAINING, and the service is no longer visible in the console or in the ListServices API operation. After all tasks have transitioned to either STOPPING or STOPPED status, the service status moves from DRAINING to INACTIVE. Services in the DRAINING or INACTIVE status can still be viewed with the DescribeServices API operation. However, in the future, INACTIVE services may be cleaned up and purged from Amazon ECS record keeping, and DescribeServices calls on those services return a ServiceNotFoundException error. If you attempt to create a new service with the same name as an existing service in either ACTIVE or DRAINING status, you receive an error.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_ecs_amazon_elastic_container_service_ecs_api.with_raw_response.delete_service(
    XAmzTargetDeleteService.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceErrorBody
```

**Async**

```python
result = await async_client.amazon_ecs_amazon_elastic_container_service_ecs_api.with_raw_response.delete_service(
    XAmzTargetDeleteService.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteServiceOrStr](amazon_ecs/models/enums/x_amz_target_delete_service.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeleteServiceErrorBody](amazon_ecs/errors/delete_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteServiceErrorBody](amazon_ecs/errors/delete_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_services(x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeServicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified services running in your cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_ecs_amazon_elastic_container_service_ecs_api.with_raw_response.describe_services(
    XAmzTargetDescribeServices.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_SERVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServicesErrorBody
```

**Async**

```python
result = await async_client.amazon_ecs_amazon_elastic_container_service_ecs_api.with_raw_response.describe_services(
    XAmzTargetDescribeServices.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_SERVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeServicesOrStr](amazon_ecs/models/enums/x_amz_target_describe_services.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeServicesErrorBody](amazon_ecs/errors/describe_services_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeServicesErrorBody](amazon_ecs/errors/describe_services_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_services(x_amz_target: XAmzTargetListServicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListServicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of services. You can filter the results by cluster, launch type, and scheduling strategy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_ecs_amazon_elastic_container_service_ecs_api.with_raw_response.list_services(
    XAmzTargetListServices.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_SERVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServicesErrorBody
```

**Async**

```python
result = await async_client.amazon_ecs_amazon_elastic_container_service_ecs_api.with_raw_response.list_services(
    XAmzTargetListServices.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_SERVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListServicesOrStr](amazon_ecs/models/enums/x_amz_target_list_services.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListServicesErrorBody](amazon_ecs/errors/list_services_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListServicesErrorBody](amazon_ecs/errors/list_services_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_service(x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the parameters of a service. On March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task definition revision is not specified, authorization will occur using the latest revision of a task definition. For services using the rolling update (ECS) you can update the desired count, deployment configuration, network configuration, load balancers, service registries, enable ECS managed tags option, propagate tags option, task placement constraints and strategies, and task definition. When you update any of these parameters, Amazon ECS starts new tasks with the new configuration. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when starting or running a task, or when creating or updating a service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Guide. You can update your volume configurations and trigger a new deployment. volumeConfigurations is only supported for REPLICA service and not DAEMON service. If you leave volumeConfigurations null, it doesn't trigger a new deployment. For more information on volumes, see Amazon EBS volumes in the Amazon Elas

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_ecs_amazon_elastic_container_service_ecs_api.with_raw_response.update_service(
    XAmzTargetUpdateService.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceErrorBody
```

**Async**

```python
result = await async_client.amazon_ecs_amazon_elastic_container_service_ecs_api.with_raw_response.update_service(
    XAmzTargetUpdateService.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateServiceOrStr](amazon_ecs/models/enums/x_amz_target_update_service.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateServiceErrorBody](amazon_ecs/errors/update_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateServiceErrorBody](amazon_ecs/errors/update_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AttributeApi

> Source: [AttributeApi](amazon_ecs/apis/attribute_api.py)

<details>
<summary><code>def delete_attributes(x_amz_target: XAmzTargetDeleteAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes one or more custom attributes from an Amazon ECS resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.attribute_api.with_raw_response.delete_attributes(
    XAmzTargetDeleteAttributes.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAttributesErrorBody
```

**Async**

```python
result = await async_client.attribute_api.with_raw_response.delete_attributes(
    XAmzTargetDeleteAttributes.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAttributesOrStr](amazon_ecs/models/enums/x_amz_target_delete_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeleteAttributesErrorBody](amazon_ecs/errors/delete_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAttributesErrorBody](amazon_ecs/errors/delete_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_attributes(x_amz_target: XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the attributes for Amazon ECS resources within a specified target type and cluster. When you specify a target type and cluster, ListAttributes returns a list of attribute objects, one for each attribute on each resource. You can filter the list of results to a single attribute name to only return results that have that name. You can also filter the results by attribute name and value. You can do this, for example, to see which container instances in a cluster are running a Linux AMI (ecs.os-type=linux).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.attribute_api.with_raw_response.list_attributes(
    XAmzTargetAmazonEc2ContainerServiceAttributeApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttributesErrorBody
```

**Async**

```python
result = await async_client.attribute_api.with_raw_response.list_attributes(
    XAmzTargetAmazonEc2ContainerServiceAttributeApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceAttributeApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_attribute_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListAttributesErrorBody](amazon_ecs/errors/list_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAttributesErrorBody](amazon_ecs/errors/list_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_attributes(x_amz_target: XAmzTargetPutAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create or update an attribute on an Amazon ECS resource. If the attribute doesn't exist, it's created. If the attribute exists, its value is replaced with the specified value. To delete an attribute, use DeleteAttributes. For more information, see Attributes in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.attribute_api.with_raw_response.put_attributes(
    XAmzTargetPutAttributes.AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAttributesErrorBody
```

**Async**

```python
result = await async_client.attribute_api.with_raw_response.put_attributes(
    XAmzTargetPutAttributes.AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAttributesOrStr](amazon_ecs/models/enums/x_amz_target_put_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [PutAttributesErrorBody](amazon_ecs/errors/put_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAttributesErrorBody](amazon_ecs/errors/put_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CapacityProviders

> Source: [CapacityProviders](amazon_ecs/apis/capacity_providers.py)

<details>
<summary><code>def create_capacity_provider(x_amz_target: XAmzTargetCreateCapacityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCapacityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a capacity provider. Capacity providers are associated with a cluster and are used in capacity provider strategies to facilitate cluster auto scaling. You can create capacity providers for Amazon ECS Managed Instances and EC2 instances. Fargate has the predefined FARGATE and FARGATE_SPOT capacity providers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capacity_providers.with_raw_response.create_capacity_provider(
    XAmzTargetCreateCapacityProvider.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_CAPACITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCapacityProviderErrorBody
```

**Async**

```python
result = await async_client.capacity_providers.with_raw_response.create_capacity_provider(
    XAmzTargetCreateCapacityProvider.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_CAPACITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCapacityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCapacityProviderOrStr](amazon_ecs/models/enums/x_amz_target_create_capacity_provider.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [CreateCapacityProviderErrorBody](amazon_ecs/errors/create_capacity_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCapacityProviderErrorBody](amazon_ecs/errors/create_capacity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_capacity_provider(x_amz_target: XAmzTargetDeleteCapacityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCapacityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified capacity provider. The FARGATE and FARGATE_SPOT capacity providers are reserved and can't be deleted. You can disassociate them from a cluster using either PutClusterCapacityProviders or by deleting the cluster. Prior to a capacity provider being deleted, the capacity provider must be removed from the capacity provider strategy from all services. The UpdateService API can be used to remove a capacity provider from a service's capacity provider strategy. When updating a service, the forceNewDeployment option can be used to ensure that any tasks using the Amazon EC2 instance capacity provided by the capacity provider are transitioned to use the capacity from the remaining capacity providers. Only capacity providers that aren't associated with a cluster can be deleted. To remove a capacity provider from a cluster, you can either use PutClusterCapacityProviders or delete the cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capacity_providers.with_raw_response.delete_capacity_provider(
    XAmzTargetDeleteCapacityProvider.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_CAPACITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCapacityProviderErrorBody
```

**Async**

```python
result = await async_client.capacity_providers.with_raw_response.delete_capacity_provider(
    XAmzTargetDeleteCapacityProvider.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_CAPACITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCapacityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCapacityProviderOrStr](amazon_ecs/models/enums/x_amz_target_delete_capacity_provider.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeleteCapacityProviderErrorBody](amazon_ecs/errors/delete_capacity_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCapacityProviderErrorBody](amazon_ecs/errors/delete_capacity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_capacity_providers(x_amz_target: XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCapacityProvidersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more of your capacity providers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capacity_providers.with_raw_response.describe_capacity_providers(
    XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_CAPACITY_PROVIDERS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCapacityProvidersErrorBody
```

**Async**

```python
result = await async_client.capacity_providers.with_raw_response.describe_capacity_providers(
    XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_CAPACITY_PROVIDERS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCapacityProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_capacity_providers_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeCapacityProvidersErrorBody](amazon_ecs/errors/describe_capacity_providers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCapacityProvidersErrorBody](amazon_ecs/errors/describe_capacity_providers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_capacity_provider(x_amz_target: XAmzTargetUpdateCapacityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateCapacityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the parameters for a capacity provider. These changes only apply to new Amazon ECS Managed Instances, or EC2 instances, not existing ones.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capacity_providers.with_raw_response.update_capacity_provider(
    XAmzTargetUpdateCapacityProvider.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CAPACITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCapacityProviderErrorBody
```

**Async**

```python
result = await async_client.capacity_providers.with_raw_response.update_capacity_provider(
    XAmzTargetUpdateCapacityProvider.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CAPACITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCapacityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateCapacityProviderOrStr](amazon_ecs/models/enums/x_amz_target_update_capacity_provider.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateCapacityProviderErrorBody](amazon_ecs/errors/update_capacity_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateCapacityProviderErrorBody](amazon_ecs/errors/update_capacity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Clusters

> Source: [Clusters](amazon_ecs/apis/clusters.py)

<details>
<summary><code>def create_cluster(x_amz_target: XAmzTargetAmazonEc2ContainerServiceClustersApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Amazon ECS cluster. By default, your account receives a default cluster when you launch your first container instance. However, you can create your own cluster with a unique name. When you call the CreateCluster API operation, Amazon ECS attempts to create the Amazon ECS service-linked role for your account. This is so that it can manage required resources in other Amazon Web Services services on your behalf. However, if the user that makes the call doesn't have permissions to create the service-linked role, it isn't created. For more information, see Using service-linked roles for Amazon ECS in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clusters.with_raw_response.create_cluster(
    XAmzTargetAmazonEc2ContainerServiceClustersApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClusterErrorBody
```

**Async**

```python
result = await async_client.clusters.with_raw_response.create_cluster(
    XAmzTargetAmazonEc2ContainerServiceClustersApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceClustersApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_clusters_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [CreateClusterErrorBody](amazon_ecs/errors/create_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateClusterErrorBody](amazon_ecs/errors/create_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cluster(x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified cluster. The cluster transitions to the INACTIVE state. Clusters with an INACTIVE status might remain discoverable in your account for a period of time. However, this behavior is subject to change in the future. We don't recommend that you rely on INACTIVE clusters persisting. You must deregister all container instances from this cluster before you may delete it. You can list the container instances in a cluster with ListContainerInstances and deregister them with DeregisterContainerInstance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clusters.with_raw_response.delete_cluster(
    XAmzTargetDeleteCluster.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClusterErrorBody
```

**Async**

```python
result = await async_client.clusters.with_raw_response.delete_cluster(
    XAmzTargetDeleteCluster.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteClusterOrStr](amazon_ecs/models/enums/x_amz_target_delete_cluster.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeleteClusterErrorBody](amazon_ecs/errors/delete_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteClusterErrorBody](amazon_ecs/errors/delete_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_clusters(x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeClustersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more of your clusters. For CLI examples, see describe-clusters.rst on GitHub.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clusters.with_raw_response.describe_clusters(
    XAmzTargetDescribeClusters.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_CLUSTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeClustersErrorBody
```

**Async**

```python
result = await async_client.clusters.with_raw_response.describe_clusters(
    XAmzTargetDescribeClusters.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_CLUSTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeClustersOrStr](amazon_ecs/models/enums/x_amz_target_describe_clusters.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeClustersErrorBody](amazon_ecs/errors/describe_clusters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeClustersErrorBody](amazon_ecs/errors/describe_clusters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_clusters(x_amz_target: XAmzTargetListClustersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListClustersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of existing clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clusters.with_raw_response.list_clusters(
    XAmzTargetListClusters.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_CLUSTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClustersErrorBody
```

**Async**

```python
result = await async_client.clusters.with_raw_response.list_clusters(
    XAmzTargetListClusters.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_CLUSTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListClustersOrStr](amazon_ecs/models/enums/x_amz_target_list_clusters.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListClustersErrorBody](amazon_ecs/errors/list_clusters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListClustersErrorBody](amazon_ecs/errors/list_clusters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the tags for an Amazon ECS resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clusters.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.clusters.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_ecs/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_ecs/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_ecs/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags that are associated with that resource are deleted as well.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clusters.with_raw_response.tag_resource(
    XAmzTargetTagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.clusters.with_raw_response.tag_resource(
    XAmzTargetTagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_ecs/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [TagResourceErrorBody](amazon_ecs/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_ecs/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes specified tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clusters.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.clusters.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_ecs/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_ecs/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_ecs/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_cluster(x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clusters.with_raw_response.update_cluster(
    XAmzTargetUpdateCluster.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClusterErrorBody
```

**Async**

```python
result = await async_client.clusters.with_raw_response.update_cluster(
    XAmzTargetUpdateCluster.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateClusterOrStr](amazon_ecs/models/enums/x_amz_target_update_cluster.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateClusterErrorBody](amazon_ecs/errors/update_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateClusterErrorBody](amazon_ecs/errors/update_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ContainerInstances

> Source: [ContainerInstances](amazon_ecs/apis/container_instances.py)

<details>
<summary><code>def deregister_container_instance(x_amz_target: XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterContainerInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deregisters an Amazon ECS container instance from the specified cluster. This instance is no longer available to run tasks. If you intend to use the container instance for some other purpose after deregistration, we recommend that you stop all of the tasks running on the container instance before deregistration. That prevents any orphaned tasks from consuming resources. Deregistering a container instance removes the instance from a cluster, but it doesn't terminate the EC2 instance. If you are finished using the instance, be sure to terminate it in the Amazon EC2 console to stop billing. If you terminate a running container instance, Amazon ECS automatically deregisters the instance from your cluster (stopped container instances or instances with disconnected agents aren't automatically deregistered when terminated).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_instances.with_raw_response.deregister_container_instance(
    XAmzTargetAmazonEc2ContainerServiceContainerInstancesApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DEREGISTER_CONTAINER_INSTANCE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterContainerInstanceErrorBody
```

**Async**

```python
result = await async_client.container_instances.with_raw_response.deregister_container_instance(
    XAmzTargetAmazonEc2ContainerServiceContainerInstancesApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DEREGISTER_CONTAINER_INSTANCE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterContainerInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceContainerInstancesApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_container_instances_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeregisterContainerInstanceErrorBody](amazon_ecs/errors/deregister_container_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterContainerInstanceErrorBody](amazon_ecs/errors/deregister_container_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_container_instances(x_amz_target: XAmzTargetDescribeContainerInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeContainerInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more container instances. Returns metadata about each container instance requested.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_instances.with_raw_response.describe_container_instances(
    XAmzTargetDescribeContainerInstances.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_CONTAINER_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContainerInstancesErrorBody
```

**Async**

```python
result = await async_client.container_instances.with_raw_response.describe_container_instances(
    XAmzTargetDescribeContainerInstances.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_CONTAINER_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContainerInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeContainerInstancesOrStr](amazon_ecs/models/enums/x_amz_target_describe_container_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeContainerInstancesErrorBody](amazon_ecs/errors/describe_container_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeContainerInstancesErrorBody](amazon_ecs/errors/describe_container_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_container_instances(x_amz_target: XAmzTargetListContainerInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListContainerInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of container instances in a specified cluster. You can filter the results of a ListContainerInstances operation with cluster query language statements inside the filter parameter. For more information, see Cluster Query Language in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_instances.with_raw_response.list_container_instances(
    XAmzTargetListContainerInstances.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_CONTAINER_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerInstancesErrorBody
```

**Async**

```python
result = await async_client.container_instances.with_raw_response.list_container_instances(
    XAmzTargetListContainerInstances.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_CONTAINER_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContainerInstancesOrStr](amazon_ecs/models/enums/x_amz_target_list_container_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListContainerInstancesErrorBody](amazon_ecs/errors/list_container_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListContainerInstancesErrorBody](amazon_ecs/errors/list_container_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_container_instance(x_amz_target: XAmzTargetRegisterContainerInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterContainerInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Registers an EC2 instance into the specified cluster. This instance becomes available to place containers on.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_instances.with_raw_response.register_container_instance(
    XAmzTargetRegisterContainerInstance.AMAZON_EC2_CONTAINER_SERVICE_V20141113_REGISTER_CONTAINER_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterContainerInstanceErrorBody
```

**Async**

```python
result = await async_client.container_instances.with_raw_response.register_container_instance(
    XAmzTargetRegisterContainerInstance.AMAZON_EC2_CONTAINER_SERVICE_V20141113_REGISTER_CONTAINER_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterContainerInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterContainerInstanceOrStr](amazon_ecs/models/enums/x_amz_target_register_container_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [RegisterContainerInstanceErrorBody](amazon_ecs/errors/register_container_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterContainerInstanceErrorBody](amazon_ecs/errors/register_container_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Daemon

> Source: [Daemon](amazon_ecs/apis/daemon.py)

<details>
<summary><code>def create_daemon(x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDaemonErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new daemon in the specified cluster and capacity providers. A daemon deploys cross-cutting software agents such as security monitoring, telemetry, and logging independently across your Amazon ECS infrastructure. Amazon ECS deploys exactly one daemon task on each container instance of the specified capacity providers. When a container instance registers with the cluster, Amazon ECS automatically starts daemon tasks. Amazon ECS starts a daemon task before scheduling other tasks. Daemons are essential for instance health - if a daemon task stops, Amazon ECS automatically drains and replaces that container instance. ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity Providers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.daemon.with_raw_response.create_daemon(
    XAmzTargetAmazonEc2ContainerServiceDaemonApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_DAEMON
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDaemonErrorBody
```

**Async**

```python
result = await async_client.daemon.with_raw_response.create_daemon(
    XAmzTargetAmazonEc2ContainerServiceDaemonApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_DAEMON
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDaemonErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_daemon_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [CreateDaemonErrorBody](amazon_ecs/errors/create_daemon_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDaemonErrorBody](amazon_ecs/errors/create_daemon_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_daemon(x_amz_target: XAmzTargetDeleteDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDaemonErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified daemon. The daemon must be in an ACTIVE state to be deleted. Deleting a daemon stops all running daemon tasks on the associated container instances. Amazon ECS drains existing container instances and provisions new instances without the deleted daemon. Amazon ECS automatically launches replacement tasks for your Amazon ECS services. ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity Providers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.daemon.with_raw_response.delete_daemon(
    XAmzTargetDeleteDaemon.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_DAEMON
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDaemonErrorBody
```

**Async**

```python
result = await async_client.daemon.with_raw_response.delete_daemon(
    XAmzTargetDeleteDaemon.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_DAEMON
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDaemonErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDaemonOrStr](amazon_ecs/models/enums/x_amz_target_delete_daemon.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeleteDaemonErrorBody](amazon_ecs/errors/delete_daemon_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDaemonErrorBody](amazon_ecs/errors/delete_daemon_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_daemon(x_amz_target: XAmzTargetDescribeDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDaemonErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified daemon.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.daemon.with_raw_response.describe_daemon(
    XAmzTargetDescribeDaemon.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDaemonErrorBody
```

**Async**

```python
result = await async_client.daemon.with_raw_response.describe_daemon(
    XAmzTargetDescribeDaemon.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDaemonErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDaemonOrStr](amazon_ecs/models/enums/x_amz_target_describe_daemon.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeDaemonErrorBody](amazon_ecs/errors/describe_daemon_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDaemonErrorBody](amazon_ecs/errors/describe_daemon_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_daemons(x_amz_target: XAmzTargetListDaemonsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDaemonsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of daemons. You can filter the results by cluster or capacity provider.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.daemon.with_raw_response.list_daemons(
    XAmzTargetListDaemons.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_DAEMONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDaemonsErrorBody
```

**Async**

```python
result = await async_client.daemon.with_raw_response.list_daemons(
    XAmzTargetListDaemons.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_DAEMONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDaemonsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDaemonsOrStr](amazon_ecs/models/enums/x_amz_target_list_daemons.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListDaemonsErrorBody](amazon_ecs/errors/list_daemons_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDaemonsErrorBody](amazon_ecs/errors/list_daemons_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_daemon(x_amz_target: XAmzTargetUpdateDaemonOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDaemonErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified daemon. When you update a daemon, a new deployment is triggered that progressively rolls out the changes to the container instances associated with the daemon's capacity providers. For more information, see Daemon deployments in the Amazon Elastic Container Service Developer Guide. Amazon ECS drains existing container instances and provisions new instances with the updated daemon. Amazon ECS automatically launches replacement tasks for your services. Updating a daemon triggers a rolling deployment that drains and replaces container instances. Plan updates during maintenance windows to minimize impact on running services. ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity Providers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.daemon.with_raw_response.update_daemon(
    XAmzTargetUpdateDaemon.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_DAEMON
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDaemonErrorBody
```

**Async**

```python
result = await async_client.daemon.with_raw_response.update_daemon(
    XAmzTargetUpdateDaemon.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_DAEMON
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDaemonErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDaemonOrStr](amazon_ecs/models/enums/x_amz_target_update_daemon.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateDaemonErrorBody](amazon_ecs/errors/update_daemon_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDaemonErrorBody](amazon_ecs/errors/update_daemon_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DaemonTaskDefinitionApi

> Source: [DaemonTaskDefinitionApi](amazon_ecs/apis/daemon_task_definition_api.py)

<details>
<summary><code>def delete_daemon_task_definition(x_amz_target: XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDaemonTaskDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified daemon task definition. After a daemon task definition is deleted, no new daemons can be created using this definition. Existing daemons that reference the deleted daemon task definition continue to run. A daemon task definition must be in an ACTIVE state to be deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.daemon_task_definition_api.with_raw_response.delete_daemon_task_definition(
    XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_DAEMON_TASK_DEFINITION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDaemonTaskDefinitionErrorBody
```

**Async**

```python
result = await async_client.daemon_task_definition_api.with_raw_response.delete_daemon_task_definition(
    XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_DAEMON_TASK_DEFINITION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDaemonTaskDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_daemon_task_definition_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeleteDaemonTaskDefinitionErrorBody](amazon_ecs/errors/delete_daemon_task_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDaemonTaskDefinitionErrorBody](amazon_ecs/errors/delete_daemon_task_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_daemon_task_definition(x_amz_target: XAmzTargetDescribeDaemonTaskDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDaemonTaskDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a daemon task definition. You can specify a family and revision to find information about a specific daemon task definition, or you can simply specify the family to find the latest ACTIVE revision in that family.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.daemon_task_definition_api.with_raw_response.describe_daemon_task_definition(
    XAmzTargetDescribeDaemonTaskDefinition.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON_TASK_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDaemonTaskDefinitionErrorBody
```

**Async**

```python
result = await async_client.daemon_task_definition_api.with_raw_response.describe_daemon_task_definition(
    XAmzTargetDescribeDaemonTaskDefinition.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON_TASK_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDaemonTaskDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDaemonTaskDefinitionOrStr](amazon_ecs/models/enums/x_amz_target_describe_daemon_task_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeDaemonTaskDefinitionErrorBody](amazon_ecs/errors/describe_daemon_task_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDaemonTaskDefinitionErrorBody](amazon_ecs/errors/describe_daemon_task_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_daemon_task_definitions(x_amz_target: XAmzTargetListDaemonTaskDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDaemonTaskDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of daemon task definitions that are registered to your account. You can filter the results by family name, status, or both to find daemon task definitions that match your criteria.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.daemon_task_definition_api.with_raw_response.list_daemon_task_definitions(
    XAmzTargetListDaemonTaskDefinitions.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_DAEMON_TASK_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDaemonTaskDefinitionsErrorBody
```

**Async**

```python
result = await async_client.daemon_task_definition_api.with_raw_response.list_daemon_task_definitions(
    XAmzTargetListDaemonTaskDefinitions.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_DAEMON_TASK_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDaemonTaskDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDaemonTaskDefinitionsOrStr](amazon_ecs/models/enums/x_amz_target_list_daemon_task_definitions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListDaemonTaskDefinitionsErrorBody](amazon_ecs/errors/list_daemon_task_definitions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDaemonTaskDefinitionsErrorBody](amazon_ecs/errors/list_daemon_task_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_daemon_task_definition(x_amz_target: XAmzTargetRegisterDaemonTaskDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterDaemonTaskDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a new daemon task definition from the supplied family and containerDefinitions. Optionally, you can add data volumes to your containers with the volumes parameter. For more information, see Daemon task definitions in the Amazon Elastic Container Service Developer Guide. A daemon task definition is a template that describes the containers that form a daemon. Daemons deploy cross-cutting software agents such as security monitoring, telemetry, and logging across your Amazon ECS infrastructure. Each time you call RegisterDaemonTaskDefinition, a new revision of the daemon task definition is created. You can't modify a revision after you register it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.daemon_task_definition_api.with_raw_response.register_daemon_task_definition(
    XAmzTargetRegisterDaemonTaskDefinition.AMAZON_EC2_CONTAINER_SERVICE_V20141113_REGISTER_DAEMON_TASK_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterDaemonTaskDefinitionErrorBody
```

**Async**

```python
result = await async_client.daemon_task_definition_api.with_raw_response.register_daemon_task_definition(
    XAmzTargetRegisterDaemonTaskDefinition.AMAZON_EC2_CONTAINER_SERVICE_V20141113_REGISTER_DAEMON_TASK_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterDaemonTaskDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterDaemonTaskDefinitionOrStr](amazon_ecs/models/enums/x_amz_target_register_daemon_task_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [RegisterDaemonTaskDefinitionErrorBody](amazon_ecs/errors/register_daemon_task_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterDaemonTaskDefinitionErrorBody](amazon_ecs/errors/register_daemon_task_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ExpressGatewayService

> Source: [ExpressGatewayService](amazon_ecs/apis/express_gateway_service.py)

<details>
<summary><code>def create_express_gateway_service(x_amz_target: XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateExpressGatewayServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Express service that simplifies deploying containerized web applications on Amazon ECS with managed Amazon Web Services infrastructure. This operation provisions and configures Application Load Balancers, target groups, security groups, and auto-scaling policies automatically. Specify a primary container configuration with your application image and basic settings. Amazon ECS creates the necessary Amazon Web Services resources for traffic distribution, health monitoring, network access control, and capacity management. Provide an execution role for task operations and an infrastructure role for managing Amazon Web Services resources on your behalf.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.express_gateway_service.with_raw_response.create_express_gateway_service(
    XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_EXPRESS_GATEWAY_SERVICE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExpressGatewayServiceErrorBody
```

**Async**

```python
result = await async_client.express_gateway_service.with_raw_response.create_express_gateway_service(
    XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_EXPRESS_GATEWAY_SERVICE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExpressGatewayServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_express_gateway_service_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [CreateExpressGatewayServiceErrorBody](amazon_ecs/errors/create_express_gateway_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateExpressGatewayServiceErrorBody](amazon_ecs/errors/create_express_gateway_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_express_gateway_service(x_amz_target: XAmzTargetDeleteExpressGatewayServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteExpressGatewayServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Express service and removes all associated Amazon Web Services resources. This operation stops service tasks, removes the Application Load Balancer, target groups, security groups, auto-scaling policies, and other managed infrastructure components. The service enters a DRAINING state where existing tasks complete current requests without starting new tasks. After all tasks stop, the service and infrastructure are permanently removed. This operation cannot be reversed. Back up important data and verify the service is no longer needed before deletion.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.express_gateway_service.with_raw_response.delete_express_gateway_service(
    XAmzTargetDeleteExpressGatewayService.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_EXPRESS_GATEWAY_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExpressGatewayServiceErrorBody
```

**Async**

```python
result = await async_client.express_gateway_service.with_raw_response.delete_express_gateway_service(
    XAmzTargetDeleteExpressGatewayService.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_EXPRESS_GATEWAY_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExpressGatewayServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteExpressGatewayServiceOrStr](amazon_ecs/models/enums/x_amz_target_delete_express_gateway_service.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeleteExpressGatewayServiceErrorBody](amazon_ecs/errors/delete_express_gateway_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteExpressGatewayServiceErrorBody](amazon_ecs/errors/delete_express_gateway_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_express_gateway_service(x_amz_target: XAmzTargetDescribeExpressGatewayServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeExpressGatewayServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves detailed information about an Express service, including current status, configuration, managed infrastructure, and service revisions. Returns comprehensive service details, active service revisions, ingress paths with endpoints, and managed Amazon Web Services resource status including load balancers and auto-scaling policies. Use the include parameter to retrieve additional information such as resource tags.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.express_gateway_service.with_raw_response.describe_express_gateway_service(
    XAmzTargetDescribeExpressGatewayService.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_EXPRESS_GATEWAY_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExpressGatewayServiceErrorBody
```

**Async**

```python
result = await async_client.express_gateway_service.with_raw_response.describe_express_gateway_service(
    XAmzTargetDescribeExpressGatewayService.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_EXPRESS_GATEWAY_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExpressGatewayServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeExpressGatewayServiceOrStr](amazon_ecs/models/enums/x_amz_target_describe_express_gateway_service.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeExpressGatewayServiceErrorBody](amazon_ecs/errors/describe_express_gateway_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeExpressGatewayServiceErrorBody](amazon_ecs/errors/describe_express_gateway_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_express_gateway_service(x_amz_target: XAmzTargetUpdateExpressGatewayServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateExpressGatewayServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing Express service configuration. Modifies container settings, resource allocation, auto-scaling configuration, and other service parameters without recreating the service. Amazon ECS creates a new service revision with updated configuration and performs a rolling deployment to replace existing tasks. The service remains available during updates, ensuring zero-downtime deployments. Some parameters like the infrastructure role cannot be modified after service creation and require creating a new service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.express_gateway_service.with_raw_response.update_express_gateway_service(
    XAmzTargetUpdateExpressGatewayService.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_EXPRESS_GATEWAY_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateExpressGatewayServiceErrorBody
```

**Async**

```python
result = await async_client.express_gateway_service.with_raw_response.update_express_gateway_service(
    XAmzTargetUpdateExpressGatewayService.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_EXPRESS_GATEWAY_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateExpressGatewayServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateExpressGatewayServiceOrStr](amazon_ecs/models/enums/x_amz_target_update_express_gateway_service.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateExpressGatewayServiceErrorBody](amazon_ecs/errors/update_express_gateway_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateExpressGatewayServiceErrorBody](amazon_ecs/errors/update_express_gateway_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GatewayApi

> Source: [GatewayApi](amazon_ecs/apis/gateway_api.py)

<details>
<summary><code>def associate_gateway_with_cluster(x_amz_target: XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateGatewayWithClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a gateway with an Amazon ECS cluster. After a cluster is associated with a gateway, services in that cluster can use the gateway for ingress. No changes take effect until you update a service in the cluster to use the gateway. A single cluster can be associated with up to 5 gateways.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_api.with_raw_response.associate_gateway_with_cluster(
    XAmzTargetAmazonEc2ContainerServiceGatewayApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_ASSOCIATE_GATEWAY_WITH_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateGatewayWithClusterErrorBody
```

**Async**

```python
result = await async_client.gateway_api.with_raw_response.associate_gateway_with_cluster(
    XAmzTargetAmazonEc2ContainerServiceGatewayApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_ASSOCIATE_GATEWAY_WITH_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateGatewayWithClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_gateway_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [AssociateGatewayWithClusterErrorBody](amazon_ecs/errors/associate_gateway_with_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateGatewayWithClusterErrorBody](amazon_ecs/errors/associate_gateway_with_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_gateway(x_amz_target: XAmzTargetCreateGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGatewayErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a gateway. A gateway defines and dynamically manages ingress paths for your Amazon ECS services, handling traffic routing and infrastructure across multiple services while optimizing infrastructure usage. CreateGateway is a synchronous operation and the gateway is returned with a status of ACTIVE. The load balancers and other infrastructure that a gateway manages aren't created until a service in an associated cluster begins using the gateway. To use this operation, you must have the iam:PassRole permission for the infrastructure role that you specify in infrastructureRoleArn.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_api.with_raw_response.create_gateway(
    XAmzTargetCreateGateway.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGatewayErrorBody
```

**Async**

```python
result = await async_client.gateway_api.with_raw_response.create_gateway(
    XAmzTargetCreateGateway.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGatewayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateGatewayOrStr](amazon_ecs/models/enums/x_amz_target_create_gateway.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [CreateGatewayErrorBody](amazon_ecs/errors/create_gateway_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGatewayErrorBody](amazon_ecs/errors/create_gateway_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_gateway(x_amz_target: XAmzTargetDeleteGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteGatewayErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a gateway. Before you can delete a gateway, deletion protection must be disabled and the gateway must not have any cluster associations that are in the ACTIVE or DISASSOCIATING state. If associations exist, the operation fails; disassociate all clusters first. DeleteGateway is a synchronous operation. After you delete a gateway, subsequent requests for it return a GatewayNotFoundException.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_api.with_raw_response.delete_gateway(
    XAmzTargetDeleteGateway.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGatewayErrorBody
```

**Async**

```python
result = await async_client.gateway_api.with_raw_response.delete_gateway(
    XAmzTargetDeleteGateway.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGatewayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteGatewayOrStr](amazon_ecs/models/enums/x_amz_target_delete_gateway.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeleteGatewayErrorBody](amazon_ecs/errors/delete_gateway_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteGatewayErrorBody](amazon_ecs/errors/delete_gateway_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_gateway(x_amz_target: XAmzTargetDescribeGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGatewayErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a gateway, including its configuration, status, and the type-specific infrastructure settings that it uses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_api.with_raw_response.describe_gateway(
    XAmzTargetDescribeGateway.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGatewayErrorBody
```

**Async**

```python
result = await async_client.gateway_api.with_raw_response.describe_gateway(
    XAmzTargetDescribeGateway.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGatewayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGatewayOrStr](amazon_ecs/models/enums/x_amz_target_describe_gateway.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeGatewayErrorBody](amazon_ecs/errors/describe_gateway_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGatewayErrorBody](amazon_ecs/errors/describe_gateway_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_gateway_from_cluster(x_amz_target: XAmzTargetDisassociateGatewayFromClusterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateGatewayFromClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the association between a gateway and an Amazon ECS cluster. The association remains in the DISASSOCIATING state until you remove all of the gateway routes for the cluster by updating the associated services. You can use ListGatewayRoutes with a cluster filter to determine which routes are preventing disassociation. No infrastructure changes are made until the affected services are updated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_api.with_raw_response.disassociate_gateway_from_cluster(
    XAmzTargetDisassociateGatewayFromCluster.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DISASSOCIATE_GATEWAY_FROM_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateGatewayFromClusterErrorBody
```

**Async**

```python
result = await async_client.gateway_api.with_raw_response.disassociate_gateway_from_cluster(
    XAmzTargetDisassociateGatewayFromCluster.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DISASSOCIATE_GATEWAY_FROM_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateGatewayFromClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateGatewayFromClusterOrStr](amazon_ecs/models/enums/x_amz_target_disassociate_gateway_from_cluster.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DisassociateGatewayFromClusterErrorBody](amazon_ecs/errors/disassociate_gateway_from_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateGatewayFromClusterErrorBody](amazon_ecs/errors/disassociate_gateway_from_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_gateways(x_amz_target: XAmzTargetListGatewaysOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGatewaysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of gateways in your account. You can filter the results by gateway name and status. The results are paginated. We recommend that you use pagination to ensure that the operation returns quickly and successfully.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_api.with_raw_response.list_gateways(
    XAmzTargetListGateways.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_GATEWAYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGatewaysErrorBody
```

**Async**

```python
result = await async_client.gateway_api.with_raw_response.list_gateways(
    XAmzTargetListGateways.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_GATEWAYS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGatewaysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGatewaysOrStr](amazon_ecs/models/enums/x_amz_target_list_gateways.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListGatewaysErrorBody](amazon_ecs/errors/list_gateways_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGatewaysErrorBody](amazon_ecs/errors/list_gateways_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_gateway(x_amz_target: XAmzTargetUpdateGatewayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateGatewayErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the configuration of a gateway. You can change only the properties that can be applied without interrupting traffic, and the configuration variant that you provide must match the gateway's type. UpdateGateway is an asynchronous operation: the changes are applied to each load balancer the gateway manages, and the gateway reports a status of UPDATE_IN_PROGRESS until the update completes. If Amazon ECS can't update one or more resources, it makes a best effort to update the rest and the gateway status changes to UPDATE_FAILED. Use DescribeGateway to inspect the gateway's statusReason and failures list, which gives the ARN of each load balancer that was not updated and the operation, error code, and message for each failure. If you specify infrastructureRoleArn, you must have the iam:PassRole permission for that role.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_api.with_raw_response.update_gateway(
    XAmzTargetUpdateGateway.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGatewayErrorBody
```

**Async**

```python
result = await async_client.gateway_api.with_raw_response.update_gateway(
    XAmzTargetUpdateGateway.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_GATEWAY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGatewayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateGatewayOrStr](amazon_ecs/models/enums/x_amz_target_update_gateway.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateGatewayErrorBody](amazon_ecs/errors/update_gateway_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateGatewayErrorBody](amazon_ecs/errors/update_gateway_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_ecs/apis/operations.py)

<details>
<summary><code>def continue_service_deployment(x_amz_target: XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ContinueServiceDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Continues or rolls back an Amazon ECS service deployment that is paused at a lifecycle hook. When a service deployment reaches a lifecycle stage that has a PAUSE hook configured, the deployment pauses and waits for an explicit action. Use this API to either continue the deployment to the next stage or roll back to the previous service revision. To find the hookId of the paused hook, call DescribeServiceDeployments and inspect the lifecycleHookDetails field. For more information, see Continuing Amazon ECS service deployments in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.continue_service_deployment(
    XAmzTargetAmazonEc2ContainerServiceOperationsApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CONTINUE_SERVICE_DEPLOYMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ContinueServiceDeploymentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.continue_service_deployment(
    XAmzTargetAmazonEc2ContainerServiceOperationsApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CONTINUE_SERVICE_DEPLOYMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ContinueServiceDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ContinueServiceDeploymentErrorBody](amazon_ecs/errors/continue_service_deployment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ContinueServiceDeploymentErrorBody](amazon_ecs/errors/continue_service_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_daemon_deployments(x_amz_target: XAmzTargetDescribeDaemonDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDaemonDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more of your daemon deployments. A daemon deployment orchestrates the progressive rollout of daemon task updates across container instances managed by the daemon's capacity providers. Each deployment includes circuit breaker and alarm-based rollback capabilities.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_daemon_deployments(
    XAmzTargetDescribeDaemonDeployments.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON_DEPLOYMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDaemonDeploymentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_daemon_deployments(
    XAmzTargetDescribeDaemonDeployments.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON_DEPLOYMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDaemonDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDaemonDeploymentsOrStr](amazon_ecs/models/enums/x_amz_target_describe_daemon_deployments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeDaemonDeploymentsErrorBody](amazon_ecs/errors/describe_daemon_deployments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDaemonDeploymentsErrorBody](amazon_ecs/errors/describe_daemon_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_daemon_revisions(x_amz_target: XAmzTargetDescribeDaemonRevisionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDaemonRevisionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more of your daemon revisions. A daemon revision is a snapshot of a daemon's configuration at the time a deployment was initiated. It captures the daemon task definition, container images, tag propagation, and execute command settings. Daemon revisions are immutable.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_daemon_revisions(
    XAmzTargetDescribeDaemonRevisions.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON_REVISIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDaemonRevisionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_daemon_revisions(
    XAmzTargetDescribeDaemonRevisions.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON_REVISIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDaemonRevisionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDaemonRevisionsOrStr](amazon_ecs/models/enums/x_amz_target_describe_daemon_revisions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeDaemonRevisionsErrorBody](amazon_ecs/errors/describe_daemon_revisions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDaemonRevisionsErrorBody](amazon_ecs/errors/describe_daemon_revisions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_gateway_resources(x_amz_target: XAmzTargetDescribeGatewayResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGatewayResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the infrastructure that a gateway has created and manages, so that you can follow the traffic path from top-level shared resources, such as load balancers, to the service-specific resources represented as gateway routes. Responses include only the Amazon Resource Names (ARNs) of gateway-managed infrastructure. For the current state of a resource, describe it with the corresponding Amazon Web Services service (Elastic Load Balancing, Amazon EC2, or Amazon Web Services Certificate Manager). The results are paginated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_gateway_resources(
    XAmzTargetDescribeGatewayResources.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_GATEWAY_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGatewayResourcesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_gateway_resources(
    XAmzTargetDescribeGatewayResources.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_GATEWAY_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGatewayResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGatewayResourcesOrStr](amazon_ecs/models/enums/x_amz_target_describe_gateway_resources.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeGatewayResourcesErrorBody](amazon_ecs/errors/describe_gateway_resources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGatewayResourcesErrorBody](amazon_ecs/errors/describe_gateway_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_gateway_route(x_amz_target: XAmzTargetDescribeGatewayRouteOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGatewayRouteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a gateway route, including its status, the service it routes traffic to, and the service-specific infrastructure, such as target groups and listener rules, that the gateway manages for it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_gateway_route(
    XAmzTargetDescribeGatewayRoute.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_GATEWAY_ROUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGatewayRouteErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_gateway_route(
    XAmzTargetDescribeGatewayRoute.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_GATEWAY_ROUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGatewayRouteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGatewayRouteOrStr](amazon_ecs/models/enums/x_amz_target_describe_gateway_route.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeGatewayRouteErrorBody](amazon_ecs/errors/describe_gateway_route_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGatewayRouteErrorBody](amazon_ecs/errors/describe_gateway_route_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_service_revisions(x_amz_target: XAmzTargetDescribeServiceRevisionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeServiceRevisionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more service revisions. A service revision is a version of the service that includes the values for the Amazon ECS resources (for example, task definition) and the environment resources (for example, load balancers, subnets, and security groups). For more information, see Amazon ECS service revisions. You can't describe a service revision that was created before October 25, 2024.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_service_revisions(
    XAmzTargetDescribeServiceRevisions.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_SERVICE_REVISIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServiceRevisionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_service_revisions(
    XAmzTargetDescribeServiceRevisions.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_SERVICE_REVISIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServiceRevisionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeServiceRevisionsOrStr](amazon_ecs/models/enums/x_amz_target_describe_service_revisions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeServiceRevisionsErrorBody](amazon_ecs/errors/describe_service_revisions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeServiceRevisionsErrorBody](amazon_ecs/errors/describe_service_revisions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def discover_poll_endpoint(x_amz_target: XAmzTargetDiscoverPollEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DiscoverPollEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Returns an endpoint for the Amazon ECS agent to poll for updates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.discover_poll_endpoint(
    XAmzTargetDiscoverPollEndpoint.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DISCOVER_POLL_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DiscoverPollEndpointErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.discover_poll_endpoint(
    XAmzTargetDiscoverPollEndpoint.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DISCOVER_POLL_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DiscoverPollEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDiscoverPollEndpointOrStr](amazon_ecs/models/enums/x_amz_target_discover_poll_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DiscoverPollEndpointErrorBody](amazon_ecs/errors/discover_poll_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DiscoverPollEndpointErrorBody](amazon_ecs/errors/discover_poll_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_command(x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExecuteCommandErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Runs a command remotely on a container within a task. If you use a condition key in your IAM policy to refine the conditions for the policy statement, for example limit the actions to a specific cluster, you receive an AccessDeniedException when there is a mismatch between the condition key value and the corresponding parameter value. For information about required permissions and considerations, see Using Amazon ECS Exec for debugging in the Amazon ECS Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.execute_command(
    XAmzTargetExecuteCommand.AMAZON_EC2_CONTAINER_SERVICE_V20141113_EXECUTE_COMMAND
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteCommandErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.execute_command(
    XAmzTargetExecuteCommand.AMAZON_EC2_CONTAINER_SERVICE_V20141113_EXECUTE_COMMAND
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteCommandErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExecuteCommandOrStr](amazon_ecs/models/enums/x_amz_target_execute_command.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ExecuteCommandErrorBody](amazon_ecs/errors/execute_command_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExecuteCommandErrorBody](amazon_ecs/errors/execute_command_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_task_protection(x_amz_target: XAmzTargetGetTaskProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTaskProtectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the protection status of tasks in an Amazon ECS service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_task_protection(
    XAmzTargetGetTaskProtection.AMAZON_EC2_CONTAINER_SERVICE_V20141113_GET_TASK_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaskProtectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_task_protection(
    XAmzTargetGetTaskProtection.AMAZON_EC2_CONTAINER_SERVICE_V20141113_GET_TASK_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaskProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTaskProtectionOrStr](amazon_ecs/models/enums/x_amz_target_get_task_protection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [GetTaskProtectionErrorBody](amazon_ecs/errors/get_task_protection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTaskProtectionErrorBody](amazon_ecs/errors/get_task_protection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_daemon_deployments(x_amz_target: XAmzTargetListDaemonDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDaemonDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of daemon deployments for a specified daemon. You can filter the results by status or creation time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_daemon_deployments(
    XAmzTargetListDaemonDeployments.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_DAEMON_DEPLOYMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDaemonDeploymentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_daemon_deployments(
    XAmzTargetListDaemonDeployments.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_DAEMON_DEPLOYMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDaemonDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDaemonDeploymentsOrStr](amazon_ecs/models/enums/x_amz_target_list_daemon_deployments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListDaemonDeploymentsErrorBody](amazon_ecs/errors/list_daemon_deployments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDaemonDeploymentsErrorBody](amazon_ecs/errors/list_daemon_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_gateway_cluster_associations(x_amz_target: XAmzTargetListGatewayClusterAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGatewayClusterAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the associations between gateways and clusters. You can filter the results by gateway, cluster, and status. The results are paginated. We recommend that you use pagination to ensure that the operation returns quickly and successfully.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_gateway_cluster_associations(
    XAmzTargetListGatewayClusterAssociations.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_GATEWAY_CLUSTER_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGatewayClusterAssociationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_gateway_cluster_associations(
    XAmzTargetListGatewayClusterAssociations.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_GATEWAY_CLUSTER_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGatewayClusterAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGatewayClusterAssociationsOrStr](amazon_ecs/models/enums/x_amz_target_list_gateway_cluster_associations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListGatewayClusterAssociationsErrorBody](amazon_ecs/errors/list_gateway_cluster_associations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGatewayClusterAssociationsErrorBody](amazon_ecs/errors/list_gateway_cluster_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_gateway_routes(x_amz_target: XAmzTargetListGatewayRoutesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGatewayRoutesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of gateway routes. A gateway route represents the association between a service and a gateway and the service-specific infrastructure the gateway manages for it. You can filter the results by gateway, cluster, service, container port name, and status. The results are paginated. We recommend that you use pagination to ensure that the operation returns quickly and successfully.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_gateway_routes(
    XAmzTargetListGatewayRoutes.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_GATEWAY_ROUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGatewayRoutesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_gateway_routes(
    XAmzTargetListGatewayRoutes.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_GATEWAY_ROUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGatewayRoutesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGatewayRoutesOrStr](amazon_ecs/models/enums/x_amz_target_list_gateway_routes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListGatewayRoutesErrorBody](amazon_ecs/errors/list_gateway_routes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGatewayRoutesErrorBody](amazon_ecs/errors/list_gateway_routes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_services_by_namespace(x_amz_target: XAmzTargetListServicesByNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListServicesByNamespaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation lists all of the services that are associated with a Cloud Map namespace. This list might include services in different clusters. In contrast, ListServices can only list services in one cluster at a time. If you need to filter the list of services in a single cluster by various parameters, use ListServices. For more information, see Service Connect in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_services_by_namespace(
    XAmzTargetListServicesByNamespace.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_SERVICES_BY_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServicesByNamespaceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_services_by_namespace(
    XAmzTargetListServicesByNamespace.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_SERVICES_BY_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServicesByNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListServicesByNamespaceOrStr](amazon_ecs/models/enums/x_amz_target_list_services_by_namespace.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListServicesByNamespaceErrorBody](amazon_ecs/errors/list_services_by_namespace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListServicesByNamespaceErrorBody](amazon_ecs/errors/list_services_by_namespace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource2(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the tags for an Amazon ECS resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource2(
    XAmzTargetListTagsForResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource2(
    XAmzTargetListTagsForResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_ecs/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListTagsForResource2ErrorBody](amazon_ecs/errors/list_tags_for_resource2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResource2ErrorBody](amazon_ecs/errors/list_tags_for_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_task_definition_families(x_amz_target: XAmzTargetListTaskDefinitionFamiliesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTaskDefinitionFamiliesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of task definition families that are registered to your account. This list includes task definition families that no longer have any ACTIVE task definition revisions. You can filter out task definition families that don't contain any ACTIVE task definition revisions by setting the status parameter to ACTIVE. You can also filter the results with the familyPrefix parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_task_definition_families(
    XAmzTargetListTaskDefinitionFamilies.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TASK_DEFINITION_FAMILIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaskDefinitionFamiliesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_task_definition_families(
    XAmzTargetListTaskDefinitionFamilies.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TASK_DEFINITION_FAMILIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaskDefinitionFamiliesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTaskDefinitionFamiliesOrStr](amazon_ecs/models/enums/x_amz_target_list_task_definition_families.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListTaskDefinitionFamiliesErrorBody](amazon_ecs/errors/list_task_definition_families_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTaskDefinitionFamiliesErrorBody](amazon_ecs/errors/list_task_definition_families_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_account_setting_default(x_amz_target: XAmzTargetPutAccountSettingDefaultOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAccountSettingDefaultErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an account setting for all users on an account for whom no individual account setting has been specified. Account settings are set on a per-Region basis.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_account_setting_default(
    XAmzTargetPutAccountSettingDefault.AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_ACCOUNT_SETTING_DEFAULT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountSettingDefaultErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_account_setting_default(
    XAmzTargetPutAccountSettingDefault.AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_ACCOUNT_SETTING_DEFAULT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountSettingDefaultErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAccountSettingDefaultOrStr](amazon_ecs/models/enums/x_amz_target_put_account_setting_default.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [PutAccountSettingDefaultErrorBody](amazon_ecs/errors/put_account_setting_default_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAccountSettingDefaultErrorBody](amazon_ecs/errors/put_account_setting_default_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_cluster_capacity_providers(x_amz_target: XAmzTargetPutClusterCapacityProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutClusterCapacityProvidersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the available capacity providers and the default capacity provider strategy for a cluster. You must specify both the available capacity providers and a default capacity provider strategy for the cluster. If the specified cluster has existing capacity providers associated with it, you must specify all existing capacity providers in addition to any new ones you want to add. Any existing capacity providers that are associated with a cluster that are omitted from a PutClusterCapacityProviders API call will be disassociated with the cluster. You can only disassociate an existing capacity provider from a cluster if it's not being used by any existing tasks. When creating a service or running a task on a cluster, if no capacity provider or launch type is specified, then the cluster's default capacity provider strategy is used. We recommend that you define a default capacity provider strategy for your cluster. However, you must specify an empty array ([]) to bypass defining a default strategy. Amazon ECS Managed Instances doesn't support this, because when you create a capacity provider with Amazon ECS Managed Instances, it becomes available only within the specified cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_cluster_capacity_providers(
    XAmzTargetPutClusterCapacityProviders.AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_CLUSTER_CAPACITY_PROVIDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutClusterCapacityProvidersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_cluster_capacity_providers(
    XAmzTargetPutClusterCapacityProviders.AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_CLUSTER_CAPACITY_PROVIDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutClusterCapacityProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutClusterCapacityProvidersOrStr](amazon_ecs/models/enums/x_amz_target_put_cluster_capacity_providers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [PutClusterCapacityProvidersErrorBody](amazon_ecs/errors/put_cluster_capacity_providers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutClusterCapacityProvidersErrorBody](amazon_ecs/errors/put_cluster_capacity_providers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_attachment_state_changes(x_amz_target: XAmzTargetSubmitAttachmentStateChangesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SubmitAttachmentStateChangesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent to acknowledge that an attachment changed states.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.submit_attachment_state_changes(
    XAmzTargetSubmitAttachmentStateChanges.AMAZON_EC2_CONTAINER_SERVICE_V20141113_SUBMIT_ATTACHMENT_STATE_CHANGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitAttachmentStateChangesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.submit_attachment_state_changes(
    XAmzTargetSubmitAttachmentStateChanges.AMAZON_EC2_CONTAINER_SERVICE_V20141113_SUBMIT_ATTACHMENT_STATE_CHANGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitAttachmentStateChangesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSubmitAttachmentStateChangesOrStr](amazon_ecs/models/enums/x_amz_target_submit_attachment_state_changes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [SubmitAttachmentStateChangesErrorBody](amazon_ecs/errors/submit_attachment_state_changes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SubmitAttachmentStateChangesErrorBody](amazon_ecs/errors/submit_attachment_state_changes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_container_state_change(x_amz_target: XAmzTargetSubmitContainerStateChangeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SubmitContainerStateChangeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent to acknowledge that a container changed states.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.submit_container_state_change(
    XAmzTargetSubmitContainerStateChange.AMAZON_EC2_CONTAINER_SERVICE_V20141113_SUBMIT_CONTAINER_STATE_CHANGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitContainerStateChangeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.submit_container_state_change(
    XAmzTargetSubmitContainerStateChange.AMAZON_EC2_CONTAINER_SERVICE_V20141113_SUBMIT_CONTAINER_STATE_CHANGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitContainerStateChangeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSubmitContainerStateChangeOrStr](amazon_ecs/models/enums/x_amz_target_submit_container_state_change.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [SubmitContainerStateChangeErrorBody](amazon_ecs/errors/submit_container_state_change_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SubmitContainerStateChangeErrorBody](amazon_ecs/errors/submit_container_state_change_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_task_state_change(x_amz_target: XAmzTargetSubmitTaskStateChangeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SubmitTaskStateChangeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent. Sent to acknowledge that a task changed states.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.submit_task_state_change(
    XAmzTargetSubmitTaskStateChange.AMAZON_EC2_CONTAINER_SERVICE_V20141113_SUBMIT_TASK_STATE_CHANGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitTaskStateChangeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.submit_task_state_change(
    XAmzTargetSubmitTaskStateChange.AMAZON_EC2_CONTAINER_SERVICE_V20141113_SUBMIT_TASK_STATE_CHANGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitTaskStateChangeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSubmitTaskStateChangeOrStr](amazon_ecs/models/enums/x_amz_target_submit_task_state_change.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [SubmitTaskStateChangeErrorBody](amazon_ecs/errors/submit_task_state_change_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SubmitTaskStateChangeErrorBody](amazon_ecs/errors/submit_task_state_change_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource2(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags that are associated with that resource are deleted as well.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource2(
    XAmzTargetTagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource2(
    XAmzTargetTagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_ecs/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [TagResource2ErrorBody](amazon_ecs/errors/tag_resource2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResource2ErrorBody](amazon_ecs/errors/tag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource2(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes specified tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource2(
    XAmzTargetUntagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource2(
    XAmzTargetUntagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_ecs/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UntagResource2ErrorBody](amazon_ecs/errors/untag_resource2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResource2ErrorBody](amazon_ecs/errors/untag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_cluster_settings(x_amz_target: XAmzTargetUpdateClusterSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateClusterSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the settings to use for a cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_cluster_settings(
    XAmzTargetUpdateClusterSettings.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CLUSTER_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClusterSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_cluster_settings(
    XAmzTargetUpdateClusterSettings.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CLUSTER_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClusterSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateClusterSettingsOrStr](amazon_ecs/models/enums/x_amz_target_update_cluster_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateClusterSettingsErrorBody](amazon_ecs/errors/update_cluster_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateClusterSettingsErrorBody](amazon_ecs/errors/update_cluster_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_container_agent(x_amz_target: XAmzTargetUpdateContainerAgentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateContainerAgentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the Amazon ECS container agent on a specified container instance. Updating the Amazon ECS container agent doesn't interrupt running tasks or services on the container instance. The process for updating the agent differs depending on whether your container instance was launched with the Amazon ECS-optimized AMI or another operating system. The UpdateContainerAgent API isn't supported for container instances using the Amazon ECS-optimized Amazon Linux 2 (arm64) AMI. To update the container agent, you can update the ecs-init package. This updates the agent. For more information, see Updating the Amazon ECS container agent in the Amazon Elastic Container Service Developer Guide. Agent updates with the UpdateContainerAgent API operation do not apply to Windows container instances. We recommend that you launch new container instances to update the agent version in your Windows clusters. The UpdateContainerAgent API requires an Amazon ECS-optimized AMI or Amazon Linux AMI with the ecs-init service installed and running. For help updating the Amazon ECS container agent on other operating systems, see Manually updating the Amazon ECS container agent in the Amazon Elastic Container S

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_container_agent(
    XAmzTargetUpdateContainerAgent.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CONTAINER_AGENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerAgentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_container_agent(
    XAmzTargetUpdateContainerAgent.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CONTAINER_AGENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerAgentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateContainerAgentOrStr](amazon_ecs/models/enums/x_amz_target_update_container_agent.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateContainerAgentErrorBody](amazon_ecs/errors/update_container_agent_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateContainerAgentErrorBody](amazon_ecs/errors/update_container_agent_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_container_instances_state(x_amz_target: XAmzTargetUpdateContainerInstancesStateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateContainerInstancesStateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the status of an Amazon ECS container instance. Once a container instance has reached an ACTIVE state, you can change the status of a container instance to DRAINING to manually remove an instance from a cluster, for example to perform system updates, update the Docker daemon, or scale down the cluster size. A container instance can't be changed to DRAINING until it has reached an ACTIVE status. If the instance is in any other status, an error will be received. When you set a container instance to DRAINING, Amazon ECS prevents new tasks from being scheduled for placement on the container instance and replacement service tasks are started on other container instances in the cluster if the resources are available. Service tasks on the container instance that are in the PENDING state are stopped immediately. Service tasks on the container instance that are in the RUNNING state are stopped and replaced according to the service's deployment configuration parameters, minimumHealthyPercent and maximumPercent. You can change the deployment configuration of your service using UpdateService. If minimumHealthyPercent is below 100%, the scheduler can ignore desiredCount temporarily dur

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_container_instances_state(
    XAmzTargetUpdateContainerInstancesState.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CONTAINER_INSTANCES_STATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerInstancesStateErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_container_instances_state(
    XAmzTargetUpdateContainerInstancesState.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CONTAINER_INSTANCES_STATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerInstancesStateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateContainerInstancesStateOrStr](amazon_ecs/models/enums/x_amz_target_update_container_instances_state.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateContainerInstancesStateErrorBody](amazon_ecs/errors/update_container_instances_state_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateContainerInstancesStateErrorBody](amazon_ecs/errors/update_container_instances_state_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_service_primary_task_set(x_amz_target: XAmzTargetUpdateServicePrimaryTaskSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateServicePrimaryTaskSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies which task set in a service is the primary task set. Any parameters that are updated on the primary task set in a service will transition to the service. This is used when a service uses the EXTERNAL deployment controller type. For more information, see Amazon ECS Deployment Types in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_service_primary_task_set(
    XAmzTargetUpdateServicePrimaryTaskSet.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_SERVICE_PRIMARY_TASK_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServicePrimaryTaskSetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_service_primary_task_set(
    XAmzTargetUpdateServicePrimaryTaskSet.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_SERVICE_PRIMARY_TASK_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServicePrimaryTaskSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateServicePrimaryTaskSetOrStr](amazon_ecs/models/enums/x_amz_target_update_service_primary_task_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateServicePrimaryTaskSetErrorBody](amazon_ecs/errors/update_service_primary_task_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateServicePrimaryTaskSetErrorBody](amazon_ecs/errors/update_service_primary_task_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_task_protection(x_amz_target: XAmzTargetUpdateTaskProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTaskProtectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the protection status of a task. You can set protectionEnabled to true to protect your task from termination during scale-in events from Service Autoscaling or deployments. Task-protection, by default, expires after 2 hours at which point Amazon ECS clears the protectionEnabled property making the task eligible for termination by a subsequent scale-in event. You can specify a custom expiration period for task protection from 1 minute to up to 2,880 minutes (48 hours). To specify the custom expiration period, set the expiresInMinutes property. The expiresInMinutes property is always reset when you invoke this operation for a task that already has protectionEnabled set to true. You can keep extending the protection expiration period of a task by invoking this operation repeatedly. To learn more about Amazon ECS task protection, see Task scale-in protection in the Amazon Elastic Container Service Developer Guide . This operation is only supported for tasks belonging to an Amazon ECS service. Invoking this operation for a standalone task will result in an TASK_NOT_VALID failure. For more information, see API failure reasons. If you prefer to set task protection from within the

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_task_protection(
    XAmzTargetUpdateTaskProtection.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_TASK_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTaskProtectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_task_protection(
    XAmzTargetUpdateTaskProtection.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_TASK_PROTECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTaskProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTaskProtectionOrStr](amazon_ecs/models/enums/x_amz_target_update_task_protection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateTaskProtectionErrorBody](amazon_ecs/errors/update_task_protection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTaskProtectionErrorBody](amazon_ecs/errors/update_task_protection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ServiceDeploymentApi

> Source: [ServiceDeploymentApi](amazon_ecs/apis/service_deployment_api.py)

<details>
<summary><code>def describe_service_deployments(x_amz_target: XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeServiceDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more of your service deployments. A service deployment happens when you release a software update for the service. For more information, see View service history using Amazon ECS service deployments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_deployment_api.with_raw_response.describe_service_deployments(
    XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_SERVICE_DEPLOYMENTS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServiceDeploymentsErrorBody
```

**Async**

```python
result = await async_client.service_deployment_api.with_raw_response.describe_service_deployments(
    XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_SERVICE_DEPLOYMENTS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServiceDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_service_deployment_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeServiceDeploymentsErrorBody](amazon_ecs/errors/describe_service_deployments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeServiceDeploymentsErrorBody](amazon_ecs/errors/describe_service_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_service_deployments(x_amz_target: XAmzTargetListServiceDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListServiceDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation lists all the service deployments that meet the specified filter criteria. A service deployment happens when you release a software update for the service. You route traffic from the running service revisions to the new service revison and control the number of running tasks. This API returns the values that you use for the request parameters in DescribeServiceRevisions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_deployment_api.with_raw_response.list_service_deployments(
    XAmzTargetListServiceDeployments.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_SERVICE_DEPLOYMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceDeploymentsErrorBody
```

**Async**

```python
result = await async_client.service_deployment_api.with_raw_response.list_service_deployments(
    XAmzTargetListServiceDeployments.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_SERVICE_DEPLOYMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServiceDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListServiceDeploymentsOrStr](amazon_ecs/models/enums/x_amz_target_list_service_deployments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListServiceDeploymentsErrorBody](amazon_ecs/errors/list_service_deployments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListServiceDeploymentsErrorBody](amazon_ecs/errors/list_service_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_service_deployment(x_amz_target: XAmzTargetStopServiceDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopServiceDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops an ongoing service deployment. The following stop types are avaiable: ROLLBACK - This option rolls back the service deployment to the previous service revision. You can use this option even if you didn't configure the service deployment for the rollback option. For more information, see Stopping Amazon ECS service deployments in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_deployment_api.with_raw_response.stop_service_deployment(
    XAmzTargetStopServiceDeployment.AMAZON_EC2_CONTAINER_SERVICE_V20141113_STOP_SERVICE_DEPLOYMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopServiceDeploymentErrorBody
```

**Async**

```python
result = await async_client.service_deployment_api.with_raw_response.stop_service_deployment(
    XAmzTargetStopServiceDeployment.AMAZON_EC2_CONTAINER_SERVICE_V20141113_STOP_SERVICE_DEPLOYMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopServiceDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopServiceDeploymentOrStr](amazon_ecs/models/enums/x_amz_target_stop_service_deployment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [StopServiceDeploymentErrorBody](amazon_ecs/errors/stop_service_deployment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopServiceDeploymentErrorBody](amazon_ecs/errors/stop_service_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TaskDefinitions

> Source: [TaskDefinitions](amazon_ecs/apis/task_definitions.py)

<details>
<summary><code>def delete_task_definitions(x_amz_target: XAmzTargetDeleteTaskDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTaskDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes one or more task definitions. You must deregister a task definition revision before you delete it. For more information, see DeregisterTaskDefinition. When you delete a task definition revision, it is immediately transitions from the INACTIVE to DELETE_IN_PROGRESS. Existing tasks and services that reference a DELETE_IN_PROGRESS task definition revision continue to run without disruption. Existing services that reference a DELETE_IN_PROGRESS task definition revision can still scale up or down by modifying the service's desired count. You can't use a DELETE_IN_PROGRESS task definition revision to run new tasks or create new services. You also can't update an existing service to reference a DELETE_IN_PROGRESS task definition revision. A task definition revision will stay in DELETE_IN_PROGRESS status until all the associated tasks and services have been terminated. When you delete all INACTIVE task definition revisions, the task definition name is not displayed in the console and not returned in the API. If a task definition revisions are in the DELETE_IN_PROGRESS state, the task definition name is displayed in the console and returned in the API. The task definition name is re

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_definitions.with_raw_response.delete_task_definitions(
    XAmzTargetDeleteTaskDefinitions.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_TASK_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTaskDefinitionsErrorBody
```

**Async**

```python
result = await async_client.task_definitions.with_raw_response.delete_task_definitions(
    XAmzTargetDeleteTaskDefinitions.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_TASK_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTaskDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTaskDefinitionsOrStr](amazon_ecs/models/enums/x_amz_target_delete_task_definitions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeleteTaskDefinitionsErrorBody](amazon_ecs/errors/delete_task_definitions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTaskDefinitionsErrorBody](amazon_ecs/errors/delete_task_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deregister_task_definition(x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterTaskDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deregisters the specified task definition by family and revision. Upon deregistration, the task definition is marked as INACTIVE. Existing tasks and services that reference an INACTIVE task definition continue to run without disruption. Existing services that reference an INACTIVE task definition can still scale up or down by modifying the service's desired count. If you want to delete a task definition revision, you must first deregister the task definition revision. You can't use an INACTIVE task definition to run new tasks or create new services, and you can't update an existing service to reference an INACTIVE task definition. However, there may be up to a 10-minute window following deregistration where these restrictions have not yet taken effect. At this time, INACTIVE task definitions remain discoverable in your account indefinitely. However, this behavior is subject to change in the future. We don't recommend that you rely on INACTIVE task definitions persisting beyond the lifecycle of any associated tasks and services. You must deregister a task definition revision before you delete it. For more information, see DeleteTaskDefinitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_definitions.with_raw_response.deregister_task_definition(
    XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DEREGISTER_TASK_DEFINITION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterTaskDefinitionErrorBody
```

**Async**

```python
result = await async_client.task_definitions.with_raw_response.deregister_task_definition(
    XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DEREGISTER_TASK_DEFINITION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterTaskDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_task_definitions_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeregisterTaskDefinitionErrorBody](amazon_ecs/errors/deregister_task_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterTaskDefinitionErrorBody](amazon_ecs/errors/deregister_task_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_task_definition(x_amz_target: XAmzTargetDescribeTaskDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTaskDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a task definition. You can specify a family and revision to find information about a specific task definition, or you can simply specify the family to find the latest ACTIVE revision in that family. You can only describe INACTIVE task definitions while an active task or service references them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_definitions.with_raw_response.describe_task_definition(
    XAmzTargetDescribeTaskDefinition.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_TASK_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTaskDefinitionErrorBody
```

**Async**

```python
result = await async_client.task_definitions.with_raw_response.describe_task_definition(
    XAmzTargetDescribeTaskDefinition.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_TASK_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTaskDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTaskDefinitionOrStr](amazon_ecs/models/enums/x_amz_target_describe_task_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeTaskDefinitionErrorBody](amazon_ecs/errors/describe_task_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTaskDefinitionErrorBody](amazon_ecs/errors/describe_task_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource3(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResource3ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the tags for an Amazon ECS resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_definitions.with_raw_response.list_tags_for_resource3(
    XAmzTargetListTagsForResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource3ErrorBody
```

**Async**

```python
result = await async_client.task_definitions.with_raw_response.list_tags_for_resource3(
    XAmzTargetListTagsForResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource3ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_ecs/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListTagsForResource3ErrorBody](amazon_ecs/errors/list_tags_for_resource3_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResource3ErrorBody](amazon_ecs/errors/list_tags_for_resource3_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_task_definition_families2(x_amz_target: XAmzTargetListTaskDefinitionFamiliesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTaskDefinitionFamilies2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of task definition families that are registered to your account. This list includes task definition families that no longer have any ACTIVE task definition revisions. You can filter out task definition families that don't contain any ACTIVE task definition revisions by setting the status parameter to ACTIVE. You can also filter the results with the familyPrefix parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_definitions.with_raw_response.list_task_definition_families2(
    XAmzTargetListTaskDefinitionFamilies.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TASK_DEFINITION_FAMILIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaskDefinitionFamilies2ErrorBody
```

**Async**

```python
result = await async_client.task_definitions.with_raw_response.list_task_definition_families2(
    XAmzTargetListTaskDefinitionFamilies.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TASK_DEFINITION_FAMILIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaskDefinitionFamilies2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTaskDefinitionFamiliesOrStr](amazon_ecs/models/enums/x_amz_target_list_task_definition_families.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListTaskDefinitionFamilies2ErrorBody](amazon_ecs/errors/list_task_definition_families2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTaskDefinitionFamilies2ErrorBody](amazon_ecs/errors/list_task_definition_families2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_task_definitions(x_amz_target: XAmzTargetListTaskDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTaskDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of task definitions that are registered to your account. You can filter the results by family name with the familyPrefix parameter or by status with the status parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_definitions.with_raw_response.list_task_definitions(
    XAmzTargetListTaskDefinitions.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TASK_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaskDefinitionsErrorBody
```

**Async**

```python
result = await async_client.task_definitions.with_raw_response.list_task_definitions(
    XAmzTargetListTaskDefinitions.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TASK_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaskDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTaskDefinitionsOrStr](amazon_ecs/models/enums/x_amz_target_list_task_definitions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListTaskDefinitionsErrorBody](amazon_ecs/errors/list_task_definitions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTaskDefinitionsErrorBody](amazon_ecs/errors/list_task_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_task_definition(x_amz_target: XAmzTargetRegisterTaskDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterTaskDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a new task definition from the supplied family and containerDefinitions. Optionally, you can add data volumes to your containers with the volumes parameter. For more information about task definition parameters and defaults, see Amazon ECS Task Definitions in the Amazon Elastic Container Service Developer Guide. You can specify a role for your task with the taskRoleArn parameter. When you specify a role for a task, its containers can then use the latest versions of the CLI or SDKs to make API requests to the Amazon Web Services services that are specified in the policy that's associated with the role. For more information, see IAM Roles for Tasks in the Amazon Elastic Container Service Developer Guide. You can specify a Docker networking mode for the containers in your task definition with the networkMode parameter. If you specify the awsvpc network mode, the task is allocated an elastic network interface, and you must specify a NetworkConfiguration when you create a service or run a task with the task definition. For more information, see Task Networking in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_definitions.with_raw_response.register_task_definition(
    XAmzTargetRegisterTaskDefinition.AMAZON_EC2_CONTAINER_SERVICE_V20141113_REGISTER_TASK_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterTaskDefinitionErrorBody
```

**Async**

```python
result = await async_client.task_definitions.with_raw_response.register_task_definition(
    XAmzTargetRegisterTaskDefinition.AMAZON_EC2_CONTAINER_SERVICE_V20141113_REGISTER_TASK_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterTaskDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterTaskDefinitionOrStr](amazon_ecs/models/enums/x_amz_target_register_task_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [RegisterTaskDefinitionErrorBody](amazon_ecs/errors/register_task_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterTaskDefinitionErrorBody](amazon_ecs/errors/register_task_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource3(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResource3ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags that are associated with that resource are deleted as well.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_definitions.with_raw_response.tag_resource3(
    XAmzTargetTagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource3ErrorBody
```

**Async**

```python
result = await async_client.task_definitions.with_raw_response.tag_resource3(
    XAmzTargetTagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource3ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_ecs/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [TagResource3ErrorBody](amazon_ecs/errors/tag_resource3_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResource3ErrorBody](amazon_ecs/errors/tag_resource3_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource3(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResource3ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes specified tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_definitions.with_raw_response.untag_resource3(
    XAmzTargetUntagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource3ErrorBody
```

**Async**

```python
result = await async_client.task_definitions.with_raw_response.untag_resource3(
    XAmzTargetUntagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource3ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_ecs/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UntagResource3ErrorBody](amazon_ecs/errors/untag_resource3_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResource3ErrorBody](amazon_ecs/errors/untag_resource3_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TaskSetApi

> Source: [TaskSetApi](amazon_ecs/apis/task_set_api.py)

<details>
<summary><code>def create_task_set(x_amz_target: XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTaskSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a task set in the specified cluster and service. This is used when a service uses the EXTERNAL deployment controller type. For more information, see Amazon ECS deployment types in the Amazon Elastic Container Service Developer Guide. On March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task definition revision is not specified, authorization will occur using the latest revision of a task definition. For information about the maximum number of task sets and other quotas, see Amazon ECS service quotas in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_set_api.with_raw_response.create_task_set(
    XAmzTargetAmazonEc2ContainerServiceTaskSetApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_TASK_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTaskSetErrorBody
```

**Async**

```python
result = await async_client.task_set_api.with_raw_response.create_task_set(
    XAmzTargetAmazonEc2ContainerServiceTaskSetApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_TASK_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTaskSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_task_set_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [CreateTaskSetErrorBody](amazon_ecs/errors/create_task_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTaskSetErrorBody](amazon_ecs/errors/create_task_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_task_set(x_amz_target: XAmzTargetDeleteTaskSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTaskSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified task set within a service. This is used when a service uses the EXTERNAL deployment controller type. For more information, see Amazon ECS deployment types in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_set_api.with_raw_response.delete_task_set(
    XAmzTargetDeleteTaskSet.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_TASK_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTaskSetErrorBody
```

**Async**

```python
result = await async_client.task_set_api.with_raw_response.delete_task_set(
    XAmzTargetDeleteTaskSet.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_TASK_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTaskSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTaskSetOrStr](amazon_ecs/models/enums/x_amz_target_delete_task_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DeleteTaskSetErrorBody](amazon_ecs/errors/delete_task_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTaskSetErrorBody](amazon_ecs/errors/delete_task_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_task_sets(x_amz_target: XAmzTargetDescribeTaskSetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTaskSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the task sets in the specified cluster and service. This is used when a service uses the EXTERNAL deployment controller type. For more information, see Amazon ECS Deployment Types in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_set_api.with_raw_response.describe_task_sets(
    XAmzTargetDescribeTaskSets.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_TASK_SETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTaskSetsErrorBody
```

**Async**

```python
result = await async_client.task_set_api.with_raw_response.describe_task_sets(
    XAmzTargetDescribeTaskSets.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_TASK_SETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTaskSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTaskSetsOrStr](amazon_ecs/models/enums/x_amz_target_describe_task_sets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeTaskSetsErrorBody](amazon_ecs/errors/describe_task_sets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTaskSetsErrorBody](amazon_ecs/errors/describe_task_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_task_set(x_amz_target: XAmzTargetUpdateTaskSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTaskSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies a task set. This is used when a service uses the EXTERNAL deployment controller type. For more information, see Amazon ECS Deployment Types in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_set_api.with_raw_response.update_task_set(
    XAmzTargetUpdateTaskSet.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_TASK_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTaskSetErrorBody
```

**Async**

```python
result = await async_client.task_set_api.with_raw_response.update_task_set(
    XAmzTargetUpdateTaskSet.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_TASK_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTaskSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTaskSetOrStr](amazon_ecs/models/enums/x_amz_target_update_task_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UpdateTaskSetErrorBody](amazon_ecs/errors/update_task_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTaskSetErrorBody](amazon_ecs/errors/update_task_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tasks

> Source: [Tasks](amazon_ecs/apis/tasks.py)

<details>
<summary><code>def describe_tasks(x_amz_target: XAmzTargetDescribeTasksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a specified task or tasks. Currently, stopped tasks appear in the returned results for at least one hour. If you have tasks with tags, and then delete the cluster, the tagged tasks are returned in the response. If you create a new cluster with the same name as the deleted cluster, the tagged tasks are not included in the response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tasks.with_raw_response.describe_tasks(
    XAmzTargetDescribeTasks.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTasksErrorBody
```

**Async**

```python
result = await async_client.tasks.with_raw_response.describe_tasks(
    XAmzTargetDescribeTasks.AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTasksOrStr](amazon_ecs/models/enums/x_amz_target_describe_tasks.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [DescribeTasksErrorBody](amazon_ecs/errors/describe_tasks_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTasksErrorBody](amazon_ecs/errors/describe_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_command2(x_amz_target: XAmzTargetExecuteCommandOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExecuteCommand2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Runs a command remotely on a container within a task. If you use a condition key in your IAM policy to refine the conditions for the policy statement, for example limit the actions to a specific cluster, you receive an AccessDeniedException when there is a mismatch between the condition key value and the corresponding parameter value. For information about required permissions and considerations, see Using Amazon ECS Exec for debugging in the Amazon ECS Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tasks.with_raw_response.execute_command2(
    XAmzTargetExecuteCommand.AMAZON_EC2_CONTAINER_SERVICE_V20141113_EXECUTE_COMMAND
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteCommand2ErrorBody
```

**Async**

```python
result = await async_client.tasks.with_raw_response.execute_command2(
    XAmzTargetExecuteCommand.AMAZON_EC2_CONTAINER_SERVICE_V20141113_EXECUTE_COMMAND
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteCommand2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExecuteCommandOrStr](amazon_ecs/models/enums/x_amz_target_execute_command.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ExecuteCommand2ErrorBody](amazon_ecs/errors/execute_command2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExecuteCommand2ErrorBody](amazon_ecs/errors/execute_command2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource4(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResource4ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the tags for an Amazon ECS resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tasks.with_raw_response.list_tags_for_resource4(
    XAmzTargetListTagsForResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource4ErrorBody
```

**Async**

```python
result = await async_client.tasks.with_raw_response.list_tags_for_resource4(
    XAmzTargetListTagsForResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource4ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_ecs/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListTagsForResource4ErrorBody](amazon_ecs/errors/list_tags_for_resource4_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResource4ErrorBody](amazon_ecs/errors/list_tags_for_resource4_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tasks(x_amz_target: XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of tasks. You can filter the results by cluster, task definition family, container instance, launch type, what IAM principal started the task, or by the desired status of the task. Recently stopped tasks might appear in the returned results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tasks.with_raw_response.list_tasks(
    XAmzTargetAmazonEc2ContainerServiceTasksApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTasksErrorBody
```

**Async**

```python
result = await async_client.tasks.with_raw_response.list_tasks(
    XAmzTargetAmazonEc2ContainerServiceTasksApi.AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr](amazon_ecs/models/enums/x_amz_target_amazon_ec2_container_service_tasks_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [ListTasksErrorBody](amazon_ecs/errors/list_tasks_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTasksErrorBody](amazon_ecs/errors/list_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def run_task(x_amz_target: XAmzTargetRunTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RunTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a new task using the specified task definition. On March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task definition revision is not specified, authorization will occur using the latest revision of a task definition. Amazon Elastic Inference (EI) is no longer available to customers. You can allow Amazon ECS to place tasks for you, or you can customize how Amazon ECS places tasks using placement constraints and placement strategies. For more information, see Scheduling Tasks in the Amazon Elastic Container Service Developer Guide. Alternatively, you can use StartTask to use your own scheduler or place tasks manually on specific container instances. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when creating or updating a service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Guide. The Amazon ECS API follows an eventual consistency model. This is because of the distributed nature of the system supporting the API. This means that the result of an API command you run that affects your Amazon ECS resources might not be immediately visible to all

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tasks.with_raw_response.run_task(XAmzTargetRunTask.AMAZON_EC2_CONTAINER_SERVICE_V20141113_RUN_TASK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RunTaskErrorBody
```

**Async**

```python
result = await async_client.tasks.with_raw_response.run_task(
    XAmzTargetRunTask.AMAZON_EC2_CONTAINER_SERVICE_V20141113_RUN_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RunTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRunTaskOrStr](amazon_ecs/models/enums/x_amz_target_run_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [RunTaskErrorBody](amazon_ecs/errors/run_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RunTaskErrorBody](amazon_ecs/errors/run_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_task(x_amz_target: XAmzTargetStartTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a new task from the specified task definition on the specified container instance or instances. On March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task definition revision is not specified, authorization will occur using the latest revision of a task definition. Amazon Elastic Inference (EI) is no longer available to customers. Alternatively, you can useRunTask to place tasks for you. For more information, see Scheduling Tasks in the Amazon Elastic Container Service Developer Guide. You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when creating or updating a service. For more information, see Amazon EBS volumes in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tasks.with_raw_response.start_task(
    XAmzTargetStartTask.AMAZON_EC2_CONTAINER_SERVICE_V20141113_START_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTaskErrorBody
```

**Async**

```python
result = await async_client.tasks.with_raw_response.start_task(
    XAmzTargetStartTask.AMAZON_EC2_CONTAINER_SERVICE_V20141113_START_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartTaskOrStr](amazon_ecs/models/enums/x_amz_target_start_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [StartTaskErrorBody](amazon_ecs/errors/start_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartTaskErrorBody](amazon_ecs/errors/start_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_task(x_amz_target: XAmzTargetStopTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a running task. Any tags associated with the task will be deleted. When you call StopTask on a task, the equivalent of docker stop is issued to the containers running in the task. This results in a stop signal value and a default 30-second timeout, after which the SIGKILL value is sent and the containers are forcibly stopped. This signal can be defined in your container image with the STOPSIGNAL instruction and will default to SIGTERM. If the container handles the SIGTERM value gracefully and exits within 30 seconds from receiving it, no SIGKILL value is sent. For Windows containers, POSIX signals do not work and runtime stops the container by sending a CTRL_SHUTDOWN_EVENT. For more information, see Unable to react to graceful shutdown of (Windows) container #25982 on GitHub. The default 30-second timeout can be configured on the Amazon ECS container agent with the ECS_CONTAINER_STOP_TIMEOUT variable. For more information, see Amazon ECS Container Agent Configuration in the Amazon Elastic Container Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tasks.with_raw_response.stop_task(XAmzTargetStopTask.AMAZON_EC2_CONTAINER_SERVICE_V20141113_STOP_TASK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopTaskErrorBody
```

**Async**

```python
result = await async_client.tasks.with_raw_response.stop_task(
    XAmzTargetStopTask.AMAZON_EC2_CONTAINER_SERVICE_V20141113_STOP_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopTaskOrStr](amazon_ecs/models/enums/x_amz_target_stop_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [StopTaskErrorBody](amazon_ecs/errors/stop_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopTaskErrorBody](amazon_ecs/errors/stop_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource4(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResource4ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags that are associated with that resource are deleted as well.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tasks.with_raw_response.tag_resource4(
    XAmzTargetTagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource4ErrorBody
```

**Async**

```python
result = await async_client.tasks.with_raw_response.tag_resource4(
    XAmzTargetTagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource4ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_ecs/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [TagResource4ErrorBody](amazon_ecs/errors/tag_resource4_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResource4ErrorBody](amazon_ecs/errors/tag_resource4_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource4(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResource4ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes specified tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tasks.with_raw_response.untag_resource4(
    XAmzTargetUntagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource4ErrorBody
```

**Async**

```python
result = await async_client.tasks.with_raw_response.untag_resource4(
    XAmzTargetUntagResource.AMAZON_EC2_CONTAINER_SERVICE_V20141113_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource4ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_ecs/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecs/core/results.py)&#91;None, [UntagResource4ErrorBody](amazon_ecs/errors/untag_resource4_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResource4ErrorBody](amazon_ecs/errors/untag_resource4_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_ecs/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

