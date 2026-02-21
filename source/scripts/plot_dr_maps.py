"""
Plot Dominican Republic administrative boundaries (GeoBoundaries).

Maps three layers from data.humdata.org/geoboundaries:
  ADM0 → Country outline (Dominican Republic border)
  ADM1 → First-level: Provinces + Distrito Nacional
  ADM2 → Second-level: Municipalities (municipios)

Data: GeoJSON files in project folder "Dominican Republic - Subnational Administrative Boundaries"
"""

from pathlib import Path
import geopandas as gpd
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
BOUNDARIES_DIR = PROJECT_ROOT / "Dominican Republic - Subnational Administrative Boundaries"
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"

# GeoJSON files (use _simplified for faster rendering; remove _simplified for full detail)
USE_SIMPLIFIED = True  # Set False for full-resolution boundaries
SUFFIX = "_simplified" if USE_SIMPLIFIED else ""

FILES = {
    "ADM0": BOUNDARIES_DIR / f"geoBoundaries-DOM-ADM0{SUFFIX}.geojson",
    "ADM1": BOUNDARIES_DIR / f"geoBoundaries-DOM-ADM1{SUFFIX}.geojson",
    "ADM2": BOUNDARIES_DIR / f"geoBoundaries-DOM-ADM2{SUFFIX}.geojson",
}

# ---------------------------------------------------------------------------
# Load layers
# ---------------------------------------------------------------------------
def load_layer(adm_level: str) -> gpd.GeoDataFrame:
    """Load a single admin layer (ADM0, ADM1, or ADM2) as GeoDataFrame."""
    path = FILES.get(adm_level)
    if not path or not path.exists():
        raise FileNotFoundError(
            f"Boundaries file not found: {path}\n"
            f"Ensure GeoJSON files are in: {BOUNDARIES_DIR}"
        )
    gdf = gpd.read_file(path)
    if gdf.crs is None:
        gdf.set_crs("EPSG:4326", inplace=True)
    return gdf


# ---------------------------------------------------------------------------
# Plot one map
# ---------------------------------------------------------------------------
def plot_map(
    gdf: gpd.GeoDataFrame,
    title: str,
    name_col: str = "shapeName",
    show_labels: bool = True,
    max_labels: int = 80,
    facecolor: str = "lightblue",
    edgecolor: str = "darkblue",
    linewidth: float = 0.6,
    figsize: tuple = (10, 12),
    out_path: Path = None,
) -> None:
    """Plot a single administrative layer and optionally save."""
    fig, ax = plt.subplots(1, 1, figsize=figsize)
    gdf.plot(ax=ax, facecolor=facecolor, edgecolor=edgecolor, linewidth=linewidth)

    if show_labels and name_col in gdf.columns:
        n = len(gdf)
        label_count = min(n, max_labels) if max_labels else n
        for idx, row in gdf.head(label_count).iterrows():
            try:
                cx = row.geometry.centroid.x
                cy = row.geometry.centroid.y
                ax.annotate(
                    text=row[name_col],
                    xy=(cx, cy),
                    fontsize=6 if label_count <= 35 else 5,
                    ha="center",
                )
            except Exception:
                pass

    ax.set_title(title, fontsize=14)
    ax.set_axis_off()
    ax.set_aspect("equal")
    plt.tight_layout()

    if out_path:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=150, bbox_inches="tight")
        print(f"Saved: {out_path}")
    plt.show()


# ---------------------------------------------------------------------------
# Main: show each map
# ---------------------------------------------------------------------------
def main() -> None:
    print("Dominican Republic – Administrative boundaries (GeoBoundaries)\n")
    print(f"Data folder: {BOUNDARIES_DIR}")
    print(f"Output folder: {OUTPUT_DIR}\n")

    # ADM0 – Country outline
    print("Loading ADM0 (country)...")
    adm0 = load_layer("ADM0")
    plot_map(
        adm0,
        title="ADM0 – Dominican Republic (country outline)",
        show_labels=True,
        facecolor="#e8f4f8",
        edgecolor="#0d47a1",
        linewidth=1.2,
        out_path=OUTPUT_DIR / "dr_adm0_country.png",
    )
    plt.close("all")

    # ADM1 – Provinces
    print("Loading ADM1 (provinces + Distrito Nacional)...")
    adm1 = load_layer("ADM1")
    plot_map(
        adm1,
        title="ADM1 – Provinces and Distrito Nacional",
        show_labels=True,
        facecolor="#e3f2fd",
        edgecolor="#1565c0",
        linewidth=0.8,
        out_path=OUTPUT_DIR / "dr_adm1_provinces.png",
    )
    plt.close("all")

    # ADM2 – Municipalities (many polygons; optional to skip labels or use simplified)
    print("Loading ADM2 (municipalities)...")
    adm2 = load_layer("ADM2")
    plot_map(
        adm2,
        title="ADM2 – Municipalities (municipios)",
        show_labels=False,  # Too many for readable labels; set True and max_labels=200 if desired
        facecolor="#f5f5f5",
        edgecolor="#37474f",
        linewidth=0.4,
        out_path=OUTPUT_DIR / "dr_adm2_municipalities.png",
    )
    plt.close("all")

    print("\nDone. Close the figure windows to exit.")


if __name__ == "__main__":
    main()
