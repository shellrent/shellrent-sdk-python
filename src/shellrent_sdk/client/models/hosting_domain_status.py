from enum import StrEnum


class HostingDomainStatus(StrEnum):
    AVAILABLE = "AVAILABLE"
    DISMISSED = "DISMISSED"
    MANAGED_BY_OTHERS = "MANAGED_BY_OTHERS"
    MANAGED_BY_PERSON = "MANAGED_BY_PERSON"
    PROHIBITED = "PROHIBITED"
    REGISTERED_ELSEWHERE = "REGISTERED_ELSEWHERE"
    TLD_NOT_TRANSFERABLE = "TLD_NOT_TRANSFERABLE"

    def __str__(self) -> str:
        return str(self.value)
