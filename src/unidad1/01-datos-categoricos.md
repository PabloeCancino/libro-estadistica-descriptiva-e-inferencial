# 1.1 Datos categóricos

La estadística trabaja con **datos**: valores que se registran al observar ciertas características en un conjunto de individuos. Antes de describirlos conviene fijar el vocabulario.

**Definición 1.1 (Población, unidad y variable).** Una **población** es el conjunto de todos los individuos o **unidades** sobre los que se quiere obtener información. Una **variable** es una característica que se mide en cada unidad; formalmente, es una función \\(X\\) que asigna a cada unidad \\(u\\) un valor \\(X(u)\\) en un conjunto \\(\mathcal{X}\\) de valores posibles.

La naturaleza de \\(\mathcal{X}\\) determina el tipo de variable y, con él, las operaciones que tienen sentido.

**Definición 1.2 (Tipos de variables).**

1. Una variable es **categórica** (o cualitativa) si sus valores son etiquetas que clasifican a las unidades en grupos. Es **nominal** si las categorías no tienen orden (carrera, tipo de sangre) y **ordinal** si lo tienen (nivel de satisfacción, grado escolar).
2. Una variable es **cuantitativa** si sus valores son números con los que tiene sentido hacer operaciones aritméticas. Es **discreta** si \\(\mathcal{X}\\) es finito o numerable (número de hijos) y **continua** si \\(\mathcal{X}\\) es un intervalo de \\(\mathbb{R}\\) (estatura, tiempo de espera).

Codificar las categorías con números (1 = hombre, 2 = mujer) no convierte una variable nominal en cuantitativa: el promedio de esos códigos carece de significado. En una variable ordinal tiene sentido hablar de la mediana, pero no de la media, porque la distancia entre categorías consecutivas no está definida.

---

## 1.1.1 Distribución de una variable categórica

Sea \\(X\\) una variable categórica con categorías \\(c\_1, \dots, c\_k\\), observada en \\(n\\) unidades, con valores \\(x\_1, \dots, x\_n\\).

**Definición 1.3 (Frecuencias).** La **frecuencia absoluta** de la categoría \\(c\_j\\) es

\\[
n\_j = \\#\\{ i \in \\{1, \dots, n\\} : x\_i = c\_j \\},
\\]

y su **frecuencia relativa** es \\(f\_j = n\_j / n\\). La **distribución** de \\(X\\) en los datos es la lista de categorías con sus frecuencias. La **moda** es la categoría de mayor frecuencia.

Evidentemente \\(\sum\_{j=1}^{k} n\_j = n\\) y \\(\sum\_{j=1}^{k} f\_j = 1\\). La relación con la probabilidad es más estrecha de lo que parece.

**Proposición 1.4 (Distribución empírica).** Para cada \\(A \subseteq \mathcal{X} = \\{c\_1, \dots, c\_k\\}\\) defínase

\\[
P\_n(A) = \frac{1}{n}\\, \\#\\{ i : x\_i \in A \\} = \sum\_{j : c\_j \in A} f\_j .
\\]

Entonces \\(P\_n\\) es una medida de probabilidad sobre \\((\mathcal{X}, 2^{\mathcal{X}})\\).

*Demostración.* Se tiene \\(P\_n(A) \ge 0\\) y \\(P\_n(\mathcal{X}) = \sum\_j f\_j = 1\\). Si \\(A\\) y \\(B\\) son disjuntos, ninguna observación cae en ambos, de modo que \\(\\#\\{i : x\_i \in A \cup B\\} = \\#\\{i : x\_i \in A\\} + \\#\\{i : x\_i \in B\\}\\), y por tanto \\(P\_n(A \cup B) = P\_n(A) + P\_n(B)\\). Como \\(\mathcal{X}\\) es finito, la aditividad finita basta. \\(\blacksquare\\)

\\(P\_n\\) se llama **distribución empírica** de los datos. Equivale a elegir al azar una de las \\(n\\) unidades, con la misma probabilidad para todas, y observar su valor. Esta idea reaparece en toda la inferencia: la distribución empírica es el retrato que los datos ofrecen de la distribución de la población.

**Ejemplo 1.5.** En una encuesta a \\(n = 200\\) estudiantes de la Unidad Académica (datos ilustrativos) se preguntó el medio de transporte habitual:

| Transporte | Camión | Automóvil | Bicicleta | A pie | Total |
|---|---|---|---|---|---|
| \\(n\_j\\) | 92 | 54 | 18 | 36 | 200 |
| \\(f\_j\\) | 0.46 | 0.27 | 0.09 | 0.18 | 1.00 |

La moda es «camión». La probabilidad empírica de no usar vehículo motorizado es \\(P\_n(\\{\text{bicicleta}, \text{a pie}\\}) = 0.09 + 0.18 = 0.27\\).

---

## 1.1.2 Tablas de contingencia y distribuciones marginales y condicionales

Cuando en cada unidad se observan dos variables categóricas, \\(X\\) con categorías \\(a\_1, \dots, a\_r\\) y \\(Y\\) con categorías \\(b\_1, \dots, b\_s\\), los datos se resumen en una tabla de doble entrada.

**Definición 1.6 (Tabla de contingencia).** La **tabla de contingencia** \\(r \times s\\) de \\((X, Y)\\) tiene en la celda \\((j, l)\\) la frecuencia conjunta

\\[
n\_{jl} = \\#\\{ i : x\_i = a\_j, \ y\_i = b\_l \\}.
\\]

Los totales por renglón y por columna,

\\[
n\_{j\cdot} = \sum\_{l=1}^{s} n\_{jl}, \qquad n\_{\cdot l} = \sum\_{j=1}^{r} n\_{jl},
\\]

forman las **distribuciones marginales** de \\(X\\) y de \\(Y\\). La **distribución condicional** de \\(Y\\) dado \\(X = a\_j\\) es

\\[
f\_{l \mid j} = \frac{n\_{jl}}{n\_{j\cdot}}, \qquad l = 1, \dots, s,
\\]

definida cuando \\(n\_{j\cdot} > 0\\).

Con la distribución empírica, \\(f\_{l \mid j} = P\_n(Y = b\_l \mid X = a\_j)\\) es exactamente la probabilidad condicional del libro de Probabilidad (Unidad 2). Comparar las distribuciones condicionales de \\(Y\\) en los distintos renglones es la manera natural de estudiar si \\(Y\\) se asocia con \\(X\\).

**Proposición 1.7 (Independencia empírica).** Son equivalentes:

1. \\(f\_{jl} = f\_{j\cdot}\\, f\_{\cdot l}\\) para todo \\(j, l\\), donde \\(f\_{jl} = n\_{jl}/n\\), \\(f\_{j\cdot} = n\_{j\cdot}/n\\) y \\(f\_{\cdot l} = n\_{\cdot l}/n\\).
2. Todas las distribuciones condicionales de \\(Y\\) dado \\(X = a\_j\\) (con \\(n\_{j\cdot} > 0\\)) coinciden con la distribución marginal de \\(Y\\).

*Demostración.* Si se cumple (1), entonces \\(f\_{l \mid j} = f\_{jl}/f\_{j\cdot} = f\_{\cdot l}\\). Recíprocamente, si \\(f\_{l \mid j} = f\_{\cdot l}\\) para todo \\(j\\) con \\(n\_{j\cdot} > 0\\), multiplicando por \\(f\_{j\cdot}\\) se obtiene (1); si \\(n\_{j\cdot} = 0\\), ambos lados de (1) valen cero. \\(\blacksquare\\)

En datos reales la igualdad exacta casi nunca ocurre. Decidir si las diferencias observadas son demasiado grandes para atribuirlas al azar es el problema de la prueba ji cuadrada de independencia (sección 6.1).

**Ejemplo 1.8 (Paradoja de Simpson).** Charig y colaboradores (1986) compararon dos tratamientos para cálculos renales: cirugía abierta (A) y nefrolitotomía percutánea (B). La tabla registra los éxitos según el tamaño del cálculo:

| | Cálculo pequeño | Cálculo grande | Total |
|---|---|---|---|
| Tratamiento A | 81/87 (93.1 %) | 192/263 (73.0 %) | 273/350 (78.0 %) |
| Tratamiento B | 234/270 (86.7 %) | 55/80 (68.8 %) | 289/350 (82.6 %) |

En cada grupo de tamaño, A tiene mayor proporción de éxito; en el total, la mayor es la de B. La explicación es aritmética. Para cada tratamiento, la proporción total es un promedio ponderado de las proporciones por grupo:

\\[
\hat{p}\_A = \frac{87}{350}(0.931) + \frac{263}{350}(0.730), \qquad \hat{p}\_B = \frac{270}{350}(0.867) + \frac{80}{350}(0.688).
\\]

El tratamiento A se aplicó sobre todo a cálculos grandes, que son los casos difíciles, y B sobre todo a cálculos pequeños. Los pesos distintos invierten la comparación. El tamaño del cálculo es una **variable de confusión**: se asocia tanto con el tratamiento como con el resultado. La sección 1.4 retoma el problema desde el diseño del estudio.

**Proposición 1.9.** Sean \\(p\_1 > p\_2\\) y \\(q\_1 > q\_2\\) números en \\([0,1]\\), y sean \\(w, v \in [0,1]\\). Si \\(w = v\\), entonces \\(w p\_1 + (1-w) p\_2 > v q\_1 + (1-v) q\_2\\) siempre que \\(p\_1 > q\_1\\) y \\(p\_2 > q\_2\\). En cambio, si \\(w \neq v\\) la desigualdad puede invertirse.

*Demostración.* Con \\(w = v\\), la diferencia es \\(w(p\_1 - q\_1) + (1-w)(p\_2 - q\_2) > 0\\), suma de términos no negativos con al menos uno positivo. El ejemplo 1.8 muestra la inversión cuando \\(w = 87/350\\) y \\(v = 270/350\\). \\(\blacksquare\\)

La paradoja de Simpson, por tanto, solo puede aparecer cuando los grupos que se comparan tienen composiciones distintas respecto a la tercera variable.

---

## 1.1.3 Gráficas de barras y de mosaico

La **gráfica de barras** representa la distribución de una variable categórica con una barra por categoría, de altura \\(n\_j\\) o \\(f\_j\\). Las barras se separan para indicar que el eje horizontal no es numérico. En variables nominales conviene ordenar las barras por frecuencia; en ordinales se respeta el orden natural.

Para dos variables se usan barras agrupadas o apiladas. Si se quiere comparar distribuciones condicionales, las barras apiladas al 100 % (cada renglón de la tabla suma 1) son más claras que las frecuencias absolutas, porque eliminan el efecto de los distintos tamaños de grupo.

La **gráfica de mosaico** representa la tabla de contingencia completa. Se divide un cuadrado unitario en franjas verticales de ancho \\(f\_{j\cdot}\\), una por categoría de \\(X\\); cada franja se divide en rectángulos de altura \\(f\_{l \mid j}\\). El área del rectángulo \\((j, l)\\) es

\\[
f\_{j\cdot} \cdot f\_{l \mid j} = f\_{jl},
\\]

la frecuencia relativa conjunta. Por la proposición 1.7, si \\(X\\) y \\(Y\\) son empíricamente independientes, las divisiones horizontales quedan alineadas de una franja a otra; los desplazamientos visibles señalan asociación.

La Figura 1.1 aplica la construcción a los datos del ejemplo 1.8. En el mosaico de la tabla agregada, la franja de éxito es un poco más alta en el tratamiento B, que con estos totales parece el mejor. El panel derecho separa los casos por tamaño del cálculo, y la comparación se invierte en cada grupo: es la paradoja de Simpson vista en una sola imagen.

<figure class="figura">
<img src="../img/unidad1/mosaico-simpson.svg" alt="Izquierda: mosaico con dos franjas del mismo ancho, una por tratamiento, divididas en éxito y fracaso; A tiene 273 éxitos (78.0 %) y 77 fracasos, B tiene 289 éxitos (82.6 %) y 61 fracasos. Derecha: porcentaje de éxito por tratamiento. Con cálculo pequeño, A 93.1 y B 86.7; con cálculo grande, A 73.0 y B 68.8; en el total, A 78.0 y B 82.6." width="760">
<figcaption><strong>Figura 1.1.</strong> Datos de Charig et al. (1986). Izquierda: gráfica de mosaico de la tabla agregada; el área de cada rectángulo es la frecuencia relativa conjunta. Derecha: porcentaje de éxito de cada tratamiento por tamaño del cálculo y en total. Generada con <code>graficas/u1_mosaico_simpson.py</code>.</figcaption>
</figure>

```python
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.graphics.mosaicplot import mosaic

# Datos de Charig et al. (1986), agregados por tratamiento y resultado
tabla = {("A", "éxito"): 273, ("A", "fracaso"): 77,
         ("B", "éxito"): 289, ("B", "fracaso"): 61}

fig, ax = plt.subplots(figsize=(5, 4))
mosaic(tabla, ax=ax, gap=0.02)
ax.set_title("Resultado según tratamiento")
plt.show()

# Distribuciones condicionales del resultado por tratamiento
df = pd.DataFrame({"éxito": [273, 289], "fracaso": [77, 61]}, index=["A", "B"])
print(df.div(df.sum(axis=1), axis=0).round(3))
```
