from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.delete_account_setting_error import DeleteAccountSettingErrorBody, delete_account_setting_error_mapper
from ..errors.list_account_settings_error import ListAccountSettingsErrorBody, list_account_settings_error_mapper
from ..errors.put_account_setting_error import PutAccountSettingErrorBody, put_account_setting_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_list_account_settings import XAmzTargetListAccountSettingsOrStr
from ..models.enums.x_amz_target_put_account_setting import XAmzTargetPutAccountSettingOrStr
from ..server.server import Server


class AccountSetting:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountSettingWithRawResponse(client, server, auth)

    def delete_account_setting(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disables an account setting for a specified user, role, or the root user for an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_account_setting(x_amz_target, request_options=request_options))

    def list_account_settings(
        self, x_amz_target: XAmzTargetListAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the account settings for a specified principal.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_account_settings(x_amz_target, request_options=request_options))

    def put_account_setting(
        self, x_amz_target: XAmzTargetPutAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies an account setting. Account settings are set on a per-Region basis. If you change the root user
        account setting, the default settings are reset for users and roles that do not have specified individual
        account settings. For more information, see Account Settings in the Amazon Elastic Container Service Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_account_setting(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AccountSettingWithRawResponse:
        return self._with_raw_response


class AsyncAccountSetting:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountSettingWithRawResponse(client, server, auth)

    async def delete_account_setting(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Disables an account setting for a specified user, role, or the root user for an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_account_setting(x_amz_target, request_options=request_options)
        )

    async def list_account_settings(
        self,
        x_amz_target: XAmzTargetListAccountSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the account settings for a specified principal.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_account_settings(x_amz_target, request_options=request_options)
        )

    async def put_account_setting(
        self,
        x_amz_target: XAmzTargetPutAccountSettingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an account setting. Account settings are set on a per-Region basis. If you change the root user
        account setting, the default settings are reset for users and roles that do not have specified individual
        account settings. For more information, see Account Settings in the Amazon Elastic Container Service Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException; InvalidParameterException ServerException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.put_account_setting(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAccountSettingWithRawResponse:
        return self._with_raw_response


class AccountSettingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_account_setting(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAccountSettingErrorBody]:
        """Disables an account setting for a specified user, role, or the root user for an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAccountSetting"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_account_setting_error_mapper,
            request_options=request_options,
        )

    def list_account_settings(
        self, x_amz_target: XAmzTargetListAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAccountSettingsErrorBody]:
        """Lists the account settings for a specified principal.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountSettings"),
            headers=[
                param[XAmzTargetListAccountSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_account_settings_error_mapper,
            request_options=request_options,
        )

    def put_account_setting(
        self, x_amz_target: XAmzTargetPutAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutAccountSettingErrorBody]:
        """Modifies an account setting. Account settings are set on a per-Region basis. If you change the root user
        account setting, the default settings are reset for users and roles that do not have specified individual
        account settings. For more information, see Account Settings in the Amazon Elastic Container Service Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAccountSetting"),
            headers=[
                param[XAmzTargetPutAccountSettingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_account_setting_error_mapper,
            request_options=request_options,
        )


class AsyncAccountSettingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_account_setting(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAccountSettingErrorBody]:
        """Disables an account setting for a specified user, role, or the root user for an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAccountSetting"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_account_setting_error_mapper,
            request_options=request_options,
        )

    async def list_account_settings(
        self,
        x_amz_target: XAmzTargetListAccountSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountSettingsErrorBody]:
        """Lists the account settings for a specified principal.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountSettings"),
            headers=[
                param[XAmzTargetListAccountSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_account_settings_error_mapper,
            request_options=request_options,
        )

    async def put_account_setting(
        self,
        x_amz_target: XAmzTargetPutAccountSettingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutAccountSettingErrorBody]:
        """Modifies an account setting. Account settings are set on a per-Region basis. If you change the root user
        account setting, the default settings are reset for users and roles that do not have specified individual
        account settings. For more information, see Account Settings in the Amazon Elastic Container Service Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAccountSetting"),
            headers=[
                param[XAmzTargetPutAccountSettingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_account_setting_error_mapper,
            request_options=request_options,
        )
