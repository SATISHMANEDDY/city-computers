import asyncio

import httpx
from sqlalchemy.exc import OperationalError

from backend.database import session
from backend.main import app


def test_outage_hides_internal_details():
    def unavailable():
        raise OperationalError("private-internal-query", {}, Exception("internal"))

    async def run():
        async with httpx.AsyncClient(
            transport=httpx.ASGITransport(app=app), base_url="http://test"
        ) as client:
            return await client.get("/api/products")

    app.dependency_overrides[session] = unavailable
    try:
        response = asyncio.run(run())
        assert response.status_code == 503
        assert response.json() == {"detail": "Catalogue temporarily unavailable"}
    finally:
        del app.dependency_overrides[session]
