# Fase 2 del catálogo Código Escuela 4.0

**3 de diciembre de 2026 · Rama local `desarrollo/ce40-v3`**

El campo Etiqueta ofrece las 317 sugerencias de `/api/filters` mediante el autocompletado nativo del navegador. Se puede seleccionar una etiqueta o escribir su nombre completo. La búsqueda parcial muestra sugerencias y el filtro se aplica al obtener una coincidencia exacta. La selección se combina con los otros filtros y se borra con el botón Borrar filtros. El contrato de la API se conserva.

Las tarjetas usan carga diferida y decodificación asíncrona de imágenes. El navegador decide cuándo solicitar las miniaturas cercanas a la zona visible. La ficha conserva la carga al abrirse y las tarjetas siguen mostrando el texto alternativo cuando falla la descarga.

## Verificación

- Las ocho pruebas de integración pasaron con `venv/bin/python -m unittest discover -s tests -v`. Incluyen la comprobación de las huellas SHA-256 del CSV y del catálogo.
- Chromium, con una ventana de 1280 × 900 y las peticiones de Mshots interceptadas, mostró 212 tarjetas. Solicitó 9 miniaturas al abrir el catálogo, frente a 212 en una ejecución de control con la carga diferida desactivada. La última imagen se solicitó tras desplazar la vista hasta su tarjeta y, al simular el fallo, se mostró el mensaje alternativo. La cifra depende del navegador y del tamaño de la ventana.
- El control ofreció 317 etiquetas. La entrada parcial «Bucl» conservó los 212 resultados. «Bucles» devolvió 16, y al combinarla con Primaria quedaron 8. Borrar filtros recuperó los 212.
- El guion de navegador usado en esta instancia está en `/workspace/scratch/ce40-fase2-browser.cjs`. Ejecutar con Node y Playwright, pasando la URL local de Flask como primer argumento. Para arrancar Flask, consultar [Fase 1](fase-1.md).

La comprobación de disponibilidad de los enlaces externos sigue pendiente. La prueba de miniaturas mide solicitudes y comprueba el mensaje alternativo con fallos simulados.

## Propuesta para la Fase 3

Presentar primero una propuesta visual de escritorio y móvil. Priorizar la navegación por teclado de los filtros, el retorno del foco al cerrar la ficha y la legibilidad de tarjetas y estados. Conservar la identidad y las atribuciones del catálogo. La fase queda pendiente de aprobación.
