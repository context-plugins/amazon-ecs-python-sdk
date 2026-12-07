from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAccountSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAccountSettingsError:
    def map(self, status_code: int, content: bytes) -> ListAccountSettingsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_account_settings_error_mapper: Final[ErrorMapper[ListAccountSettingsErrorBody]] = _ListAccountSettingsError()
