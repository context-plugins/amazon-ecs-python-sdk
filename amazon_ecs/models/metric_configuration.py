from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MetricConfiguration(SdkBaseModel):
    metric_names: list[str] = Field(alias="metricNames")
    """The list of metric names to configure. The supported metric names are CPUUtilization and MemoryUtilization."""

    resolution_seconds: int = Field(alias="resolutionSeconds")
    """The resolution, in seconds, at which to collect the metrics. The valid values are 20 and 60."""


class MetricConfigurationDict(TypedDict):
    metric_names: list[str]
    resolution_seconds: int
