import requests
import json

# 4G Coverage Feature Layer (Layer 0)
BASE_URL = (
    "https://services3.arcgis.com/J6eHAgu5RdVbyKiM/arcgis/rest/services/"
    "Airtel_Safaricom_Telkom_4G_uncovred/FeatureServer/0/query"
)



OUTPUT_FILE = "4g_uncovered_full.geojson"

page_size = 2000
offset = 0
all_features = []

print("📡 Fetching 4G mobile coverage data...")

while True:
    params = {
        "where": "1=1",
        "outFields": "*",
        "returnGeometry": "true",
        "f": "geojson",
        "resultOffset": offset,
        "resultRecordCount": page_size
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code != 200:
        print("❌ Request failed:", response.status_code)
        print(response.text)
        break

    data = response.json()
    features = data.get("features", [])

    if not features:
        break

    all_features.extend(features)
    offset += page_size

    print(f"✅ Retrieved {len(all_features)} features so far...")

# Save final GeoJSON
geojson = {
    "type": "FeatureCollection",
    "features": all_features
}

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(geojson, f, indent=2)

print(f"🎉 Done! Full 4G coverage saved to {OUTPUT_FILE}")
