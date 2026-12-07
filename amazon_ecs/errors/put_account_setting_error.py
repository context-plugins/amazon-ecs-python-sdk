from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutAccountSettingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutAccountSettingError:
    def map(self, status_code: int, content: bytes) -> PutAccountSettingErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_account_setting_error_mapper: Final[ErrorMapper[PutAccountSettingErrorBody]] = _PutAccountSettingError()
