# Fase 0 del catálogo Código Escuela 4.0

**3 de diciembre de 2026 · Rama local `desarrollo/ce40-v3`**

## Inventario y comparación

El checkout inicial estaba limpio en la rama `work`. Su HEAD, `origin/main` y la referencia devuelta por `git ls-remote --exit-code origin refs/heads/main` coinciden con el commit `2d0c27dc7f2a972cf59088d9c01753cc25d2b1a7` indicado en el ZIP original. Se compararon los ocho archivos versionados con sus entradas del ZIP. Coinciden rutas y bytes en los ocho.

- `app.py` sirve `/`, `/api/data` y `/api/filters`. Lee `base_datos_v2.csv` desde el directorio de trabajo como Latin-1, usa coincidencias parciales en filtros y emplea Mshots para miniaturas.
- `templates/index.html` contiene la interfaz HTML/CSS/JavaScript. El frontend divide las etiquetas por comas.
- El repositorio incluye los CSV v1 y v2. El v2 tiene 183 filas y 11 columnas. El v3 del paquete tiene 212 filas y 18 columnas: incorpora ID, Anio, Mes, UsoDispositivo, Software, Modalidad y FechaIncorporacion. Conserva el delimitador de columnas `;`, usa UTF-8 y separa los multivalores con ` | `.
- El README contiene el título del proyecto. El checkout carece de suite de pruebas, CI y lockfile. `requirements.txt` declara Flask >=3.0,<4.0 y Gunicorn >=20.0.0. Entorno comprobado: Python 3.12.14, Flask 3.1.3 y Gunicorn 27.0.1. Para arrancar en desarrollo, ejecutar `venv/bin/python -m flask --app app run` desde la raíz. El plan aportado documenta `gunicorn app:app` para Render.
- `venv/bin/python -m pip --no-cache-dir check` y `venv/bin/gunicorn --check-config app:app` terminaron correctamente. Una prueba con el cliente Flask comprobó HTTP 200 en las tres rutas, 183 resultados en `/api/data` y la opción Primaria en `/api/filters`.

## Integridad y validación de los datos

Desde la raíz del paquete extraído se ejecutó:

```bash
sha256sum -c MANIFIESTO.sha256
python3 herramientas/validar_csv.py datos/base_datos_v3.csv --catalogos datos/catalogos.json
```

Pasaron las 23 comprobaciones de huella. SHA-256 del CSV v3: `b008af873beb503d77afa53cb3fae54f0c17a3b1d501a16fc4db101731418824`.

Resultado del validador: 212 registros, 0 errores y 30 avisos. Una lectura estricta con `csv.DictReader` confirmó 18 columnas, 212 UUID y 212 URLs únicos, 8 fuentes, 317 etiquetas, 19 dispositivos, 19 valores de software y 9 modalidades. Las 212 descripciones y transcripciones contienen texto. En UsoDispositivo hay 101 Físico, 3 Ambos y 108 vacíos.

Los 30 avisos corresponden a 6 etapas, 11 edades y 11 modalidades sin confirmar, más dos grupos de títulos repetidos: Operación Rosetta (2) y El robo de la Piedra de Rosetta (3). Se observaron además 16 niveles vacíos aceptados por la revisión 10, 19 años desconocidos y 182 valores vacíos tanto en Mes como en FechaIncorporacion. El CSV, sus IDs y el catálogo permanecen en el paquete verificado.

## Enlaces

El CSV contiene 193 URLs de `view.genially.com` y 19 de `bancoderecursos.castillalamancha.es`. Se ejecutó la muestra prescrita:

```bash
python3 herramientas/validar_enlaces.py datos/base_datos_v3.csv --salida muestra_enlaces.csv --limite 5 --workers 2
```

Las cinco primeras URLs pertenecen a Genially. Se probó además la primera URL del Banco de Recursos con la función `check` del mismo comprobador. Las seis solicitudes quedaron sin confirmación por el mismo error del túnel del proxy, `403 Forbidden`. No hubo respuesta HTTP de origen ni redirecciones verificables. Se detuvo el barrido tras la muestra. La disponibilidad y el contenido quedan pendientes para una red que permita ambos dominios. La salida completa del validador y las muestras están en `/workspace/scratch/ce40-fase0`.

## Propuesta para la Fase 1

1. Incorporar el CSV v3 y su catálogo con las huellas verificadas. Leer el CSV con `utf-8-sig` y `csv.DictReader`. Mantener la recuperación del v2 mediante el commit de referencia.
2. Mantener las rutas y la estética. Acordar un contrato JSON para adaptar juntos Flask y la plantilla. Separar Dispositivo, Software, Modalidad y UsoDispositivo. Integrar los filtros documentados, con coincidencia exacta de valores y AND entre campos. Proponer OR dentro de un campo solo para selección múltiple y confirmar que Físico y Simulado incluyan Ambos.
3. Buscar sin distinguir tildes o mayúsculas y preservar el texto original. Mantener visibles los registros con campos vacíos mientras no se aplique el filtro correspondiente. Mostrar descripción y transcripción por separado, con texto escapado y URLs HTTP(S) validadas.
4. Cubrir con pruebas los 212 registros e IDs, las rutas, los filtros combinados, edades como 3–8 y 15+, el caso Ambos y las búsquedas con tildes. Verificar Flask y el arranque con Gunicorn.
5. Presentar resultados y solicitar la aprobación de la fase siguiente. Dejar el barrido de enlaces aplazado hasta disponer de acceso a los dos dominios.

La única incorporación al árbol fue este informe. La rama se creó localmente. Fase 1 pendiente de aprobación.
