from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeGatewayResourcesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeGatewayResourcesError:
    def map(self, status_code: int, content: bytes) -> DescribeGatewayResourcesErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_gateway_resources_error_mapper: Final[
    ErrorMapper[DescribeGatewayResourcesErrorBody]
] = _DescribeGatewayResourcesError()
