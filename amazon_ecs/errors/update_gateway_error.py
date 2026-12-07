from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateGatewayErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateGatewayError:
    def map(self, status_code: int, content: bytes) -> UpdateGatewayErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_gateway_error_mapper: Final[ErrorMapper[UpdateGatewayErrorBody]] = _UpdateGatewayError()
