from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateClusterSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateClusterSettingsError:
    def map(self, status_code: int, content: bytes) -> UpdateClusterSettingsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_cluster_settings_error_mapper: Final[ErrorMapper[UpdateClusterSettingsErrorBody]] = _UpdateClusterSettingsError()
