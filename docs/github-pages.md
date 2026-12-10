# Catálogo en GitHub Pages

La versión estática usa la plantilla de Flask y genera sus datos desde el mismo CSV y catálogo de filtros. La búsqueda, los filtros y la paginación se ejecutan en el navegador. El despliegue existente de Render sigue usando Flask.

## Compilación local

Desde la raíz del repositorio, con las dependencias de `requirements.txt` instaladas:

```bash
output=$(mktemp -d)
python -m scripts.build_pages "$output/recursoscodigoescuela40"
python -m http.server 5092 --bind 127.0.0.1 --directory "$output"
```

La ruta local de prueba es `/recursoscodigoescuela40/` en el puerto 5092. La carpeta de salida contiene `index.html`, `catalog.json` y `pages.js`.

## Publicación

Cuando el flujo llegue a `main`, elegir **Settings → Pages → Build and deployment → Source → GitHub Actions**. Si el primer despliegue aún no se ha ejecutado, abrir **Actions → Publicar catálogo estático → Run workflow** y seleccionar `main`.

Cada cambio posterior en `main` ejecuta las pruebas, reconstruye el catálogo y despliega el resultado a Pages. Comprobar el resultado en **Actions** y en la URL de Pages con la ruta `/recursoscodigoescuela40/`.
