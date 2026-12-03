# Fase 3 · Propuesta de diseño y accesibilidad

**3 de diciembre de 2026 · Rama local `desarrollo/ce40-v3`**

El catálogo actual muestra todos los filtros en una cuadrícula antes de los resultados. La ficha recibe el foco al abrirse y se cierra con Escape, pero el código actual no devuelve el foco al control de origen. La propuesta reduce el espacio que ocupan los filtros y permite abrir, recorrer y cerrar la ficha solo con teclado.

## Escritorio

```text
Código Escuela 4.0
Recursos educativos · Información y créditos
[ Buscar recursos                                             ]

Filtros                        212 recursos
[ Etapa        ▾ ]             [ Miniatura ]  [ Miniatura ]
[ Nivel        ▾ ]             Título         Título
[ Etiqueta       ]             Etapa · Edad   Etapa · Edad
▸ Más filtros                  Resumen        Resumen
[ Borrar filtros ]             Ver ficha      Ver ficha
                               Abrir recurso  Abrir recurso
```

Barra lateral de filtros junto a una cuadrícula de dos o tres columnas según el ancho disponible. Etapa, nivel y etiqueta quedan a la vista. «Más filtros» agrupa las demás opciones y señala cuántas de ellas están activas, incluso cuando está plegado. El encabezado conserva el nombre Código Escuela 4.0 y enlaza a la información y atribuciones existentes, con los créditos también disponibles al pie.

## Móvil

```text
Código Escuela 4.0
[ Buscar recursos       ]
[ Filtros · 2 activos ▾ ]
212 recursos

[ Miniatura             ]
Título del recurso
Etapa · Edad
Resumen
[ Ver ficha             ]
[ Abrir recurso         ]
```

Una sola columna. El panel de filtros se despliega en el flujo de la página y muestra todas las opciones. Al plegarse, conserva las selecciones y muestra su número. La ficha se adapta al ancho de pantalla y mantiene el título y el cierre localizables mientras se desplaza el contenido.

## Criterios para implementar y verificar

| Área | Comportamiento que se comprobará |
| --- | --- |
| Color y lectura | Mantener el índigo actual como acento, usar fondos claros y texto oscuro. Contraste mínimo de 4,5:1 para texto normal y 3:1 para texto grande y componentes. Distinguir las acciones mediante rótulos visibles. |
| Filtros | Etiquetas persistentes, orden de tabulación coherente y foco visible. Probar el autocompletado de etiquetas con teclado y comprobar que el panel conserve valores al plegarlo. |
| Tarjetas | El artículo contiene un botón nativo «Ver ficha» y un enlace «Abrir recurso». El título admite varias líneas y la imagen conserva su espacio cuando falla. |
| Ficha | Anunciar el título al abrir, mantener el foco dentro mientras esté activa, cerrar con Escape o el botón y devolver el foco al botón que la abrió. Descripción y transcripción siguen separadas. |
| Estados | Anunciar los cambios del contador sin mover el foco. Distinguir carga, cero resultados y error de red. Ofrecer reintento en caso de error y conservar las selecciones. |
| Adaptación | Revisar a 320, 390, 768 y 1280 píxeles de ancho y con zoom al 200 %. Verificar que se pueda leer, filtrar y abrir la ficha sin desplazamiento horizontal de la página. |

La propuesta usa la identidad y las atribuciones actuales sin incorporar logotipos. La ejecución prevista se concentra en la plantilla, sus estilos y las interacciones. Los resultados de la API, el CSV, los UUID y los enlaces aprobados quedan fuera de la intervención.

Esta entrega contiene la revisión de la interfaz y la propuesta. La aplicación conserva el diseño de la Fase 2 mientras se revisa.
