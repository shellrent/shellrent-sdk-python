from enum import StrEnum


class HostingDnsRecordSource(StrEnum):
    DKIM = "dkim"
    SERVER = "server"

    def __str__(self) -> str:
        return str(self.value)
