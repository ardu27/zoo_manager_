from abc import ABC, abstractmethod

class IChartAdapter(ABC):
    @abstractmethod
    def generate_pie_chart(self, labels, values, title: str) -> bytes:
        pass

    @abstractmethod
    def generate_bar_chart(self, labels, values, title: str) -> bytes:
        pass
