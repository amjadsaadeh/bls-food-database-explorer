import { useEffect, useState } from "react";

interface Food {
  id: number;
  bls_code: string;
  name: string;
  energy_in_kj_per_100g: number;
  energy_in_kcal_per_100g: number;
  water_in_g_per_100g: number;
  protein_in_g_per_100g: number;
  fat_in_g_per_100g: number;
  carbohydrate_in_g_per_100g: number;
  fibre_in_g_per_100g: number;
  iron_in_mg_per_100g: number;
  sugar_in_g_per_100g: number;
  omega3_in_g_per_100g: number;
  vitc_in_mg_per_100g: number;
  magnesium_in_mg_per_100g: number;
  zinc_in_mg_per_100g: number;
  vitb12_in_mug_per_100g: number;
  vita_in_mug_per_100g: number;
  calcium_in_mg_per_100g: number;
  vitd_in_mug_per_100g: number;
  vitb1_in_mg_per_100g: number;
  vitb2_in_mg_per_100g: number;
  vitb3_in_mg_per_100g: number;
  vitb5_in_mg_per_100g: number;
  vitb6_in_mug_per_100g: number;
  biotin_in_mug_per_100g: number;
  iodine_in_mug_per_100g: number;
  copper_in_mug_per_100g: number;
  manganese_in_mug_per_100g: number;
  molybdenum_in_mug_per_100g: number;
  data_source: string;
}

const COLUMNS: { key: keyof Food; label: string }[] = [
  { key: "name", label: "Name" },
  { key: "bls_code", label: "BLS Code" },
  { key: "energy_in_kj_per_100g", label: "Energy (kJ)" },
  { key: "energy_in_kcal_per_100g", label: "Energy (kcal)" },
  { key: "water_in_g_per_100g", label: "Water (g)" },
  { key: "protein_in_g_per_100g", label: "Protein (g)" },
  { key: "fat_in_g_per_100g", label: "Fat (g)" },
  { key: "carbohydrate_in_g_per_100g", label: "Carbs (g)" },
  { key: "fibre_in_g_per_100g", label: "Fibre (g)" },
  { key: "sugar_in_g_per_100g", label: "Sugar (g)" },
  { key: "iron_in_mg_per_100g", label: "Iron (mg)" },
  { key: "omega3_in_g_per_100g", label: "Omega-3 (g)" },
  { key: "vitc_in_mg_per_100g", label: "Vit C (mg)" },
  { key: "magnesium_in_mg_per_100g", label: "Magnesium (mg)" },
  { key: "zinc_in_mg_per_100g", label: "Zinc (mg)" },
  { key: "vitb12_in_mug_per_100g", label: "Vit B12 (µg)" },
  { key: "vita_in_mug_per_100g", label: "Vit A (µg)" },
  { key: "calcium_in_mg_per_100g", label: "Calcium (mg)" },
  { key: "vitd_in_mug_per_100g", label: "Vit D (µg)" },
  { key: "vitb1_in_mg_per_100g", label: "Vit B1 (mg)" },
  { key: "vitb2_in_mg_per_100g", label: "Vit B2 (mg)" },
  { key: "vitb3_in_mg_per_100g", label: "Vit B3 (mg)" },
  { key: "vitb5_in_mg_per_100g", label: "Vit B5 (mg)" },
  { key: "vitb6_in_mug_per_100g", label: "Vit B6 (µg)" },
  { key: "biotin_in_mug_per_100g", label: "Biotin (µg)" },
  { key: "iodine_in_mug_per_100g", label: "Iodine (µg)" },
  { key: "copper_in_mug_per_100g", label: "Copper (µg)" },
  { key: "manganese_in_mug_per_100g", label: "Manganese (µg)" },
  { key: "molybdenum_in_mug_per_100g", label: "Molybdenum (µg)" },
  { key: "data_source", label: "Source" },
];

export default function FoodSearch() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<Food[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (query.length < 3) {
      setResults([]);
      setError(null);
      return;
    }

    const controller = new AbortController();
    setLoading(true);
    setError(null);

    fetch(`/api/foods?q=${encodeURIComponent(query)}`, { signal: controller.signal })
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json() as Promise<Food[]>;
      })
      .then((data) => {
        setResults(data);
        setLoading(false);
      })
      .catch((err) => {
        if (err.name === "AbortError") return;
        setError(String(err));
        setLoading(false);
      });

    return () => controller.abort();
  }, [query]);

  return (
    <div>
      <input
        type="text"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Search foods (min. 3 characters)..."
        style={{ width: "400px", padding: "0.5rem", fontSize: "1rem" }}
      />
      {loading && <p>Searching...</p>}
      {error && <p style={{ color: "red" }}>Error: {error}</p>}
      {!loading && query.length >= 3 && results.length === 0 && !error && (
        <p>No results found.</p>
      )}
      {results.length > 0 && (
        <div style={{ overflowX: "auto", marginTop: "1rem" }}>
          <table
            style={{
              borderCollapse: "collapse",
              fontSize: "0.85rem",
              whiteSpace: "nowrap",
            }}
          >
            <thead>
              <tr>
                {COLUMNS.map((col) => (
                  <th
                    key={col.key}
                    style={{
                      border: "1px solid #ccc",
                      padding: "0.4rem 0.6rem",
                      background: "#f0f0f0",
                      textAlign: "left",
                    }}
                  >
                    {col.label}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {results.map((food) => (
                <tr key={food.id}>
                  {COLUMNS.map((col) => (
                    <td
                      key={col.key}
                      style={{ border: "1px solid #ccc", padding: "0.3rem 0.6rem" }}
                    >
                      {typeof food[col.key] === "number"
                        ? (food[col.key] as number).toFixed(2)
                        : food[col.key]}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
