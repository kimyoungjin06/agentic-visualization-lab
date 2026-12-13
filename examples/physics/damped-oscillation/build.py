"""Build the offline page from the checked research export."""
from pathlib import Path
import json, hashlib, subprocess

here = Path(__file__).resolve().parent
repo = here.parents[3] / 'agentic-research-lab'
revision = '5cd7be82ef85a39f356d8f5b5cc4296d87e600270dfc26702cc89877426e316b'


def source(name):
    return subprocess.check_output(['git', '-C', str(repo), 'show',
                                    revision + ':exports/damped-oscillation/' + name])


model = json.loads(source('model.json'))
data = source('data.csv')
assert hashlib.sha256(data).hexdigest() == model['data_sha256']
model['source_commit'] = revision
assert model['synthetic'] and data.startswith(b'time_s,position_mm')
rows = [list(map(float, row.split(','))) for row in data.decode().splitlines()[1:]]
assert len(rows) == 401
(here/'model.json').write_text(json.dumps(model, indent=2)+'\n')
html = (here/'template.html').read_text()
(here/'index.html').write_text(html.replace('MODEL_JSON', json.dumps(model))
                              .replace('DATA_JSON', json.dumps(rows)).replace('REVISION', revision))
