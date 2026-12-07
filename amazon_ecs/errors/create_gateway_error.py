from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateGatewayErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateGatewayError:
    def map(self, status_code: int, content: bytes) -> CreateGatewayErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_gateway_error_mapper: Final[ErrorMapper[CreateGatewayErrorBody]] = _CreateGatewayError()
