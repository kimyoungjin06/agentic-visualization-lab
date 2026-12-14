import json
import runpy
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / 'examples/physics/cooling'


class CoolingTest(unittest.TestCase):
    def test_prediction_chart(self):
        chart = runpy.run_path(str(BASE / 'chart.py'))['chart']
        result = chart(json.loads((BASE / 'model.json').read_bytes()))
        self.assertEqual(result + '\n', (BASE / 'prediction.svg').read_text())
        root = ET.fromstring(result)
        labels = [text.text for text in root.findall('.//{*}text')]
        self.assertEqual(labels[-8:], ['84.0', '0', '52.0', '60', '36.0', '120', '28.0', '180'])
        positions = [float(p.attrib['cy']) for p in root.findall('.//{*}circle')]
        self.assertEqual(positions, [64, 144, 184, 204])
