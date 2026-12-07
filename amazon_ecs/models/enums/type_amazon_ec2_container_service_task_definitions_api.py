from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonEc2ContainerServiceTaskDefinitionsApi(str, Enum):
    """The type of resource to assign to a container."""

    GPU = "GPU"
    INFERENCE_ACCELERATOR = "InferenceAccelerator"
    NEURON_DEVICE = "NeuronDevice"

    __str__ = str.__str__


TypeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr: TypeAlias = Annotated[
    TypeAmazonEc2ContainerServiceTaskDefinitionsApi | str,
    open_enum_validator(TypeAmazonEc2ContainerServiceTaskDefinitionsApi),
]
