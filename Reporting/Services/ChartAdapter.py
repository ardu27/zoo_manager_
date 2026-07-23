import matplotlib.pyplot as plt
import io
from abc import ABC, abstractmethod

class IChartAdapter(ABC):
    @abstractmethod
    def generate_pie_chart(self, labels, values, title: str) -> bytes:
        pass

    @abstractmethod
    def generate_bar_chart(self, labels, values, title: str) -> bytes:
        pass

class MatplotlibAdapter(IChartAdapter):
    def generate_pie_chart(self, labels, values, title: str) -> bytes:
        plt.figure(figsize=(6, 4))
        plt.pie(values, labels=labels, autopct='%1.1f%%')
        plt.title(title)
        
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        plt.close()
        return buf.getvalue()

    def generate_bar_chart(self, labels, values, title: str) -> bytes:
        plt.figure(figsize=(8, 5))
        plt.bar(labels, values, color='skyblue')
        plt.title(title)
        plt.xticks(rotation=45)
        
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        plt.close()
        return buf.getvalue()
