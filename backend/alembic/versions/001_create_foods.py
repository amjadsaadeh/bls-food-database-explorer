"""create foods table

Revision ID: 001
Revises:
Create Date: 2026-04-09

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "food",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("bls_code", sa.String(length=50), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("energy_in_kj_per_100g", sa.Float(), nullable=False),
        sa.Column("energy_in_kcal_per_100g", sa.Float(), nullable=False),
        sa.Column("water_in_g_per_100g", sa.Float(), nullable=True),
        sa.Column("protein_in_g_per_100g", sa.Float(), nullable=True),
        sa.Column("fat_in_g_per_100g", sa.Float(), nullable=True),
        sa.Column("carbohydrate_in_g_per_100g", sa.Float(), nullable=True),
        sa.Column("fibre_in_g_per_100g", sa.Float(), nullable=True),
        sa.Column("iron_in_mg_per_100g", sa.Float(), nullable=True),
        sa.Column("sugar_in_g_per_100g", sa.Float(), nullable=True),
        sa.Column("omega3_in_g_per_100g", sa.Float(), nullable=True),
        sa.Column("vitc_in_mg_per_100g", sa.Float(), nullable=True),
        sa.Column("magnesium_in_mg_per_100g", sa.Float(), nullable=True),
        sa.Column("zinc_in_mg_per_100g", sa.Float(), nullable=True),
        sa.Column("vitb12_in_mug_per_100g", sa.Float(), nullable=True),
        sa.Column("vita_in_mug_per_100g", sa.Float(), nullable=True),
        sa.Column("calcium_in_mg_per_100g", sa.Float(), nullable=True),
        sa.Column("vitd_in_mug_per_100g", sa.Float(), nullable=True),
        sa.Column("vitb1_in_mg_per_100g", sa.Float(), nullable=True),
        sa.Column("vitb2_in_mg_per_100g", sa.Float(), nullable=True),
        sa.Column("vitb3_in_mg_per_100g", sa.Float(), nullable=True),
        sa.Column("vitb5_in_mg_per_100g", sa.Float(), nullable=True),
        sa.Column("vitb6_in_mug_per_100g", sa.Float(), nullable=True),
        sa.Column("biotin_in_mug_per_100g", sa.Float(), nullable=True),
        sa.Column("iodine_in_mug_per_100g", sa.Float(), nullable=True),
        sa.Column("copper_in_mug_per_100g", sa.Float(), nullable=True),
        sa.Column("manganese_in_mug_per_100g", sa.Float(), nullable=True),
        sa.Column("molybdenum_in_mug_per_100g", sa.Float(), nullable=True),
        sa.Column("data_source", sa.String(length=100), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("bls_code"),
    )
    op.create_index(op.f("ix_food_name"), "food", ["name"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_food_name"), table_name="food")
    op.drop_table("food")
