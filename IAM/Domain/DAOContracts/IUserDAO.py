from abc import ABC, abstractmethod

class IUserDAO(ABC):
    @abstractmethod
    def GetAll(self, role=None):
        pass

    @abstractmethod
    def GetById(self, id: int):
        pass

    @abstractmethod
    def Create(self, u):
        pass

    @abstractmethod
    def Update(self, id: int, u):
        pass

    @abstractmethod
    def Delete(self, id: int):
        pass

    @abstractmethod
    def GetByUsername(self, username: str):
        pass
