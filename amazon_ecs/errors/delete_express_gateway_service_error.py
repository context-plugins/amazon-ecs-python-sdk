from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteExpressGatewayServiceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteExpressGatewayServiceError:
    def map(self, status_code: int, content: bytes) -> DeleteExpressGatewayServiceErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_express_gateway_service_error_mapper: Final[
    ErrorMapper[DeleteExpressGatewayServiceErrorBody]
] = _DeleteExpressGatewayServiceError()
