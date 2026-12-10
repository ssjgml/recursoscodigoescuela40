import csv
import json
import re
import unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import quote, urlsplit

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DATA_DIR = Path(__file__).resolve().parent / 'datos'
DATA_FILE = DATA_DIR / 'base_datos_v3.csv'
CATALOG_FILE = DATA_DIR / 'catalogos.json'
MULTIVALUE_FIELDS = {'Etapa', 'Nivel', 'Dispositivo', 'Software', 'Modalidad', 'Etiquetas'}
FILTERS = {
    'fuente': ('Fuente', 'Fuente'),
    'evento': ('Evento', 'Evento'),
    'anio': ('Anio', 'Año'),
    'mes': ('Mes', 'Mes'),
    'etapa': ('Etapa', 'Etapa educativa'),
    'nivel': ('Nivel', 'Nivel'),
    'edad': ('Edad', 'Edad'),
    'dispositivo': ('Dispositivo', 'Dispositivo'),
    'uso': ('UsoDispositivo', 'Uso del dispositivo'),
    'software': ('Software', 'Software'),
    'modalidad': ('Modalidad', 'Modalidad'),
    'etiqueta': ('Etiquetas', 'Etiqueta'),
}
LEVELS_BY_STAGE = {
    'Infantil': {'Primer ciclo de Infantil', 'Segundo ciclo de Infantil', '3 años', '4 años', '5 años'},
    'Primaria': {
        'Primer ciclo de Primaria', 'Segundo ciclo de Primaria', 'Tercer ciclo de Primaria',
        *(f'{year}º de Primaria' for year in range(1, 7)),
    },
    'Secundaria': {f'{year}º ESO' for year in range(1, 5)},
    'Bachillerato': {'1º de Bachillerato', '2º de Bachillerato'},
    'Educación Especial': {'EBO', 'TVA'},
    'Formación Profesional': {'Grado Básico', 'Grado Medio', 'Grado Superior'},
    'Educación de Personas Adultas': {'Adultos'},
}
AGE_PATTERN = re.compile(r'(\d{1,2})(?:[-–](\d{1,2})|(\+))?(?: años)?')


def load_data():
    with DATA_FILE.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def normalize(text):
    decomposed = unicodedata.normalize('NFD', text.strip().casefold())
    return ''.join(char for char in decomposed if not unicodedata.combining(char))


def field_values(row, field):
    value = row[field]
    return value.split(' | ') if field in MULTIVALUE_FIELDS else [value]


def age_matches(value, selected):
    if not value:
        return False
    if value == selected:
        return True
    requested = AGE_PATTERN.fullmatch(selected)
    available = AGE_PATTERN.fullmatch(value)
    if not requested or not available or requested[2] or requested[3]:
        return False
    age = int(requested[1])
    minimum = int(available[1])
    maximum = int(available[2]) if available[2] else minimum
    return minimum <= age and (available[3] is not None or age <= maximum)


def matches_field(row, field, selected):
    if field == 'Edad':
        return age_matches(row[field], selected)
    if field == 'UsoDispositivo' and selected in {'Físico', 'Simulado'}:
        return row[field] in {selected, 'Ambos'}
    return selected in field_values(row, field)


def safe_url(value):
    if not value or any(char.isspace() or ord(char) < 32 or ord(char) == 127 for char in value) or '\\' in value:
        return ''
    try:
        parts = urlsplit(value)
        if parts.scheme in {'http', 'https'} and parts.hostname and parts.username is None:
            return value
    except ValueError:
        pass
    return ''


def serialize(row):
    link = safe_url(row['Enlace'])
    preview = f"https://s.wordpress.com/mshots/v1/{quote(link, safe='')}?w=640" if link else ''
    return {**row, 'Enlace': link, 'preview_image': preview}


@app.route('/api/data')
def api_data():
    query = normalize(request.args.get('q', ''))
    selected = {
        field: request.args[param].strip()
        for param, (field, _) in FILTERS.items()
        if request.args.get(param, '').strip()
    }
    compatible_levels = LEVELS_BY_STAGE.get(selected.get('Etapa'))
    if compatible_levels is not None and 'Nivel' in selected and selected['Nivel'] not in compatible_levels:
        return jsonify([])

    rows = sorted(load_data(), key=lambda row: row['FechaIncorporacion'], reverse=True)
    return jsonify([
        serialize(row) for row in rows
        if all(matches_field(row, field, value) for field, value in selected.items())
        and (not query or query in normalize(' '.join(row.values())))
    ])


@app.route('/api/filters')
def api_filters():
    with CATALOG_FILE.open(encoding='utf-8-sig') as stream:
        options = json.load(stream)
    options['UsoDispositivo'] = ['Físico', 'Simulado', 'Ambos']

    stage = request.args.get('etapa', '').strip()
    if stage:
        rows = [row for row in load_data() if matches_field(row, 'Etapa', stage)]
        levels = {value for row in rows for value in field_values(row, 'Nivel')}
        options['Nivel'] = [
            level for level in options['Nivel']
            if level in levels and level in LEVELS_BY_STAGE.get(stage, ())
        ]
        options['Edad'] = sorted({row['Edad'] for row in rows if row['Edad']})
    ages = {value: AGE_PATTERN.fullmatch(value) for value in options['Edad']}
    single_ages = set()
    for age in ages.values():
        if age:
            start = int(age[1])
            end = int(age[2]) if age[2] else start
            single_ages.update(range(start, end + 1))
    ages.update({f'{year} años': AGE_PATTERN.fullmatch(f'{year} años') for year in single_ages})
    options['Edad'] = sorted(ages, key=lambda value: (int(ages[value][1]) if ages[value] else float('inf'), value))
    return jsonify(options)


def render_catalog(*, static_pages=False):
    latest = max((row['FechaIncorporacion'] for row in load_data()), default='')
    return render_template(
        'index.html',
        filters=FILTERS,
        static_pages=static_pages,
        latest_date=latest,
        latest_date_label=date.fromisoformat(latest).strftime('%d/%m/%Y') if latest else '',
    )


@app.route('/')
def index():
    return render_catalog()


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
