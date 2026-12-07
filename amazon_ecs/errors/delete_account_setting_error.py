from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAccountSettingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAccountSettingError:
    def map(self, status_code: int, content: bytes) -> DeleteAccountSettingErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_account_setting_error_mapper: Final[ErrorMapper[DeleteAccountSettingErrorBody]] = _DeleteAccountSettingError()
