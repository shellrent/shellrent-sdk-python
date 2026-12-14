from enum import StrEnum


class HostingDomainChoiceStrategy(StrEnum):
    A = "A"
    R = "R"
    T = "T"

    def __str__(self) -> str:
        return str(self.value)
