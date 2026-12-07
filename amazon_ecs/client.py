from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account_setting import AccountSetting
from .apis.amazon_ecs_amazon_elastic_container_service_ecs_api import AmazonEcsAmazonElasticContainerServiceEcsApi
from .apis.attribute_api import AttributeApi
from .apis.capacity_providers import CapacityProviders
from .apis.clusters import Clusters
from .apis.container_instances import ContainerInstances
from .apis.daemon import Daemon
from .apis.daemon_task_definition_api import DaemonTaskDefinitionApi
from .apis.express_gateway_service import ExpressGatewayService
from .apis.gateway_api import GatewayApi
from .apis.operations import Operations
from .apis.service_deployment_api import ServiceDeploymentApi
from .apis.task_definitions import TaskDefinitions
from .apis.task_set_api import TaskSetApi
from .apis.tasks import Tasks
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEcsClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonEcsClient(BaseAmazonEcsClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def account_setting(self) -> AccountSetting:
        return AccountSetting(self._raw_client, self._server, self._auth)

    @cached_property
    def amazon_ecs_amazon_elastic_container_service_ecs_api(self) -> AmazonEcsAmazonElasticContainerServiceEcsApi:
        return AmazonEcsAmazonElasticContainerServiceEcsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def attribute_api(self) -> AttributeApi:
        return AttributeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_providers(self) -> CapacityProviders:
        return CapacityProviders(self._raw_client, self._server, self._auth)

    @cached_property
    def clusters(self) -> Clusters:
        return Clusters(self._raw_client, self._server, self._auth)

    @cached_property
    def container_instances(self) -> ContainerInstances:
        return ContainerInstances(self._raw_client, self._server, self._auth)

    @cached_property
    def daemon(self) -> Daemon:
        return Daemon(self._raw_client, self._server, self._auth)

    @cached_property
    def daemon_task_definition_api(self) -> DaemonTaskDefinitionApi:
        return DaemonTaskDefinitionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def express_gateway_service(self) -> ExpressGatewayService:
        return ExpressGatewayService(self._raw_client, self._server, self._auth)

    @cached_property
    def gateway_api(self) -> GatewayApi:
        return GatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def service_deployment_api(self) -> ServiceDeploymentApi:
        return ServiceDeploymentApi(self._raw_client, self._server, self._auth)

    @cached_property
    def task_definitions(self) -> TaskDefinitions:
        return TaskDefinitions(self._raw_client, self._server, self._auth)

    @cached_property
    def task_set_api(self) -> TaskSetApi:
        return TaskSetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tasks(self) -> Tasks:
        return Tasks(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonEcsClient
