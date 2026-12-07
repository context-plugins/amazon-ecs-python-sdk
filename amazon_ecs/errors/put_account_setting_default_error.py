from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutAccountSettingDefaultErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutAccountSettingDefaultError:
    def map(self, status_code: int, content: bytes) -> PutAccountSettingDefaultErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_account_setting_default_error_mapper: Final[
    ErrorMapper[PutAccountSettingDefaultErrorBody]
] = _PutAccountSettingDefaultError()
