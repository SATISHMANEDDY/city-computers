import httpx
import pytest


@pytest.fixture
def api():
    import os

    with httpx.Client(base_url=os.environ["TEST_API_URL"], trust_env=False) as client:
        yield client


def test_manufacturer_record(api):
    r = api.get("/api/products/amd-ryzen-5-7600")
    assert r.status_code == 200
    assert r.json()["specifications"]["Cores"] == 6
    assert r.json()["source"].startswith("https://www.amd.com/")
    assert "price" not in r.json()


def test_filter_and_pagination(api):
    response = api.get("/api/products", params={"q": "msi", "category": "Motherboard"})
    rows = response.json()
    assert [x["sku"] for x in rows] == ["msi-b550-a-pro", "msi-b650-gaming-plus-wifi"]
    assert (
        api.get("/api/products", params={"q": "msi", "limit": 1, "offset": 1}).json()
        == rows[1:]
    )


@pytest.mark.parametrize(
    "params", [{"q": "%"}, {"q": "_"}, {"q": "' OR 1=1 --"}, {"category": "Unknown"}]
)
def test_literal_search(api, params):
    assert api.get("/api/products", params=params).json() == []


@pytest.mark.parametrize(
    "params",
    [{"q": "a" * 101}, {"offset": -1}, {"limit": 0}, {"limit": 101}, {"limit": "abc"}],
)
def test_invalid_query(api, params):
    assert api.get("/api/products", params=params).status_code == 422


def test_no_public_write(api):
    assert api.post("/api/products", json={"name": "Injected"}).status_code == 405


def test_unknown_product(api):
    assert api.get("/api/products/absent").status_code == 404
