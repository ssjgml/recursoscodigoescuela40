# Fase 4 · Verificación integral y preparación de publicación

**3 de diciembre de 2026 · Rama local `desarrollo/ce40-v3`**

La base de revisión es `2d0c27dc7f2a972cf59088d9c01753cc25d2b1a7`, confirmada mediante una consulta de solo lectura al remoto `main`. El diff completo se preparó en `/workspace/scratch/ce40-fase4-revision.patch`. Incluye el programa, la plantilla, los datos aprobados, las pruebas y los informes de las fases. Se deja para revisión local. La publicación y la configuración de Render requieren autorización separada.

## Instalación y arranque local

Desde la raíz del proyecto, con Python 3.12:

```bash
python3 -m venv venv
venv/bin/python -m pip --no-input install -r requirements.txt
venv/bin/python -m pip check
venv/bin/python -m unittest discover -s tests -v
venv/bin/gunicorn --check-config app:app
venv/bin/gunicorn --bind 127.0.0.1:8000 app:app
```

En la instancia de prueba, Gunicorn 27 necesitó una ruta temporal escribible para su socket de control. Se pasó `--control-socket` con un archivo bajo `mktemp -d`. La instalación limpia desde requirements resolvió Flask 3.1.3 y Gunicorn 27.0.1. Las dependencias siguen declaradas por rangos. Pasaron `pip check` y las ocho pruebas existentes.

## Resultados

- Con Gunicorn se verificaron HTTP 200 en `/`, `/api/data` y `/api/filters`. Cada uno de los 212 recursos coincide con el CSV en los 18 campos originales. Los 212 UUID y los 212 enlaces son únicos. La API añade `preview_image`. Las huellas del CSV y del catálogo coinciden con la revisión 10. El validador oficial devolvió 0 errores y los 30 avisos conocidos.
- Chromium pasó los flujos de escritorio y móvil en cinco anchos, teclado, retorno de foco, filtros combinados, reintento y cero resultados. Con Mshots bloqueado se mantuvieron operativas la lista y la ficha. Las tarjetas mostraron el mensaje alternativo. La prueba con HTML de muestra confirmó que la transcripción se presenta como texto y que un enlace de esquema no admitido queda oculto.
- La primera ejecución paralela de varios navegadores saturó la prueba local con un solo trabajador síncrono. Una ejecución secuencial en una instancia nueva con el trabajador síncrono pasó. Las demás pruebas de navegador pasaron en una instancia de prueba con cuatro hilos. Esta configuración se usó solo para verificar en local.
- Se comprobó el árbol de accesibilidad de Chromium y el ancho efectivo de 640 píxeles. La prueba de zoom nativo al 200 % quedó pendiente porque Chromium automatizado no cargó la extensión de prueba. También queda pendiente la comprobación con lector de pantalla.
- Se retomó una muestra de un enlace por dominio. El proxy devolvió 403 al abrir el túnel hacia Genially y el Banco de Recursos, antes de recibir respuesta de los sitios. Los enlaces del CSV permanecen intactos. Su disponibilidad sigue pendiente.
- Guiones locales en `/workspace/scratch/ce40-fase{2,3,4}-browser.cjs`. Las capturas de escritorio y móvil se guardaron en `/workspace/scratch/ce40-fase3-*.png`.

## Procedimiento de reversión

1. Si se autoriza la publicación, anotar el SHA de `main` y el identificador del despliegue activo inmediatamente antes de fusionar. Esta verificación tomó como base el SHA indicado arriba.
2. Si falla el despliegue o las comprobaciones públicas, registrar el síntoma y acordar la reversión. Crear un revert en una rama desde el `main` de ese momento, del commit publicado o del commit de fusión con `git revert -m 1` si procede. Revisar el diff, especialmente si hubo cambios posteriores, y verificar la versión recuperada antes de volver a integrarla.
3. Tras autorización y nuevo despliegue, comprobar el estado en Render, la página pública, el contador correspondiente a la versión recuperada y las rutas de datos y filtros. Para la base de esta revisión, el contador esperado es 183. Este escenario de publicación y reversión en Render queda reservado para la Fase 5.

Como ensayo local se aplicó el diff a una copia aislada de la base, se ejecutaron las pruebas y se revirtió el diff para recuperar los mismos archivos, byte por byte.

## Mantenimiento manual de los datos

Verificar las huellas del paquete aprobado y actualizar CSV y catálogo juntos. Ejecutar su validador, revisar los cambios de recuentos, UUID, enlaces y avisos, y actualizar las huellas esperadas de las pruebas solo para una revisión aprobada. Probar localmente la carga, los filtros y Gunicorn antes de preparar el siguiente diff. Mantener fuera del repositorio los archivos históricos de trazabilidad. Registrar los fallos de red como disponibilidad pendiente.

El siguiente paso requiere autorización expresa para la Fase 5.
