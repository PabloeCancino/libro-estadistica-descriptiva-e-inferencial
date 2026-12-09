# Estadística Descriptiva e Inferencial — Un curso de Estadística Matemática para la Licenciatura en Matemáticas

**Autor:** Dr. Pablo Eduardo Cancino Marentes  
**Institución:** Universidad Autónoma de Nayarit, Unidad Académica de Ciencias Básicas e Ingenierías, Programa Académico de Licenciatura en Matemáticas (PALMAT).

Este repositorio contiene el texto, en formato [mdBook](https://rust-lang.github.io/mdBook/), del curso-taller *Estadística Descriptiva e Inferencial* (clave CBIMAT-244, Plan de Estudios 2024, actualización 2026) de la Licenciatura en Matemáticas de la UAN. El libro se orienta a la Estadística Matemática y continúa el libro de [Probabilidad](https://pabloecancino.github.io/libro_probabilidad/) (CBIMAT-234).

## Libro en formato mdBook

Disponible para lectura en línea en:  
**[https://pabloecancino.github.io/libro-estadistica-descriptiva-e-inferencial/](https://pabloecancino.github.io/libro-estadistica-descriptiva-e-inferencial/)**

## Estructura del libro

- **Unidad 1.** Análisis exploratorio de datos (8 h).
- **Unidad 2.** Muestras aleatorias y distribuciones muestrales (10 h).
- **Unidad 3.** Estimación puntual: momentos, máxima verosimilitud, suficiencia y cota de Cramér-Rao (11 h).
- **Unidad 4.** Estimación por intervalos (8 h).
- **Unidad 5.** Pruebas de hipótesis: Neyman-Pearson y razón de verosimilitudes (11 h).
- **Unidad 6.** Pruebas ji cuadrada y no paramétricas (8 h).
- **Unidad 7.** Modelo lineal simple e introducción al análisis de varianza (8 h).
- **Apéndices.** Resultados de Probabilidad, tabla sinóptica, guía de Python, banco de reactivos PALMAT 2024, dos apéndices formales (densidades t y F por jacobianos; independencia de la media y la varianza muestrales por cambio de variables) y bibliografía comentada.

## Cómo compilar el libro localmente

```bash
cargo install mdbook
git clone https://github.com/PabloeCancino/libro-estadistica-descriptiva-e-inferencial.git
cd libro-estadistica-descriptiva-e-inferencial
mdbook serve --open
```

El HTML compilado se genera en la carpeta `book/` (excluida del control de versiones).

## Publicación automática en GitHub Pages

El flujo `.github/workflows/deploy.yml` reconstruye y publica el libro con cada `push` a la rama `main`. Para activarlo: **Settings → Pages → Source: GitHub Actions**.

## Licencia

**[Creative Commons Atribución-NoComercial-SinDerivadas 4.0 Internacional (CC BY-NC-ND 4.0)](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es)**. Ver [LICENSE.md](LICENSE.md).

## Cómo citar

> Cancino Marentes, P. E. (2026). *Estadística Descriptiva e Inferencial: Un curso de Estadística Matemática para la Licenciatura en Matemáticas*. Manuscrito publicado como texto abierto en GitHub. Disponible en: https://pabloecancino.github.io/libro-estadistica-descriptiva-e-inferencial/
