import os

import httpx
import pytest

CPU = "amd-ryzen-5-7600"
AM4 = "msi-b550-a-pro"
AM5 = "msi-b650-gaming-plus-wifi"


@pytest.mark.parametrize(
    ("params", "socket", "overall"),
    [
        ({}, "Insufficient verified data", "Insufficient verified data"),
        ({"cpu": CPU}, "Insufficient verified data", "Insufficient verified data"),
        ({"cpu": CPU, "board": AM4}, "Incompatible", "Incompatible"),
        ({"cpu": CPU, "board": AM5}, "Compatible", "Insufficient verified data"),
    ],
)
def test_verified_scope(params, socket, overall):
    result = httpx.get(
        os.environ["TEST_API_URL"] + "/api/builder/check",
        params=params,
        trust_env=False,
    )
    assert result.status_code == 200
    check = result.json()
    assert check["socket_status"] == socket
    assert check["overall_status"] == overall
    assert len(set(check["categories"])) == 15


@pytest.mark.parametrize(
    ("params", "code"),
    [
        ({"cpu": AM4}, 422),
        ({"board": CPU}, 422),
        ({"board": "missing"}, 404),
        ({"cpu": "x" * 81}, 422),
    ],
)
def test_bad_selection(params, code):
    assert (
        httpx.get(
            os.environ["TEST_API_URL"] + "/api/builder/check",
            params=params,
            trust_env=False,
        ).status_code
        == code
    )
