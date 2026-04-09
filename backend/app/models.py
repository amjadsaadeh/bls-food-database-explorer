from sqlalchemy import Column, Float, Integer, String
from sqlalchemy.orm import mapped_column

from .database import Base


class Food(Base):
    __tablename__ = "food"

    id = Column(Integer, primary_key=True, autoincrement=True)
    bls_code = Column(String(50), unique=True, nullable=False)
    name = Column(String(255), nullable=False, index=True)
    energy_in_kj_per_100g = Column(Float, nullable=False)
    energy_in_kcal_per_100g = Column(Float, nullable=False)
    water_in_g_per_100g = Column(Float, default=0.0)
    protein_in_g_per_100g = Column(Float, default=0.0)
    fat_in_g_per_100g = Column(Float, default=0.0)
    carbohydrate_in_g_per_100g = Column(Float, default=0.0)
    fibre_in_g_per_100g = Column(Float, default=0.0)
    iron_in_mg_per_100g = Column(Float, default=0.0)
    sugar_in_g_per_100g = Column(Float, default=0.0)
    omega3_in_g_per_100g = Column(Float, default=0.0)
    vitc_in_mg_per_100g = Column(Float, default=0.0)
    magnesium_in_mg_per_100g = Column(Float, default=0.0)
    zinc_in_mg_per_100g = Column(Float, default=0.0)
    vitb12_in_mug_per_100g = Column(Float, default=0.0)
    vita_in_mug_per_100g = Column(Float, default=0.0)
    calcium_in_mg_per_100g = Column(Float, default=0.0)
    vitd_in_mug_per_100g = Column(Float, default=0.0)
    vitb1_in_mg_per_100g = Column(Float, default=0.0)
    vitb2_in_mg_per_100g = Column(Float, default=0.0)
    vitb3_in_mg_per_100g = Column(Float, default=0.0)
    vitb5_in_mg_per_100g = Column(Float, default=0.0)
    vitb6_in_mug_per_100g = Column(Float, default=0.0)
    biotin_in_mug_per_100g = Column(Float, default=0.0)
    iodine_in_mug_per_100g = Column(Float, default=0.0)
    copper_in_mug_per_100g = Column(Float, default=0.0)
    manganese_in_mug_per_100g = Column(Float, default=0.0)
    molybdenum_in_mug_per_100g = Column(Float, default=0.0)
    data_source = Column(String(100), default="")
