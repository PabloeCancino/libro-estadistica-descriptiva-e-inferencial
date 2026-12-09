# Ejercicios de la Unidad 4

Los ejercicios marcados con (D) piden una demostración; los marcados con (C) requieren computadora.

## Bloque A: Pivotes e interpretación

1. Un informe dice: «el intervalo de 95 % para la estatura media es [165.2, 169.8] cm, de modo que hay una probabilidad de 0.95 de que la media esté en ese intervalo». Explique qué es incorrecto y redacte una interpretación correcta.

2. (D) Sea \\(X\_1, \dots, X\_n\\) una muestra de la densidad \\(f(x;\theta) = e^{-(x-\theta)}\\), \\(x > \theta\\). Pruebe que \\(Q = n(X\_{(1)} - \theta)\\) es un pivote con distribución \\(\mathrm{Exp}(1)\\) y construya con él un intervalo de confianza de nivel \\(1-\alpha\\) para \\(\theta\\).

3. (D) En el ejemplo 4.4, pruebe que entre todos los intervalos \\([X\_{(n)}/b,\ X\_{(n)}/a]\\) con \\(0 < a < b \le 1\\) y \\(b^n - a^n = 1 - \alpha\\), el más corto es el de \\(b = 1\\).

4. (D) Sea \\(Q\\) un pivote con densidad continua, simétrica respecto al cero y estrictamente decreciente en \\((0,\infty)\\). Pruebe que, entre todos los pares \\(a < b\\) con \\(\mathbb{P}(a \le Q \le b) = 1-\alpha\\), el que minimiza \\(b - a\\) es \\(a = -b\\).

## Bloque B: Una población

5. Una muestra de 12 baterías dio una duración media de 41.3 horas con desviación estándar 3.8 horas. Suponiendo normalidad, construya intervalos de 90 % y 99 % para la duración media y un intervalo de 95 % para la desviación estándar.

6. (C) Con los datos del ejemplo 4.6, calcule una cota inferior de confianza de 95 % para la resistencia media. Compárela con el extremo inferior del intervalo bilateral y explique la diferencia.

7. (D) Deduzca la fórmula del intervalo de Wilson resolviendo la desigualdad cuadrática \\((\hat{p} - p)^2 \le z^2 p(1-p)/n\\), y pruebe que su centro es un promedio ponderado de \\(\hat{p}\\) y \\(1/2\\).

8. En una muestra de 200 piezas se encontraron 0 defectuosas. Calcule los intervalos de Wald y de Wilson de 95 % para la proporción de defectuosas. Pruebe además que, con \\(y = 0\\), el intervalo de Clopper-Pearson unilateral de 95 % es \\([0,\ 1 - 0.05^{1/n}]\\), y verifique la «regla del 3»: \\(1 - 0.05^{1/n} \approx 3/n\\).

## Bloque C: Dos poblaciones

9. Dos métodos de enseñanza se aplicaron a grupos independientes. Grupo A: \\(n\_1 = 15\\), \\(\bar{x} = 78.2\\), \\(s\_1 = 8.1\\). Grupo B: \\(n\_2 = 12\\), \\(\bar{y} = 72.5\\), \\(s\_2 = 11.4\\). Construya los intervalos de 95 % combinado y de Welch para \\(\mu\_1 - \mu\_2\\). ¿Cambian las conclusiones?

10. (D) Pruebe que, si \\(n\_1 = n\_2\\), los estadísticos combinado y de Welch coinciden (aunque no sus grados de libertad). Pruebe también que los grados de libertad de Welch están entre \\(\min(n\_1, n\_2) - 1\\) y \\(n\_1 + n\_2 - 2\\).

11. (D) Sean \\((X\_i, Y\_i)\\) pares con \\(\mathrm{Var}(X\_i) = \mathrm{Var}(Y\_i) = \sigma^2\\) y correlación \\(\rho\\). Calcule la razón entre la varianza de \\(\overline{D}\\) (diseño pareado con \\(n\\) pares) y la de \\(\overline{X} - \overline{Y}\\) con dos muestras independientes de tamaño \\(n\\). ¿Para qué valores de \\(\rho\\) conviene emparejar?

12. Con los datos del ejemplo 4.10, construya un intervalo de 95 % para el cociente de varianzas de los tiempos antes y después. ¿Es razonable suponer que la variabilidad no cambió?

13. En una encuesta, 312 de 600 mujeres y 251 de 550 hombres apoyan una propuesta. Construya un intervalo de 95 % para la diferencia de proporciones, con el método de Wald y con la corrección de Agresti-Caffo.

## Bloque D: Intervalos asintóticos y tamaño de muestra

14. (D) Para una muestra de \\(\mathrm{Poisson}(\lambda)\\), use la transformación estabilizadora de la varianza del ejercicio 16 de la Unidad 2 para construir un intervalo asintótico para \\(\lambda\\), y compárelo con el de Wald del ejemplo 4.14.

15. (D) Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Geom}(p)\\) (ejercicio 2 de la Unidad 3). Construya el intervalo de Wald para \\(p\\) basado en el EMV y la información de Fisher.

16. ¿Qué tamaño de muestra se necesita para estimar la estatura media de los estudiantes de la Unidad Académica con un margen de error de 1 cm y 95 % de confianza, si se sabe que las estaturas varían aproximadamente entre 150 y 190 cm? ¿Y si la población tiene 1500 estudiantes?

17. (C) Escriba una función que reciba \\(E\\), \\(\alpha\\) y una estimación \\(\tilde{\sigma}\\), y devuelva el menor \\(n\\) tal que \\(t\_{\alpha/2,n-1}\tilde{\sigma}/\sqrt{n} \le E\\). Compare con la fórmula basada en \\(z\_{\alpha/2}\\) para \\(E/\tilde{\sigma} = 0.5,\ 0.25,\ 0.1\\).
