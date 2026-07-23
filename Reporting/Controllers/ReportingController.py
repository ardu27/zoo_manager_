from fastapi import APIRouter, Response
from Services.ReportingService import ReportingService
from Infrastructure.ChartAdapter import MatplotlibAdapter
from Domain.DTOs import StatsDTO

router = APIRouter(prefix="/report", tags=["Reporting"])

import httpx

async def fetch_real_data():
    async with httpx.AsyncClient() as client:
        # Preluăm animalele din serviciul de catalog
        # Observație: Putem folosi fie portul direct 9000, fie prin gateway 8000. Alegem portul direct.
        response = await client.get("http://127.0.0.1:9000/animals")
        animals = response.json()
        
    categories = {}
    diets = {}
    habitats = {}
    species_weights = {}

    for a in animals:
        cat = a.get("category", "Unknown")
        diet = a.get("dietType", "Unknown")
        hab = a.get("habitat", "Unknown")
        species = a.get("species", "Unknown")
        weight = a.get("avgWeight", 0)
        
        categories[cat] = categories.get(cat, 0) + 1
        diets[diet] = diets.get(diet, 0) + 1
        habitats[hab] = habitats.get(hab, 0) + 1
        species_weights[species] = weight

    return {
        "categories": categories,
        "species_weights": species_weights,
        "habitats": habitats,
        "diets": diets
    }

@router.get("/export-word")
async def get_manager_report():
    data = await fetch_real_data()
    # stats_dto only needs what it expects, but let's pass kwargs that match
    stats_data = {
        "categories": data["categories"],
        "species_weights": data["species_weights"],
        "habitats": data["habitats"]
    }
    stats_dto = StatsDTO(**stats_data)
    
    adapter = MatplotlibAdapter()
    service = ReportingService(adapter)
    
    report_content = service.generate_manager_report(stats_dto)
    
    return Response(
        content=report_content,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        headers={"Content-Disposition": "attachment; filename=manager_report.docx"}
    )

@router.get("/stats/by-category")
async def get_stats_by_category():
    data = await fetch_real_data()
    return [{"category": k, "count": v} for k, v in data["categories"].items()]

@router.get("/stats/by-diet")
async def get_stats_by_diet():
    data = await fetch_real_data()
    return [{"diet_type": k, "count": v} for k, v in data["diets"].items()]

@router.get("/stats/by-habitat")
async def get_stats_by_habitat():
    data = await fetch_real_data()
    return [{"habitat": k, "count": v} for k, v in data["habitats"].items()]
