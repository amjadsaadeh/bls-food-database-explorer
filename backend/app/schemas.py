from pydantic import BaseModel


class FoodOut(BaseModel):
    id: int
    bls_code: str
    name: str
    energy_in_kj_per_100g: float
    energy_in_kcal_per_100g: float
    water_in_g_per_100g: float
    protein_in_g_per_100g: float
    fat_in_g_per_100g: float
    carbohydrate_in_g_per_100g: float
    fibre_in_g_per_100g: float
    iron_in_mg_per_100g: float
    sugar_in_g_per_100g: float
    omega3_in_g_per_100g: float
    vitc_in_mg_per_100g: float
    magnesium_in_mg_per_100g: float
    zinc_in_mg_per_100g: float
    vitb12_in_mug_per_100g: float
    vita_in_mug_per_100g: float
    calcium_in_mg_per_100g: float
    vitd_in_mug_per_100g: float
    vitb1_in_mg_per_100g: float
    vitb2_in_mg_per_100g: float
    vitb3_in_mg_per_100g: float
    vitb5_in_mg_per_100g: float
    vitb6_in_mug_per_100g: float
    biotin_in_mug_per_100g: float
    iodine_in_mug_per_100g: float
    copper_in_mug_per_100g: float
    manganese_in_mug_per_100g: float
    molybdenum_in_mug_per_100g: float
    data_source: str

    model_config = {"from_attributes": True}
