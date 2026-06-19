from abc import ABC, abstractmethod


class Document(ABC):

    @abstractmethod
    def generate(self):
        pass