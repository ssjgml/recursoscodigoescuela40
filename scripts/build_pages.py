"""Generate the standalone GitHub Pages catalog from the Flask app."""
import argparse
import json
from pathlib import Path
from shutil import copyfile
from urllib.parse import urlencode

from app import FILTERS, LEVELS_BY_STAGE, MULTIVALUE_FIELDS, app, load_data, normalize, render_catalog


def build(destination):
    with app.test_client() as client:
        records = client.get('/api/data').get_json()
        options = client.get('/api/filters').get_json()
        stages = {
            stage: client.get('/api/filters?' + urlencode({'etapa': stage})).get_json()
            for stage in options['Etapa']
        }
    search_by_id = {row['ID']: normalize(' '.join(row.values())) for row in load_data()}
    catalog = {
        'records': records,
        'search': [search_by_id[row['ID']] for row in records],
        'options': options,
        'stages': stages,
        'levels': {stage: sorted(levels) for stage, levels in LEVELS_BY_STAGE.items()},
        'fields': {param: field for param, (field, _) in FILTERS.items()},
        'multi': sorted(MULTIVALUE_FIELDS),
    }

    destination.mkdir(parents=True, exist_ok=True)
    (destination / 'catalog.json').write_text(
        json.dumps(catalog, ensure_ascii=False, separators=(',', ':')), encoding='utf-8'
    )
    copyfile(Path(__file__).with_name('pages.js'), destination / 'pages.js')
    with app.app_context():
        (destination / 'index.html').write_text(render_catalog(static_pages=True), encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path)
    build(parser.parse_args().destination)
