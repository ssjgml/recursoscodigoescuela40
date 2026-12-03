# Fase 3 · Diseño y accesibilidad

Se aplicó la [propuesta aprobada](fase-3-propuesta.md) en la plantilla del catálogo. En escritorio, la columna lateral contiene Etapa, Nivel y Etiqueta, y agrupa el resto en «Más filtros». En móvil, el bloque completo se puede plegar. Los indicadores cuentan las selecciones sin eliminar valores al cerrar los paneles. El encabezado enlaza a las atribuciones originales.

Las tarjetas tienen un botón «Ver ficha» y un enlace «Abrir recurso». La ficha usa el elemento dialog modal del navegador y conserva visibles el título y el cierre. El usuario puede recorrer sus controles con Tab, cerrar con Escape y volver al botón de origen. El contador anuncia carga, resultados, ausencia de coincidencias y errores. «Reintentar» recupera los resultados sin borrar los filtros.

## Verificación

- Pasaron las ocho pruebas existentes de integración con `venv/bin/python -m unittest discover -s tests -v`. Las huellas del CSV y del catálogo coinciden con la revisión aprobada.
- Chromium mostró el catálogo a 320, 390, 640, 768 y 1280 píxeles de ancho sin desplazamiento horizontal de página. Los 640 píxeles comprueban el ancho efectivo de una ventana de 1280 al 200 %. El zoom nativo del navegador y los lectores de pantalla quedaron pendientes de prueba.
- La prueba de navegador verificó 212 recursos iniciales, los tres resultados de Simulado con el grupo plegado, la apertura con Enter y Espacio, el ciclo de Tab, Escape, la devolución de foco y el cierre con botón. También simuló un HTTP 503 y comprobó el reintento con la búsqueda conservada, más el estado de cero resultados.
- El contraste calculado fue 13,69:1 para texto principal sobre el fondo, 4,83:1 para metadatos sobre blanco y 6,29:1 para la acción principal. El borde de los controles dio 4,76:1 sobre blanco y el anillo de foco 9,93:1.
- Capturas y guion reproducible de Playwright en `/workspace/scratch/ce40-fase3-*`. Las miniaturas se bloquearon durante las pruebas para reproducir el estado alternativo.

La Fase 4 queda pendiente de aprobación. Se propone revisar con zoom nativo y lector de pantalla, ejecutar la validación integral y preparar el procedimiento de reversión.
