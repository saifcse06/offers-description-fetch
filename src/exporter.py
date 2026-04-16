import json
import csv
from typing import List, Dict
from pathlib import Path


class ResultExporter:
    def __init__(self, output_dir: str = 'output'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

    def save_json(self, results: List[Dict], filename: str = 'offers.json'):
        filepath = self.output_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        return filepath

    def save_csv(self, results: List[Dict], filename: str = 'offers.csv'):
        if not results:
            return None
        filepath = self.output_dir / filename
        keys = results[0].keys()
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(results)
        return filepath