# Dominican Republic – Administrative boundaries maps

Maps of **Dominican Republic** subnational boundaries from [GeoBoundaries (HDX)](https://data.humdata.org/dataset/geoboundaries-admin-boundaries-for-dominican-republic).

## Layers

| Level | Description |
|-------|-------------|
| **ADM0** | Country outline (Dominican Republic border) |
| **ADM1** | First-level: Provinces + Distrito Nacional |
| **ADM2** | Second-level: Municipalities (municipios) |

## Setup

```bash
cd source
pip install -r requirements.txt
```

## Data

GeoJSON files are expected in the project folder:

```
28 - DR Resources Calculation/
  Dominican Republic - Subnational Administrative Boundaries/
    geoBoundaries-DOM-ADM0.geojson
    geoBoundaries-DOM-ADM1.geojson
    geoBoundaries-DOM-ADM2.geojson
    geoBoundaries-DOM-ADM0_simplified.geojson   # optional, used by default for speed
    geoBoundaries-DOM-ADM1_simplified.geojson
    geoBoundaries-DOM-ADM2_simplified.geojson
  source/
    scripts/
      plot_dr_maps.py
    output/
```

Download from: https://data.humdata.org/dataset/geoboundaries-admin-boundaries-for-dominican-republic

## Run

From project root or from `source`:

```bash
python source/scripts/plot_dr_maps.py
```

Or from `source/scripts`:

```bash
python plot_dr_maps.py
```

The script will:

1. Load ADM0, ADM1, and ADM2 GeoJSON files.
2. Show three figures: country outline, provinces, municipalities.
3. Save PNGs to `source/output/`:
   - `dr_adm0_country.png`
   - `dr_adm1_provinces.png`
   - `dr_adm2_municipalities.png`

In `plot_dr_maps.py`, set `USE_SIMPLIFIED = False` to use full-resolution GeoJSON (slower, more detail). ADM2 labels are off by default (too many municipios); you can enable them and set `max_labels` if desired.
