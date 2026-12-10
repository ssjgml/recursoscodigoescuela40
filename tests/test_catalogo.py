import hashlib
import unittest
from urllib.parse import urlsplit
from uuid import UUID

from app import CATALOG_FILE, DATA_FILE, FILTERS, age_matches, app, load_data, safe_url


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def data(self, **filters):
        response = self.client.get('/api/data', query_string=filters)
        self.assertEqual(response.status_code, 200)
        return response.get_json()

    def options(self, **filters):
        response = self.client.get('/api/filters', query_string=filters)
        self.assertEqual(response.status_code, 200)
        return response.get_json()

    def test_exact_approved_files_and_api_payload(self):
        for path, digest in (
            (DATA_FILE, '0660ab1e4d3f425e36fdefd7263298b779c3f5148e5961eef74379575a5f9e36'),
            (CATALOG_FILE, 'fe2aa38ded7c5b1aa308a46ee9ea3506ecb2bf7f40ff5d45a21b8d723ccce472'),
        ):
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest)
        approved = load_data()
        self.assertEqual((len(approved), len(approved[0])), (229, 18))
        self.assertEqual(len({UUID(row['ID']) for row in approved}), 229)
        self.assertEqual(len({row['Enlace'] for row in approved}), 229)
        public = [{key: value for key, value in row.items() if key != 'preview_image'} for row in self.data()]
        expected = sorted(approved, key=lambda row: row['FechaIncorporacion'], reverse=True)
        self.assertEqual(public, expected)
        self.assertTrue(any('Programación' in row['Modalidad'] for row in public))

    def test_home_and_filter_catalog(self):
        home = self.client.get('/')
        self.assertEqual(home.status_code, 200)
        self.assertIn('<time datetime="2026-12-10">10/12/2026</time>', home.get_data(as_text=True))
        options = self.options()
        for name, (field, _) in FILTERS.items():
            self.assertIn(f'id="filter-{name}"', home.get_data(as_text=True))
            self.assertIn(field, options)
        self.assertEqual(len(options['Fuente']), 8)
        self.assertEqual(len(options['Etiquetas']), 333)
        self.assertEqual(set(options['UsoDispositivo']), {'Físico', 'Simulado', 'Ambos'})

    def test_christmas_import(self):
        rows = self.data(evento='Navidad', mes='12')
        self.assertEqual(len(rows), 17)
        self.assertEqual(len(self.data(evento='Navidad', anio='2025')), 9)
        self.assertEqual(len(self.data(evento='Navidad', anio='2026')), 8)
        self.assertTrue(all(row['FechaIncorporacion'] == '2026-12-10' for row in rows))
        self.assertIn('Navidad', self.options()['Evento'])
        self.assertIn('12', self.options()['Mes'])

    def test_accents_and_empty_search(self):
        accented = self.data(q='PROGRAMACIÓN')
        self.assertTrue(accented)
        self.assertEqual(accented, self.data(q='programacion'))
        self.assertEqual(self.data(q='zzzxxyyzz_recurso_inexistente'), [])

    def test_exact_tokens_and_combined_filters(self):
        self.assertEqual(self.data(dispositivo='micro'), [])
        self.assertEqual(self.data(modalidad='Progra'), [])
        matches = self.data(dispositivo='micro:bit', software='Tinkercad', modalidad='Programación')
        self.assertTrue(matches)
        for row in matches:
            self.assertIn('micro:bit', row['Dispositivo'].split(' | '))
            self.assertIn('Tinkercad', row['Software'].split(' | '))
            self.assertIn('Programación', row['Modalidad'].split(' | '))
        row = next(row for row in self.data() if row['Mes'])
        for param, key in [('fuente', 'Fuente'), ('evento', 'Evento'), ('anio', 'Anio'), ('mes', 'Mes')]:
            self.assertIn(row, self.data(**{param: row[key]}))
        self.assertIn(row, self.data(etiqueta=row['Etiquetas'].split(' | ')[0]))

    def test_stage_and_level_compatibility(self):
        for stage, level in (
            ('Infantil', 'Segundo ciclo de Infantil'),
            ('Primaria', 'Primer ciclo de Primaria'),
            ('Educación Especial', 'EBO'),
            ('Formación Profesional', 'Grado Medio'),
            ('Educación de Personas Adultas', 'Adultos'),
        ):
            with self.subTest(stage=stage):
                self.assertIn(level, self.options(etapa=stage)['Nivel'])
                self.assertTrue(self.data(etapa=stage, nivel=level))
        self.assertEqual(self.data(etapa='Infantil', nivel='Primer ciclo de Primaria'), [])
        multi_stage = next(row for row in self.data() if ' | ' in row['Etapa'])
        for stage in multi_stage['Etapa'].split(' | '):
            self.assertIn(multi_stage, self.data(etapa=stage))

    def test_ages_and_empty_metadata(self):
        self.assertTrue(age_matches('3-8 años', '3'))
        self.assertTrue(age_matches('3-8 años', '8 años'))
        self.assertFalse(age_matches('3-8 años', '9'))
        self.assertTrue(age_matches('15+ años', '21'))
        self.assertFalse(age_matches('15+ años', '14'))
        self.assertFalse(age_matches('', '0'))
        self.assertTrue(any(row['Edad'] == '3-8 años' for row in self.data(edad='8 años')))
        self.assertTrue(any(row['Edad'] == '15+ años' for row in self.data(edad='21')))
        self.assertIn('7 años', self.options(etapa='Infantil')['Edad'])
        rows = self.data()
        self.assertEqual(sum(not row['Etapa'] for row in rows), 6)
        self.assertEqual(sum(not row['Modalidad'] for row in rows), 11)
        self.assertEqual(sum(not row['Edad'] for row in rows), 13)
        self.assertTrue(all(row['Edad'] for row in self.data(edad='8')))

    def test_device_use(self):
        both = self.data(uso='Ambos')
        self.assertEqual(len(both), 3)
        self.assertTrue(all(row['UsoDispositivo'] == 'Ambos' for row in both))
        self.assertEqual(self.data(uso='Simulado'), both)
        physical = self.data(uso='Físico')
        self.assertEqual(len(physical), 114)
        self.assertTrue(all(row in physical for row in both))

    def test_link_protocol(self):
        for value in ('javascript:alert(1)', '//example.org', 'https:///path',
                      'https://user:pass@example.org', 'https://exa\nmple.org'):
            self.assertEqual(safe_url(value), '')
        for row in self.data():
            self.assertEqual(safe_url(row['Enlace']), row['Enlace'])
            self.assertEqual(urlsplit(row['preview_image']).hostname, 's.wordpress.com')


if __name__ == '__main__':
    unittest.main()
