from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExecuteCommandLogConfiguration(SdkBaseModel):
    cloud_watch_log_group_name: Optional[str] = Field(default=UNSET, alias="cloudWatchLogGroupName")
    """The name of the CloudWatch log group to send logs to. The CloudWatch log group must already be created."""

    cloud_watch_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="cloudWatchEncryptionEnabled")
    """Determines whether to use encryption on the CloudWatch logs. If not specified, encryption will be off."""

    s3_bucket_name: Optional[str] = Field(default=UNSET, alias="s3BucketName")
    """The name of the S3 bucket to send logs to. The S3 bucket must already be created."""

    s3_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="s3EncryptionEnabled")
    """Determines whether to use encryption on the S3 logs. If not specified, encryption is not used."""

    s3_key_prefix: Optional[str] = Field(default=UNSET, alias="s3KeyPrefix")
    """An optional folder in the S3 bucket to place logs in."""


class ExecuteCommandLogConfigurationDict(TypedDict):
    cloud_watch_log_group_name: NotRequired[str]
    cloud_watch_encryption_enabled: NotRequired[bool]
    s3_bucket_name: NotRequired[str]
    s3_encryption_enabled: NotRequired[bool]
    s3_key_prefix: NotRequired[str]
