from abc import ABC, abstractmethod


class LibraryEntity(ABC):
    @abstractmethod
    def show_info(self):
        pass
