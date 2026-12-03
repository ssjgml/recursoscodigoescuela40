# Fase 1 del catálogo Código Escuela 4.0

**3 de diciembre de 2026 · Rama local `desarrollo/ce40-v3`**

La aplicación carga `datos/base_datos_v3.csv` con UTF-8 y admite BOM. El CSV y `datos/catalogos.json` son copias exactas de la revisión 10. Se retiró del árbol la copia v2 que servía la aplicación. Puede consultarse con `git show 2d0c27d:base_datos_v2.csv`. El v1 histórico se conserva. Los 212 UUID, las URLs y el contenido de los 18 campos coinciden con el paquete.

## Contrato de la aplicación

- `GET /` conserva la plantilla y presenta los filtros del esquema v3.
- `GET /api/data` devuelve los 18 campos con los nombres del CSV, más `preview_image`. Los valores múltiples conservan el delimitador literal ` | ` en JSON. Los campos desconocidos son cadenas vacías. La ficha muestra descripción y transcripción por separado. Los enlaces de la interfaz requieren HTTP o HTTPS.
- `GET /api/filters` devuelve las opciones por campo. Etapa restringe las opciones de nivel y edad. Los valores originales de edad se ofrecen junto con edades concretas representadas en los intervalos observados. El catálogo registra valores observados. El filtro de uso ofrece también Simulado.
- La búsqueda `q` acepta subcadenas sin distinguir tildes o mayúsculas. Los filtros de selección simple son `fuente`, `evento`, `anio`, `mes`, `etapa`, `nivel`, `edad`, `dispositivo`, `uso`, `software`, `modalidad` y `etiqueta`. Los valores se comparan completos y los campos se combinan con AND. Una edad concreta incluye intervalos que la contienen. Al elegir un intervalo se busca la etiqueta exacta. La etapa limita el nivel compatible también al consultar la API directamente.
- Físico y Simulado incluyen Ambos. Ambos devuelve exclusivamente los tres registros aprobados con ese valor. Los datos con campos desconocidos siguen apareciendo mientras el filtro correspondiente esté vacío.

## Ejecución y mantenimiento local

Desde la raíz del repositorio:

```bash
python3 -m venv venv
venv/bin/python -m pip install -r requirements.txt
venv/bin/python -m flask --app app run --host 127.0.0.1 --port 5000
```

Para comprobar la vía WSGI, usar otro puerto:

```bash
venv/bin/gunicorn --bind 127.0.0.1:5080 app:app
```

Gunicorn 27 intenta crear un socket de control en el directorio personal. En este entorno el directorio es de solo lectura. Se verificó el arranque pasando `--control-socket` con una ruta bajo un directorio temporal creado mediante `mktemp -d`.

```bash
venv/bin/python -m unittest discover -s tests -v
venv/bin/gunicorn --check-config app:app
```

Para una actualización de datos aprobada, verificar las huellas suministradas, copiar el CSV y el catálogo juntos, ejecutar el validador del paquete y revisar los cambios de UUID y enlaces antes de actualizar la referencia de las pruebas. Ejecutar las pruebas y contrastar el contador de la portada con el total aprobado.

## Validación de la fase

- Ocho pruebas de integración pasaron con Python 3.12.14, Flask 3.1.3 y Gunicorn 27.0.1. Cubren integridad y codificación, las rutas, filtros exactos y combinados, niveles por etapa, edades, campos vacíos, búsqueda, uso y validación de enlaces.
- Las tres rutas respondieron por HTTP con Flask y Gunicorn. Ambas instancias devolvieron los 212 recursos. Se comprobó el filtro de opciones por Primaria en ambos servidores.
- Chromium comprobó el contador inicial, Simulado, los niveles de Primaria, la limpieza de filtros y la ficha. Las peticiones de miniaturas se bloquearon en la prueba para comprobar el mensaje alternativo. Datos de prueba con etiquetas HTML se mostraron como texto y un enlace `javascript:` quedó oculto. La prueba de navegador de esta instancia está en `/workspace/scratch/ce40-fase1-browser.cjs`.
- El barrido de enlaces externos sigue pendiente por la restricción de red registrada en la Fase 0.

## Propuesta para la Fase 2

Priorizar el autocompletado de las 317 etiquetas y la carga diferida de miniaturas. Así se facilita localizar una etiqueta y se evita pedir vistas previas de toda la lista al abrir la página. Medir ambas mejoras con los 212 recursos antes de ampliar el alcance. Esperar aprobación de la fase.
