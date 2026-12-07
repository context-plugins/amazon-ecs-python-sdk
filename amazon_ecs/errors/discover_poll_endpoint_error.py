from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DiscoverPollEndpointErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DiscoverPollEndpointError:
    def map(self, status_code: int, content: bytes) -> DiscoverPollEndpointErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


discover_poll_endpoint_error_mapper: Final[ErrorMapper[DiscoverPollEndpointErrorBody]] = _DiscoverPollEndpointError()
