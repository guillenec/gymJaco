from abc import ABC, abstractmethod

class ControllerInterface(ABC):
    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def create(self, data):
        pass

    @abstractmethod
    def show(self, user_id):
        pass

    @abstractmethod
    def update(self, user_id, data):
        pass

    @abstractmethod
    def destroy(self, user_id):
        pass


