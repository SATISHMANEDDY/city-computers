from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session

from .database import session
from .models import Product

router = APIRouter(prefix="/api/builder")
CATEGORIES = (
    "Processor",
    "CPU Cooler",
    "Motherboard",
    "Memory",
    "M.2 SSD",
    "SATA SSD",
    "Internal HDD",
    "Graphics Card",
    "Power Supply",
    "Cabinet",
    "Monitor",
    "Keyboard",
    "Mouse",
    "Mouse Pad",
    "Headset",
)
Sku = Annotated[str, Query(max_length=80)]


class BuildCheck(BaseModel):
    categories: tuple[str, ...]
    socket_status: Literal["Compatible", "Incompatible", "Insufficient verified data"]
    overall_status: Literal["Incompatible", "Insufficient verified data"]
    explanation: str


def check_sockets(cpu: Product | None, board: Product | None) -> BuildCheck:
    result = BuildCheck(
        categories=CATEGORIES,
        socket_status="Insufficient verified data",
        overall_status="Insufficient verified data",
        explanation="Select a processor and motherboard with verified socket information.",
    )
    cpu_socket = cpu.specifications.get("Socket") if cpu else None
    board_socket = board.specifications.get("Socket") if board else None
    if cpu_socket and board_socket:
        if cpu_socket != board_socket:
            result.socket_status = result.overall_status = "Incompatible"
            result.explanation = f"The processor uses {cpu_socket}. The motherboard accepts {board_socket}."
        else:
            result.socket_status = "Compatible"
            result.explanation = f"Both use {cpu_socket}. BIOS support, memory, power, clearance and remaining parts still need verification."
    return result


@router.get("/check")
def check(
    db: Annotated[Session, Depends(session)], cpu: Sku = "", board: Sku = ""
) -> BuildCheck:
    parts = []
    for sku, category in [(cpu, "Processor"), (board, "Motherboard")]:
        part = db.get(Product, sku) if sku else None
        if sku and part is None:
            raise HTTPException(404, "Selected component not found")
        if part and part.category != category:
            raise HTTPException(422, f"Expected a {category} for this selection")
        parts.append(part)
    return check_sockets(*parts)
