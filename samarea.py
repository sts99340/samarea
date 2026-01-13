#!/usr/bin/env python
#This code is used to analyze json files based on the output of the sam model
#It calculates the average area, count of structures, and percent colonization
#It prints the results in a CSV in the folder directory
#Created by Samuel Storey 2025

import json
import sys
from pathlib import Path

def parse_file(path):
    with open(path, 'r') as f:
        data = json.load(f)

    meta = data.get("info", {})
    w = meta.get("width", 0)
    h = meta.get("height", 0)
    img_area = w * h

    if img_area == 0:
        print(f"Skipping {path.name}: Zero dimensions", file=sys.stderr)
        return

    stats = {}

    for obj in data.get("objects", []):
        cat = obj.get("category", "unlabeled").lower()
        area = obj.get("area", 0)

        if cat not in stats:
            stats[cat] = {"n": 0, "sum_area": 0}
        
        stats[cat]["n"] += 1
        stats[cat]["sum_area"] += area

    for cat, val in stats.items():
        n = val["n"]
        avg = val["sum_area"] / n
        pct = (val["sum_area"] / img_area) * 100
        
        print(f"{path.name},{cat},{n},{avg:.2f},{pct:.2f}%")

def main():
    root = Path(__file__).parent
    
    print("Filename,Category,Count,Avg_Area,Pct_Colonization")

    for f in root.rglob("*.json"):
        try:
            parse_file(f)
        except Exception as e:
            print(f"Error processing {f.name}: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
