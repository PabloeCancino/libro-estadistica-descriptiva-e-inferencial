# Ejercicios de la Unidad 5

Los ejercicios marcados con (D) piden una demostración; los marcados con (C) requieren computadora.

## Bloque A: Elementos de una prueba

1. Para cada situación, formule \\(H\_0\\) y \\(H\_1\\) y describa en palabras los errores tipo I y II: (a) un medicamento genérico debe demostrar que su concentración media no difiere de 500 mg; (b) un proceso se detiene si la proporción de defectuosos excede el 2 %; (c) un tribunal decide si un acusado es culpable.

2. Sea \\(X\_1, \dots, X\_{10}\\) una muestra de \\(\mathrm{Bernoulli}(p)\\) y la prueba que rechaza \\(H\_0 : p = 0.5\\) en favor de \\(H\_1 : p > 0.5\\) cuando \\(\sum X\_i \ge 8\\). Calcule el tamaño de la prueba y grafique su función de potencia. ¿Qué valores de \\(\alpha\\) pueden alcanzarse exactamente con regiones de la forma \\(\sum X\_i \ge c\\)?

3. (D) En el ejemplo 5.5, pruebe que la función de potencia es creciente en \\(\mu\\) y que tiende a 1 cuando \\(n \to \infty\\) para cada \\(\mu > \mu\_0\\) fijo. Se dice entonces que la prueba es **consistente**.

4. Un artículo reporta \\(p = 0.03\\) para la diferencia entre dos tratamientos, con \\(n = 20\\,000\\) por grupo y una diferencia de medias de 0.2 puntos en una escala cuya desviación estándar es 10. Comente la importancia práctica del resultado y calcule el intervalo de confianza de 95 % para la diferencia.

## Bloque B: Pruebas óptimas

5. (D) Complete la demostración del lema de Neyman-Pearson: pruebe que el conjunto \\(\\{\mathbf{x} : f\_1(\mathbf{x}) = k f\_0(\mathbf{x})\\}\\) no altera la desigualdad aunque tenga probabilidad positiva bajo \\(\theta\_1\\). *Sugerencia:* en ese conjunto el factor \\(f\_1 - kf\_0\\) vale cero.

6. Sea \\(X\\) una sola observación con densidad \\(f\_0(x) = 2x\\) bajo \\(H\_0\\) y \\(f\_1(x) = 3x^2\\) bajo \\(H\_1\\), ambas en \\((0,1)\\). Encuentre la prueba más potente de nivel 0.05 y su potencia.

7. (D) Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Poisson}(\lambda)\\). Pruebe que la familia tiene razón de verosimilitudes monótona en \\(T = \sum X\_i\\) y describa la prueba UMP de \\(H\_0 : \lambda \le \lambda\_0\\) contra \\(H\_1 : \lambda > \lambda\_0\\). Explique por qué no puede tener tamaño exactamente 0.05 en general.

8. (D) Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Unif}(0,\theta)\\). Encuentre la prueba de razón de verosimilitudes de \\(H\_0 : \theta = \theta\_0\\) contra \\(H\_1 : \theta \ne \theta\_0\\) y su región crítica de nivel \\(\alpha\\). ¿Se aplica el teorema de Wilks? Justifique.

9. (D) Pruebe que la prueba ji cuadrada para \\(H\_0 : \sigma^2 = \sigma\_0^2\\) (con \\(\mu\\) desconocida) es una prueba de razón de verosimilitudes: exprese \\(\Lambda\\) como función de \\(W = (n-1)S^2/\sigma\_0^2\\) y analice su forma.

10. (D) Para una muestra de \\(\mathrm{Exp}(\lambda)\\), encuentre \\(-2\ln\Lambda\\) para \\(H\_0 : \lambda = \lambda\_0\\) y escriba la prueba asintótica de Wilks.

## Bloque C: Pruebas para una y dos poblaciones

11. Con los datos del ejercicio 9 de la Unidad 4, pruebe al nivel 0.05 si los métodos de enseñanza difieren en su media, con la prueba combinada y con la de Welch. Calcule los valores p.

12. Un fabricante afirma que menos del 5 % de sus piezas son defectuosas. En una muestra de 300 se encontraron 21 defectuosas. Pruebe la afirmación con la prueba de puntaje y con la prueba binomial exacta. ¿Cuál es la formulación adecuada de las hipótesis?

13. (D) Pruebe que, para una tabla \\(2 \times 2\\), el cuadrado del estadístico \\(Z\\) de dos proporciones con varianza combinada coincide con el estadístico ji cuadrada de Pearson \\(\sum (O - E)^2/E\\) de la sección 6.1.

14. (C) Simule el nivel real de la prueba \\(F\\) de igualdad de varianzas, al nivel nominal 0.05, cuando ambas poblaciones son exponenciales con la misma media y \\(n\_1 = n\_2 = 20\\). Compare con la prueba de Levene.

## Bloque D: Dualidad y tamaño de muestra

15. (D) Use el teorema 5.19 para obtener el intervalo de confianza para \\(\sigma\_1^2/\sigma\_2^2\\) de la proposición 4.11 a partir de la prueba \\(F\\).

16. ¿Cuántas observaciones se necesitan para que la prueba \\(z\\) unilateral de nivel 0.01 detecte con potencia 0.95 un aumento de media de 0.3 desviaciones estándar? Compare con el tamaño para potencia 0.80.

17. (C) Un estudio piloto sugiere que la tasa de aprobación de un curso es 0.60. Se quiere detectar un aumento a 0.70 con una prueba bilateral de nivel 0.05 y potencia 0.80. Calcule el tamaño de muestra con la fórmula de la sección 5.4.2 y verifíquelo por simulación con la prueba de puntaje.
