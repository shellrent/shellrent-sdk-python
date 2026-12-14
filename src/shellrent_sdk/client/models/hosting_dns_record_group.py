from enum import StrEnum


class HostingDnsRecordGroup(StrEnum):
    MAIL = "mail"
    WEB = "web"

    def __str__(self) -> str:
        return str(self.value)
