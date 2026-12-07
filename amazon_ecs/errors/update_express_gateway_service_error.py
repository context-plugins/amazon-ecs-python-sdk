from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateExpressGatewayServiceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateExpressGatewayServiceError:
    def map(self, status_code: int, content: bytes) -> UpdateExpressGatewayServiceErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_express_gateway_service_error_mapper: Final[
    ErrorMapper[UpdateExpressGatewayServiceErrorBody]
] = _UpdateExpressGatewayServiceError()
