# Figuras del libro

Cada script de esta carpeta produce una o dos figuras y las guarda como SVG en `src/img/unidadN/`. Las figuras generadas se suben al repositorio junto con su script, así que la publicación en GitHub Pages no necesita Python; el script sirve para volver a generar la figura cuando cambien los datos o el texto.

## Volver a generar

Con NumPy, SciPy y Matplotlib instalados:

```bash
cd graficas
for f in u*.py; do python "$f"; done
```

| Script | Figura | Sección | Datos |
|---|---|---|---|
| `u1_mosaico_simpson.py` | Figura 1.1 | 1.1.3 | Charig et al. (1986), ejemplo 1.8 |
| `u1_histogramas.py` | Figura 1.2 | 1.2.1 | exponencial simulada, semilla 244 (práctica 1.2) |
| `u1_caja.py` | Figura 1.3 | 1.2.3 | calificaciones de 1.2.1 más el dato 35 (práctica 1.3) |
| `u1_anscombe.py` | Figura 1.4 | 1.3.1 | Anscombe (1973), ejemplo 1.27 |
| `u1_trampa_correlacion.py` | Figura 1.5 | 1.3.2 | pares de la sección y datos simulados, semilla 244 |
| `u2_distribuciones.py` | Figura 2.1 | 2.2.1 | densidades teóricas |
| `u2_tcl.py` | Figura 2.2 | 2.4.1 | exponencial de media 4 simulada, semilla 244 |
| `u4_intervalos.py` | Figura 4.1 | 4.1.1 | las cien muestras de la práctica 4.1, semilla 244 |
| `u4_trampa_pareadas.py` | Figura 4.2 | 4.3.1 | ejemplo 4.10 |
| `u5_errores_potencia.py` | Figura 5.1 | 5.1.2 | ejemplo 5.5 |
| `u5_valor_p.py` | Figura 5.2 | 5.1.2 | ejemplo 5.5 (probabilidades exactas) |
| `u5_trampa_significancia.py` | Figura 5.3 | 5.4.2 | estudios hipotéticos con los datos del ejemplo 5.20 |
| `u6_qq_formas.py` | Figura 6.1 | 6.3.1 | cuantiles teóricos |
| `u7_regresion.py` | Figuras 7.1 y 7.3 | 7.1.1 y 7.1.4 | ejemplo 7.4 |
| `u7_trampa_extrapolacion.py` | Figura 7.2 | 7.1.3 | ejemplo 7.4 |
| `u7_anova.py` | Figura 7.4 | 7.2.2 | ejemplo 7.19 |

Las Figuras B.1 y B.2 (mapas para elegir una prueba, apéndice B.5) no tienen script: están escritas en Mermaid dentro del Markdown. `theme/mermaid-init.js` carga `src/js/mermaid.min.js` (Mermaid 11.17.2, licencia MIT) solo en las páginas que tienen diagramas.

## Convenciones

- `estilo.py` fija la tipografía, los colores, la semilla 244 de los laboratorios y el formato de salida. Todas las figuras lo importan.
- Las figuras se guardan con fondo blanco (una imagen externa no hereda los colores del tema) y con el texto como texto (`svg.fonttype = "none"`).
- En el Markdown cada figura va dentro de `<figure class="figura">` con su `<figcaption>` numerado por unidad, texto alternativo que describe lo que muestra y una referencia desde el párrafo que la usa. `theme/figuras.css` les da formato.
- Una figura simulada lo dice en su pie, con la semilla.
- Los recuadros de trampas frecuentes van dentro de `<div class="trampa">`, con una línea en blanco después de la etiqueta de apertura y antes de la de cierre para que el Markdown interior se procese. La etiqueta «Trampa frecuente» la pone `theme/figuras.css`; cada recuadro empieza con su título en negritas.
- Las figuras no resuelven los ejercicios ni las actividades del laboratorio. Por eso la Figura 6.1 usa cuantiles teóricos en lugar de las muestras simuladas de la práctica 6.4.
- No se usa notación de MathText (`$\bar{x}$`) en las etiquetas: se escriben los símbolos con caracteres Unicode (x̄, ŷ, χ², ν).
