from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_configuration import MetricConfiguration, MetricConfigurationDict


class MonitoringConfiguration(SdkBaseModel):
    metric_configurations: Optional[list[MetricConfiguration]] = Field(default=UNSET, alias="metricConfigurations")
    """The list of metric configurations for the service monitoring."""


class MonitoringConfigurationDict(TypedDict):
    metric_configurations: NotRequired[list[MetricConfigurationDict]]
