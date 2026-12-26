from abc import ABC, abstractmethod


class GeneralStorage(ABC):
    @abstractmethod
    def contains(self, r) -> bool:
        pass

    @abstractmethod
    def save(self, r) -> None:
        pass

    @abstractmethod
    def size(self) -> int:
        pass
