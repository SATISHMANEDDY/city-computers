from alembic import op

revision = "002_board_socket"
down_revision = "001_catalogue"


def upgrade():
    op.execute("""UPDATE products SET specifications = specifications || '{"Socket":"AM4"}'::jsonb
                  WHERE sku = 'msi-b550-a-pro'""")


def downgrade():
    op.execute(
        "UPDATE products SET specifications = specifications - 'Socket' WHERE sku = 'msi-b550-a-pro'"
    )
