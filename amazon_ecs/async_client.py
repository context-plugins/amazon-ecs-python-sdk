from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account_setting import AsyncAccountSetting
from .apis.amazon_ecs_amazon_elastic_container_service_ecs_api import AsyncAmazonEcsAmazonElasticContainerServiceEcsApi
from .apis.attribute_api import AsyncAttributeApi
from .apis.capacity_providers import AsyncCapacityProviders
from .apis.clusters import AsyncClusters
from .apis.container_instances import AsyncContainerInstances
from .apis.daemon import AsyncDaemon
from .apis.daemon_task_definition_api import AsyncDaemonTaskDefinitionApi
from .apis.express_gateway_service import AsyncExpressGatewayService
from .apis.gateway_api import AsyncGatewayApi
from .apis.operations import AsyncOperations
from .apis.service_deployment_api import AsyncServiceDeploymentApi
from .apis.task_definitions import AsyncTaskDefinitions
from .apis.task_set_api import AsyncTaskSetApi
from .apis.tasks import AsyncTasks
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEcsClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonEcsClient(BaseAmazonEcsClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonEcsClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_ECS_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def account_setting(self) -> AsyncAccountSetting:
        return AsyncAccountSetting(self._raw_client, self._server, self._auth)

    @cached_property
    def amazon_ecs_amazon_elastic_container_service_ecs_api(self) -> AsyncAmazonEcsAmazonElasticContainerServiceEcsApi:
        return AsyncAmazonEcsAmazonElasticContainerServiceEcsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def attribute_api(self) -> AsyncAttributeApi:
        return AsyncAttributeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_providers(self) -> AsyncCapacityProviders:
        return AsyncCapacityProviders(self._raw_client, self._server, self._auth)

    @cached_property
    def clusters(self) -> AsyncClusters:
        return AsyncClusters(self._raw_client, self._server, self._auth)

    @cached_property
    def container_instances(self) -> AsyncContainerInstances:
        return AsyncContainerInstances(self._raw_client, self._server, self._auth)

    @cached_property
    def daemon(self) -> AsyncDaemon:
        return AsyncDaemon(self._raw_client, self._server, self._auth)

    @cached_property
    def daemon_task_definition_api(self) -> AsyncDaemonTaskDefinitionApi:
        return AsyncDaemonTaskDefinitionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def express_gateway_service(self) -> AsyncExpressGatewayService:
        return AsyncExpressGatewayService(self._raw_client, self._server, self._auth)

    @cached_property
    def gateway_api(self) -> AsyncGatewayApi:
        return AsyncGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def service_deployment_api(self) -> AsyncServiceDeploymentApi:
        return AsyncServiceDeploymentApi(self._raw_client, self._server, self._auth)

    @cached_property
    def task_definitions(self) -> AsyncTaskDefinitions:
        return AsyncTaskDefinitions(self._raw_client, self._server, self._auth)

    @cached_property
    def task_set_api(self) -> AsyncTaskSetApi:
        return AsyncTaskSetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tasks(self) -> AsyncTasks:
        return AsyncTasks(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonEcsClient
