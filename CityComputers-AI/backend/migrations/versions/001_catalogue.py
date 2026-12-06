from datetime import date

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects.postgresql import JSONB

revision = "001_catalogue"
down_revision = None


def upgrade():
    products = op.create_table(
        "products",
        sa.Column("sku", sa.String(80), primary_key=True),
        sa.Column("name", sa.String(160), nullable=False),
        sa.Column("category", sa.String(48), nullable=False),
        sa.Column("source", sa.String(512), nullable=False),
        sa.Column("reviewed", sa.Date, nullable=False),
        sa.Column("specifications", JSONB, nullable=False),
    )
    op.create_index("ix_products_category", "products", ["category"])
    op.bulk_insert(
        products,
        [
            {
                "sku": "amd-ryzen-5-7600",
                "name": "AMD Ryzen 5 7600",
                "category": "Processor",
                "source": "https://www.amd.com/en/products/processors/desktops/ryzen/7000-series/amd-ryzen-5-7600.html",
                "reviewed": date(2026, 12, 3),
                "specifications": {
                    "Socket": "AM5",
                    "Cores": 6,
                    "Threads": 12,
                    "Default TDP": "65 W",
                },
            },
            {
                "sku": "msi-b650-gaming-plus-wifi",
                "name": "MSI B650 GAMING PLUS WIFI",
                "category": "Motherboard",
                "source": "https://www.msi.com/Motherboard/B650-GAMING-PLUS-WIFI/Specification",
                "reviewed": date(2026, 12, 3),
                "specifications": {
                    "Socket": "AM5",
                    "Memory": "DDR5",
                    "Memory slots": 4,
                },
            },
            {
                "sku": "msi-b550-a-pro",
                "name": "MSI B550-A PRO",
                "category": "Motherboard",
                "source": "https://in.msi.com/Motherboard/B550-A-PRO/Specification",
                "reviewed": date(2026, 12, 3),
                "specifications": {"Chipset": "AMD B550", "Memory": "DDR4"},
            },
        ],
    )


def downgrade():
    op.drop_table("products")
