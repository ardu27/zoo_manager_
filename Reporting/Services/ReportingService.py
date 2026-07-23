import docx
import io
from Domain.DAOContracts.IChartAdapter import IChartAdapter
from Domain.DTOs import StatsDTO

class ReportingService:
    def __init__(self, chart_adapter: IChartAdapter):
        self.chart_adapter = chart_adapter

    def generate_manager_report(self, stats_data: StatsDTO) -> bytes:
        doc = docx.Document()
        doc.add_heading('Zoo Statistics Report', 0)
        doc.add_paragraph('This report contains statistics about the animals in the zoo.')

        # Stat 1: Distribution by Category (Pie Chart)
        doc.add_heading('1. Distribution by Category', level=1)
        categories = list(stats_data.categories.keys())
        counts = list(stats_data.categories.values())
        chart_img = self.chart_adapter.generate_pie_chart(categories, counts, "Animals by Category")
        doc.add_picture(io.BytesIO(chart_img), width=docx.shared.Inches(5))

        # Stat 2: Average Weight by Species (Bar Chart)
        doc.add_heading('2. Average Weight by Species', level=1)
        species = list(stats_data.species_weights.keys())
        weights = list(stats_data.species_weights.values())
        chart_img = self.chart_adapter.generate_bar_chart(species, weights, "Avg Weight (kg)")
        doc.add_picture(io.BytesIO(chart_img), width=docx.shared.Inches(5))

        # Stat 3: Distribution by Habitat
        doc.add_heading('3. Animals per Habitat', level=1)
        habitats = list(stats_data.habitats.keys())
        h_counts = list(stats_data.habitats.values())
        chart_img = self.chart_adapter.generate_pie_chart(habitats, h_counts, "Animals by Habitat")
        doc.add_picture(io.BytesIO(chart_img), width=docx.shared.Inches(5))

        buf = io.BytesIO()
        doc.save(buf)
        return buf.getvalue()
