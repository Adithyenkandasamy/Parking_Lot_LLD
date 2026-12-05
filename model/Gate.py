from abc import ABC, abstractmethod

class Gate(ABC):
    def __init__(self, gate_id):
        self.id = gate_id

    @abstractmethod
    def get_type(self):
        pass
