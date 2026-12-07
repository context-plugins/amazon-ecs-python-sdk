from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .accelerator_count_request import AcceleratorCountRequest, AcceleratorCountRequestDict
from .accelerator_total_memory_mi_b_request import (
    AcceleratorTotalMemoryMiBRequest,
    AcceleratorTotalMemoryMiBRequestDict,
)
from .baseline_ebs_bandwidth_mbps_request import BaselineEbsBandwidthMbpsRequest, BaselineEbsBandwidthMbpsRequestDict
from .enums.accelerator_manufacturer import AcceleratorManufacturerOrStr
from .enums.accelerator_name import AcceleratorNameOrStr
from .enums.accelerator_type import AcceleratorTypeOrStr
from .enums.bare_metal import BareMetalOrStr
from .enums.burstable_performance import BurstablePerformanceOrStr
from .enums.cpu_manufacturer import CpuManufacturerOrStr
from .enums.instance_generation import InstanceGenerationOrStr
from .enums.local_storage import LocalStorageOrStr
from .enums.local_storage_type import LocalStorageTypeOrStr
from .memory_gi_b_per_v_cpu_request import MemoryGiBPerVCpuRequest, MemoryGiBPerVCpuRequestDict
from .memory_mi_b_request import MemoryMiBRequest, MemoryMiBRequestDict
from .network_bandwidth_gbps_request import NetworkBandwidthGbpsRequest, NetworkBandwidthGbpsRequestDict
from .network_interface_count_request import NetworkInterfaceCountRequest, NetworkInterfaceCountRequestDict
from .total_local_storage_gb_request import TotalLocalStorageGbRequest, TotalLocalStorageGbRequestDict
from .v_cpu_count_range_request import VCpuCountRangeRequest, VCpuCountRangeRequestDict


class InstanceRequirementsRequest(SdkBaseModel):
    v_cpu_count: VCpuCountRangeRequest = Field(alias="vCpuCount")
    memory_mi_b: MemoryMiBRequest = Field(alias="memoryMiB")
    cpu_manufacturers: Optional[list[CpuManufacturerOrStr]] = Field(default=UNSET, alias="cpuManufacturers")
    """The CPU manufacturers to include or exclude. You can specify intel, amd, or amazon-web-services to control which
    CPU types are used for your workloads."""

    memory_gi_b_per_v_cpu: Optional[MemoryGiBPerVCpuRequest] = Field(default=UNSET, alias="memoryGiBPerVCpu")
    excluded_instance_types: Optional[list[str]] = Field(default=UNSET, alias="excludedInstanceTypes")
    """The instance types to exclude from selection. Use this to prevent Amazon ECS from selecting specific instance
    types that may not be suitable for your workloads."""

    instance_generations: Optional[list[InstanceGenerationOrStr]] = Field(default=UNSET, alias="instanceGenerations")
    """The instance generations to include. You can specify current to use the latest generation instances, or previous
    to include previous generation instances for cost optimization."""

    spot_max_price_percentage_over_lowest_price: Optional[int] = Field(
        default=UNSET, alias="spotMaxPricePercentageOverLowestPrice"
    )
    """The maximum price for Spot instances as a percentage over the lowest priced On-Demand instance. This helps
    control Spot instance costs while maintaining access to capacity."""

    on_demand_max_price_percentage_over_lowest_price: Optional[int] = Field(
        default=UNSET, alias="onDemandMaxPricePercentageOverLowestPrice"
    )
    """The price protection threshold for On-Demand Instances, as a percentage higher than an identified On-Demand
    price. The identified On-Demand price is the price of the lowest priced current generation C, M, or R instance type
    with your specified attributes. If no current generation C, M, or R instance type matches your attributes, then the
    identified price is from either the lowest priced current generation instance types or, failing that, the lowest
    priced previous generation instance types that match your attributes. When Amazon ECS selects instance types with
    your attributes, we will exclude"""

    bare_metal: Optional[BareMetalOrStr] = Field(default=UNSET, alias="bareMetal")
    """Indicates whether to include bare metal instance types. Set to included to allow bare metal instances, excluded
    to exclude them, or required to use only bare metal instances."""

    burstable_performance: Optional[BurstablePerformanceOrStr] = Field(default=UNSET, alias="burstablePerformance")
    """Indicates whether to include burstable performance instance types (T2, T3, T3a, T4g). Set to included to allow
    burstable instances, excluded to exclude them, or required to use only burstable instances."""

    require_hibernate_support: Optional[bool] = Field(default=UNSET, alias="requireHibernateSupport")
    """Indicates whether the instance types must support hibernation. When set to true, only instance types that support
    hibernation are selected."""

    network_interface_count: Optional[NetworkInterfaceCountRequest] = Field(
        default=UNSET, alias="networkInterfaceCount"
    )
    local_storage: Optional[LocalStorageOrStr] = Field(default=UNSET, alias="localStorage")
    """Indicates whether to include instance types with local storage. Set to included to allow local storage, excluded
    to exclude it, or required to use only instances with local storage."""

    local_storage_types: Optional[list[LocalStorageTypeOrStr]] = Field(default=UNSET, alias="localStorageTypes")
    """The local storage types to include. You can specify hdd for hard disk drives, ssd for solid state drives, or
    both."""

    total_local_storage_gb: Optional[TotalLocalStorageGbRequest] = Field(default=UNSET, alias="totalLocalStorageGB")
    baseline_ebs_bandwidth_mbps: Optional[BaselineEbsBandwidthMbpsRequest] = Field(
        default=UNSET, alias="baselineEbsBandwidthMbps"
    )
    accelerator_types: Optional[list[AcceleratorTypeOrStr]] = Field(default=UNSET, alias="acceleratorTypes")
    """The accelerator types to include. You can specify gpu for graphics processing units, fpga for field programmable
    gate arrays, or inference for machine learning inference accelerators."""

    accelerator_count: Optional[AcceleratorCountRequest] = Field(default=UNSET, alias="acceleratorCount")
    accelerator_manufacturers: Optional[list[AcceleratorManufacturerOrStr]] = Field(
        default=UNSET, alias="acceleratorManufacturers"
    )
    """The accelerator manufacturers to include. You can specify nvidia, amd, amazon-web-services, or xilinx depending
    on your accelerator requirements."""

    accelerator_names: Optional[list[AcceleratorNameOrStr]] = Field(default=UNSET, alias="acceleratorNames")
    """The specific accelerator names to include. For example, you can specify a100, v100, k80, or other specific
    accelerator models."""

    accelerator_total_memory_mi_b: Optional[AcceleratorTotalMemoryMiBRequest] = Field(
        default=UNSET, alias="acceleratorTotalMemoryMiB"
    )
    network_bandwidth_gbps: Optional[NetworkBandwidthGbpsRequest] = Field(default=UNSET, alias="networkBandwidthGbps")
    allowed_instance_types: Optional[list[str]] = Field(default=UNSET, alias="allowedInstanceTypes")
    """The instance types to include in the selection. When specified, Amazon ECS only considers these instance types,
    subject to the other requirements specified."""

    max_spot_price_as_percentage_of_optimal_on_demand_price: Optional[int] = Field(
        default=UNSET, alias="maxSpotPriceAsPercentageOfOptimalOnDemandPrice"
    )
    """The maximum price for Spot instances as a percentage of the optimal On-Demand price. This provides more precise
    cost control for Spot instance selection."""


class InstanceRequirementsRequestDict(TypedDict):
    v_cpu_count: VCpuCountRangeRequestDict
    memory_mi_b: MemoryMiBRequestDict
    cpu_manufacturers: NotRequired[list[CpuManufacturerOrStr]]
    memory_gi_b_per_v_cpu: NotRequired[MemoryGiBPerVCpuRequestDict]
    excluded_instance_types: NotRequired[list[str]]
    instance_generations: NotRequired[list[InstanceGenerationOrStr]]
    spot_max_price_percentage_over_lowest_price: NotRequired[int]
    on_demand_max_price_percentage_over_lowest_price: NotRequired[int]
    bare_metal: NotRequired[BareMetalOrStr]
    burstable_performance: NotRequired[BurstablePerformanceOrStr]
    require_hibernate_support: NotRequired[bool]
    network_interface_count: NotRequired[NetworkInterfaceCountRequestDict]
    local_storage: NotRequired[LocalStorageOrStr]
    local_storage_types: NotRequired[list[LocalStorageTypeOrStr]]
    total_local_storage_gb: NotRequired[TotalLocalStorageGbRequestDict]
    baseline_ebs_bandwidth_mbps: NotRequired[BaselineEbsBandwidthMbpsRequestDict]
    accelerator_types: NotRequired[list[AcceleratorTypeOrStr]]
    accelerator_count: NotRequired[AcceleratorCountRequestDict]
    accelerator_manufacturers: NotRequired[list[AcceleratorManufacturerOrStr]]
    accelerator_names: NotRequired[list[AcceleratorNameOrStr]]
    accelerator_total_memory_mi_b: NotRequired[AcceleratorTotalMemoryMiBRequestDict]
    network_bandwidth_gbps: NotRequired[NetworkBandwidthGbpsRequestDict]
    allowed_instance_types: NotRequired[list[str]]
    max_spot_price_as_percentage_of_optimal_on_demand_price: NotRequired[int]
