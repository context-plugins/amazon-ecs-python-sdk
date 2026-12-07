from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_firelens_configuration import TypeFirelensConfigurationOrStr


class FirelensConfigurationAmazonEc2ContainerServiceTaskDefinitionsApi(SdkBaseModel):
    type_: TypeFirelensConfigurationOrStr = Field(alias="type")
    """The log router to use. The valid values are fluentd or fluentbit."""

    options: Optional[dict[str, str]] = UNSET
    """The options to use when configuring the log router. This field is optional and can be used to specify a custom
    configuration file or to add additional metadata, such as the task, task definition, cluster, and container instance
    details to the log event. If specified, the syntax to use is
    "options":{"enable-ecs-log-metadata":"true|false","config-file-type:"s3|file","config-file-value":"arn:aws:s3:::mybucket/fluent.conf|filepath"}.
    For more information, see Creating a task definition that uses a FireLens configuration in the Amazon Elastic
    Container Service Developer Guide. Tasks hosted on Farga"""


class FirelensConfigurationAmazonEc2ContainerServiceTaskDefinitionsApiDict(TypedDict):
    type_: TypeFirelensConfigurationOrStr
    options: NotRequired[dict[str, str]]
