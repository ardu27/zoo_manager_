from fastapi import APIRouter, Request, Response
import httpx

router = APIRouter()

MICROSERVICES = {
    "catalog": "http://127.0.0.1:9000",
    "iam": "http://127.0.0.1:8002",
    "notifications": "http://127.0.0.1:8001",
    "reporting": "http://127.0.0.1:8003"
}

@router.api_route("/{service}/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def gateway_proxy(service: str, path: str, request: Request):
    if service not in MICROSERVICES:
        return Response(status_code=404, content="Service not found")
        
    url = f"{MICROSERVICES[service]}/{path}"
    if request.query_params:
        url += f"?{request.query_params}"
    
    headers = dict(request.headers)
    headers.pop("host", None)
    
    async with httpx.AsyncClient() as client:
        req = client.build_request(
            method=request.method,
            url=url,
            headers=headers,
            content=await request.body()
        )
        response = await client.send(req)
        
        # Filter out some problematic headers like content-encoding or content-length if needed
        # but returning directly is usually fine.
        return Response(
            content=response.content,
            status_code=response.status_code,
            headers=dict(response.headers)
        )
