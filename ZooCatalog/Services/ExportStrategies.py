from abc import ABC, abstractmethod
from typing import List, Any
from Domain.Animal import Animal
import csv
import json
import xml.etree.ElementTree as ET
import io
import docx

class IExportStrategy(ABC):
    @abstractmethod
    def export(self, animals: List[Animal]) -> bytes:
        pass

class CsvExportStrategy(IExportStrategy):
    def export(self, animals: List[Animal]) -> bytes:
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(['ID', 'Species', 'Category', 'DietType', 'Habitat', 'AvgWeight', 'AvgAge'])
        for a in animals:
            writer.writerow([
                a.id.GetAnimalId(), a.GetSpecies(), a.GetCategory(), 
                a.dietType, a.habitat, a.avgWeight, a.avgAge
            ])
        return output.getvalue().encode('utf-8')

class JsonExportStrategy(IExportStrategy):
    def export(self, animals: List[Animal]) -> bytes:
        data = []
        for a in animals:
            data.append({
                'id': a.id.GetAnimalId(),
                'species': a.GetSpecies(),
                'category': a.GetCategory(),
                'dietType': a.dietType,
                'habitat': a.habitat,
                'avgWeight': a.avgWeight,
                'avgAge': a.avgAge
            })
        return json.dumps(data, indent=4).encode('utf-8')

class XmlExportStrategy(IExportStrategy):
    def export(self, animals: List[Animal]) -> bytes:
        root = ET.Element("Animals")
        for a in animals:
            animal_el = ET.SubElement(root, "Animal")
            ET.SubElement(animal_el, "ID").text = str(a.id.GetAnimalId())
            ET.SubElement(animal_el, "Species").text = a.GetSpecies()
            ET.SubElement(animal_el, "Category").text = a.GetCategory()
            ET.SubElement(animal_el, "DietType").text = a.dietType
            ET.SubElement(animal_el, "Habitat").text = a.habitat
            ET.SubElement(animal_el, "AvgWeight").text = str(a.avgWeight)
            ET.SubElement(animal_el, "AvgAge").text = str(a.avgAge)
        return ET.tostring(root, encoding='utf-8', xml_declaration=True)

class DocExportStrategy(IExportStrategy):
    def export(self, animals: List[Animal]) -> bytes:
        doc = docx.Document()
        doc.add_heading('Zoo Animals Catalog', 0)
        
        table = doc.add_table(rows=1, cols=5)
        table.style = 'Table Grid'
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = 'Species'
        hdr_cells[1].text = 'Category'
        hdr_cells[2].text = 'Diet'
        hdr_cells[3].text = 'Habitat'
        hdr_cells[4].text = 'Weight/Age'
        
        for a in animals:
            row_cells = table.add_row().cells
            row_cells[0].text = a.GetSpecies()
            row_cells[1].text = a.GetCategory()
            row_cells[2].text = a.dietType
            row_cells[3].text = a.habitat
            row_cells[4].text = f"{a.avgWeight}kg / {a.avgAge}y"
            
        output = io.BytesIO()
        doc.save(output)
        return output.getvalue()
