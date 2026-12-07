from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityProviderStrategyItem(SdkBaseModel):
    capacity_provider: str = Field(alias="capacityProvider")
    """The short name of the capacity provider."""

    weight: Optional[int] = UNSET
    """The weight value designates the relative percentage of the total number of tasks launched that should use the
    specified capacity provider. The weight value is taken into consideration after the base value, if defined, is
    satisfied. If no weight value is specified, the default value of 0 is used. When multiple capacity providers are
    specified within a capacity provider strategy, at least one of the capacity providers must have a weight value
    greater than zero and any capacity providers with a weight of 0 can't be used to place tasks. If you specify
    multiple capacity providers in a strategy that"""

    base: Optional[int] = UNSET
    """The base value designates how many tasks, at a minimum, to run on the specified capacity provider for each
    service. Only one capacity provider in a capacity provider strategy can have a base defined. If no value is
    specified, the default value of 0 is used. Base value characteristics: Only one capacity provider in a strategy can
    have a base defined The default value is 0 if not specified The valid range is 0 to 100,000 Base requirements are
    satisfied first before weight distribution"""


class CapacityProviderStrategyItemDict(TypedDict):
    capacity_provider: str
    weight: NotRequired[int]
    base: NotRequired[int]
