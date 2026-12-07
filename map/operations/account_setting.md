<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccountSetting — operations

Accessor: `client.account_setting` · Source: `amazon_ecs/apis/account_setting.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.account_setting.delete_account_setting

- **Route**: `POST /#DeleteAccountSetting`
- **Auth**: `sigv4`
- **Signature**: `def delete_account_setting(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccountSettingErrorBody]`
- **Error**: `DeleteAccountSettingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_ecs/models/enums/x_amz_target.py` |
| `DeleteAccountSettingErrorBody` | `amazon_ecs/errors/delete_account_setting_error.py` |

### client.account_setting.list_account_settings

- **Route**: `POST /#ListAccountSettings`
- **Auth**: `sigv4`
- **Signature**: `def list_account_settings(x_amz_target: XAmzTargetListAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccountSettingsErrorBody]`
- **Error**: `ListAccountSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAccountSettingsOrStr` | `amazon_ecs/models/enums/x_amz_target_list_account_settings.py` |
| `ListAccountSettingsErrorBody` | `amazon_ecs/errors/list_account_settings_error.py` |

### client.account_setting.put_account_setting

- **Route**: `POST /#PutAccountSetting`
- **Auth**: `sigv4`
- **Signature**: `def put_account_setting(x_amz_target: XAmzTargetPutAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAccountSettingErrorBody]`
- **Error**: `PutAccountSettingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutAccountSettingOrStr` | `amazon_ecs/models/enums/x_amz_target_put_account_setting.py` |
| `PutAccountSettingErrorBody` | `amazon_ecs/errors/put_account_setting_error.py` |

