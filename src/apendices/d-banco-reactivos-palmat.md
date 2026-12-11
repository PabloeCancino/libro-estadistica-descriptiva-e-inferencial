# D. Banco de reactivos institucionales resueltos (PALMAT 2024)

Este apéndice resuelve los reactivos de la UA CBIMAT-244 que forman parte del banco institucional del Plan de Estudios 2024 de la Licenciatura en Matemáticas (PALMAT) de la Universidad Autónoma de Nayarit, en su versión actualizada de diciembre de 2026. El banco tiene dos partes:

- **Versión 1** (reactivos EST): siete reactivos, uno por unidad, de conocimiento y aplicación directa.
- **Versión 2** (reactivos EST2): diez reactivos de los niveles 3 a 5 de la taxonomía de Bloom (aplicar, analizar, evaluar), distribuidos según el peso de cada unidad en el programa.

Para cada reactivo se da el enunciado, la opción correcta, una solución que remite a la sección del libro donde se estudia el tema y un análisis de los distractores, es decir, del error de razonamiento que lleva a cada opción incorrecta. Conviene intentar cada reactivo antes de leer su solución.

---

## Versión 1

### D.1 Reactivo EST-U1-01: Varianza muestral

Para los datos \\(\\{2, 4, 4, 4, 5, 5, 7, 9\\}\\), ¿cuánto vale la varianza muestral \\(s^2\\)?

- **A) \\(32/7 \approx 4.57\\)** *(correcta)*
- B) \\(4\\)
- C) \\(27/7\\)
- D) \\(\sqrt{32/7}\\)

**Solución.** Por la definición 1.15, \\(s^2 = \frac{1}{n-1}\sum (x\_i - \bar{x})^2\\). Aquí \\(n = 8\\) y \\(\bar{x} = 40/8 = 5\\), y las desviaciones al cuadrado son \\(9, 1, 1, 1, 0, 0, 4, 16\\), que suman 32. Entonces \\(s^2 = 32/7\\).

**Distractores.** B) es la varianza con divisor \\(n\\) (el EMV de \\(\sigma^2\\) en el modelo normal, ejemplo 3.18). C) resulta de un error aritmético en el primer sumando. D) es la desviación estándar \\(s\\), no la varianza.

*Dónde se estudia:* sección 1.2.2.

---

### D.2 Reactivo EST-U2-01: Distribución de la varianza muestral

Sea \\(X\_1, \dots, X\_{10}\\) una muestra aleatoria de \\(\mathcal{N}(\mu, \sigma^2)\\). ¿Qué distribución tiene \\(9S^2/\sigma^2\\)?

- **A) \\(\chi^2\_9\\)** *(correcta)*
- B) \\(\chi^2\_{10}\\)
- C) \\(t\_9\\)
- D) \\(\mathcal{N}(0,1)\\)

**Solución.** Por el teorema 2.14, \\((n-1)S^2/\sigma^2 \sim \chi^2\_{n-1}\\); con \\(n = 10\\) se obtiene \\(\chi^2\_9\\).

**Distractores.** B) sería la distribución de \\(\sum (X\_i - \mu)^2/\sigma^2\\), con la media poblacional; al sustituir \\(\mu\\) por \\(\overline{X}\\) se pierde un grado de libertad, porque las desviaciones \\(X\_i - \overline{X}\\) suman cero (la demostración del teorema 2.14 lo hace visible). C) es la distribución del estadístico \\(T\\) del corolario 2.16. D) es imposible: \\(S^2 \ge 0\\) y su distribución es asimétrica.

*Dónde se estudia:* sección 2.2.2.

---

### D.3 Reactivo EST-U3-01: Máxima verosimilitud

Sea \\(X\_1, \dots, X\_n\\) una muestra de una exponencial con densidad \\(f(x) = \lambda e^{-\lambda x}\\), \\(x > 0\\). ¿Cuál es el estimador de máxima verosimilitud de \\(\lambda\\)?

- **A) \\(\hat{\lambda} = 1/\overline{X}\\)** *(correcta)*
- B) \\(\hat{\lambda} = \overline{X}\\)
- C) \\(\hat{\lambda} = 1/S^2\\)
- D) \\(\hat{\lambda} = \sum X\_i\\)

**Solución.** La log-verosimilitud es \\(\ell(\lambda) = n\ln\lambda - \lambda\sum x\_i\\), con \\(\ell'(\lambda) = n/\lambda - \sum x\_i\\) y \\(\ell''(\lambda) = -n/\lambda^2 < 0\\). El único punto crítico, \\(\hat{\lambda} = n/\sum x\_i = 1/\bar{x}\\), es el máximo (ejemplo 3.10).

**Distractores.** B) estima la media \\(1/\lambda\\), no la tasa; por la invariancia del EMV, \\(\overline{X}\\) es el EMV de \\(1/\lambda\\). C) no proviene de la verosimilitud. D) resulta de despejar mal la ecuación de verosimilitud.

*Dónde se estudia:* sección 3.1.2.

---

### D.4 Reactivo EST-U4-01: Intervalo con varianza conocida

En una muestra de una población normal con \\(\sigma = 8\\) conocida se obtuvo \\(\bar{x} = 50\\) con \\(n = 16\\). ¿Cuál es el intervalo de confianza de 95 % para \\(\mu\\)?

- **A) \\((46.08,\ 53.92)\\)** *(correcta)*
- B) \\((34.32,\ 65.68)\\)
- C) \\((49.02,\ 50.98)\\)
- D) \\((42,\ 58)\\)

**Solución.** El intervalo es \\(\bar{x} \pm z\_{0.025}\\,\sigma/\sqrt{n} = 50 \pm 1.96 \cdot 8/4 = 50 \pm 3.92\\) (proposición 4.5). La normalidad de la población hace exacto el nivel de 95 %; sin ella, con \\(n = 16\\) el intervalo sería solo aproximado.

**Distractores.** B) usa \\(\sigma\\) en lugar del error estándar \\(\sigma/\sqrt{n}\\). C) divide entre \\(n\\) en lugar de \\(\sqrt{n}\\). D) usa \\(\pm\sigma\\) sin valor crítico.

*Dónde se estudia:* sección 4.2.1.

---

### D.5 Reactivo EST-U5-01: Error tipo I

En una prueba de hipótesis, el error tipo I consiste en:

- **A) Rechazar \\(H\_0\\) cuando \\(H\_0\\) es verdadera** *(correcta)*
- B) No rechazar \\(H\_0\\) cuando \\(H\_0\\) es falsa
- C) Rechazar \\(H\_0\\) cuando \\(H\_0\\) es falsa
- D) Aceptar \\(H\_1\\) cuando el valor \\(p\\) es grande

**Solución.** Es la definición de la sección 5.1. Su probabilidad, calculada en \\(\Theta\_0\\), es la función de potencia restringida a la hipótesis nula, y su supremo es el tamaño de la prueba (definición 5.4).

**Distractores.** B) es el error tipo II. C) es una decisión correcta, cuya probabilidad es la potencia. D) describe una regla equivocada: un valor \\(p\\) grande no lleva a rechazar \\(H\_0\\).

*Dónde se estudia:* sección 5.1.

---

### D.6 Reactivo EST-U6-01: Grados de libertad en tablas de contingencia

En una prueba ji cuadrada de independencia para una tabla de \\(3 \times 4\\), ¿cuántos grados de libertad tiene el estadístico?

- **A) \\(6\\)** *(correcta)*
- B) \\(12\\)
- C) \\(11\\)
- D) \\(7\\)

**Solución.** Los grados de libertad son \\((r-1)(c-1) = 2 \cdot 3 = 6\\). Se obtienen como la diferencia entre los parámetros libres de la alternativa (\\(rc - 1 = 11\\)) y los de la hipótesis de independencia (\\((r - 1) + (c - 1) = 5\\)), según la regla de la sección 6.1.2.

**Distractores.** B) es el número de celdas. C) son los parámetros libres de la alternativa, sin restar los de \\(H\_0\\). D) es una combinación sin fundamento de \\(r\\) y \\(c\\).

*Dónde se estudia:* sección 6.1.2.

---

### D.7 Reactivo EST-U7-01: Pendiente de mínimos cuadrados

En una regresión lineal simple se obtuvo \\(S\_{xy} = 24\\) y \\(S\_{xx} = 8\\). ¿Cuál es la pendiente estimada \\(\hat{\beta}\_1\\)?

- **A) \\(3\\)** *(correcta)*
- B) \\(1/3\\)
- C) \\(192\\)
- D) \\(16\\)

**Solución.** Por la proposición 7.2, \\(\hat{\beta}\_1 = S\_{xy}/S\_{xx} = 24/8 = 3\\).

**Distractores.** B) invierte el cociente, \\(S\_{xx}/S\_{xy}\\). La pendiente de la regresión de \\(x\\) sobre \\(y\\) es \\(S\_{xy}/S\_{yy}\\), y coincide con \\(1/3\\) solo si \\(S\_{yy} = S\_{xy}^2/S\_{xx} = 72\\), es decir, si \\(r^2 = 1\\) y los puntos están sobre una recta. C) multiplica. D) resta.

*Dónde se estudia:* sección 7.1.1.

---

## Versión 2 (niveles de Bloom 3 a 5)

### D.8 Reactivo EST2-U1-01 [Analizar]: Media o mediana

Analice en qué situación la mediana es preferible a la media como medida de tendencia central.

- **A) Cuando la distribución es asimétrica o tiene valores atípicos, porque la mediana es resistente a ellos y la media no** *(correcta)*
- B) Siempre que la muestra sea grande
- C) Cuando la variable es nominal
- D) Cuando todos los datos son iguales

**Solución.** Un solo valor extremo puede llevar la media a cualquier valor, mientras que para llevar la mediana arbitrariamente lejos hay que alterar cerca de la mitad de los datos (su punto de ruptura es \\(1/2\\)); cambiar unos pocos valores puede moverla, pero solo dentro del rango de los datos centrales. El teorema 1.14 explica la diferencia: la media minimiza la suma de cuadrados de las desviaciones, que da gran peso a los valores alejados, y la mediana minimiza la suma de los valores absolutos.

**Distractores.** B) Con muestras grandes de poblaciones simétricas y de colas ligeras, la media es más eficiente: en la normal, la eficiencia relativa de la mediana frente a la media es \\(2/\pi \approx 0.64\\) (sección 3.3.3). C) Con variables nominales no hay orden, y la mediana no está definida; se usa la moda. D) Con datos iguales ambas coinciden.

*Dónde se estudia:* secciones 1.2.2 y 1.2.3.

---

### D.9 Reactivo EST2-U1-02 [Aplicar]: Transformación lineal

Una variable tiene media \\(\bar{x} = 10\\) y desviación estándar \\(s\_x = 4\\). Se aplica la transformación \\(Y = 2X + 3\\). ¿Cuáles son \\(\bar{y}\\) y \\(s\_y\\)?

- **A) \\(\bar{y} = 23\\) y \\(s\_y = 8\\)** *(correcta)*
- B) \\(\bar{y} = 23\\) y \\(s\_y = 11\\)
- C) \\(\bar{y} = 20\\) y \\(s\_y = 8\\)
- D) \\(\bar{y} = 23\\) y \\(s\_y = 16\\)

**Solución.** Por la proposición 1.24, \\(\bar{y} = a + b\bar{x} = 3 + 20 = 23\\) y \\(s\_y = \lvert b \rvert s\_x = 8\\).

**Distractores.** B) aplica la traslación a la dispersión, que no cambia al sumar una constante. C) olvida sumar 3 a la media. D) multiplica por \\(b^2\\), que es la regla de la varianza, no de la desviación estándar.

*Dónde se estudia:* sección 1.2.4.

---

### D.10 Reactivo EST2-U2-01 [Aplicar]: Aproximación normal para la media

Para muestras de tamaño \\(n = 36\\) de una población con \\(\mu = 70\\) y \\(\sigma = 12\\), calcule aproximadamente \\(\mathbb{P}(\overline{X} > 72)\\).

- **A) \\(z = (72 - 70)/(12/6) = 1\\); \\(\mathbb{P}(Z > 1) \approx 0.1587\\)** *(correcta)*
- B) \\(\mathbb{P}(Z > 1/6) \approx 0.434\\)
- C) \\(0.5\\)
- D) \\(\mathbb{P}(Z > 6) \approx 0\\)

**Solución.** Por el teorema central del límite, \\(\overline{X}\\) es aproximadamente \\(\mathcal{N}(70,\\, 12^2/36)\\), con error estándar \\(2\\). Entonces \\(\mathbb{P}(\overline{X} > 72) \approx \mathbb{P}(Z > 1) = 0.1587\\).

**Distractores.** B) estandariza con \\(\sigma\\) en lugar de \\(\sigma/\sqrt{n}\\), como si se tratara de una sola observación. C) sería correcto solo si la media poblacional fuera 72. D) divide entre \\(\sigma/n\\).

*Dónde se estudia:* sección 2.4.1.

---

### D.11 Reactivo EST2-U2-02 [Analizar]: Origen de la distribución t

Analice por qué \\(T = (\overline{X} - \mu)/(S/\sqrt{n})\\) tiene distribución \\(t\_{n-1}\\) cuando la muestra proviene de una población normal.

- **A) Porque \\(T = Z/\sqrt{V/(n-1)}\\) con \\(Z \sim \mathcal{N}(0,1)\\), \\(V = (n-1)S^2/\sigma^2 \sim \chi^2\_{n-1}\\), y \\(Z\\) y \\(V\\) son independientes, ya que \\(\overline{X}\\) y \\(S^2\\) lo son** *(correcta)*
- B) Porque el teorema central del límite garantiza la distribución \\(t\\)
- C) Porque \\(S\\) es un estimador insesgado de \\(\sigma\\)
- D) Porque \\(\overline{X}\\) y \\(S\\) tienen siempre la misma distribución

**Solución.** Es la demostración del corolario 2.16. Las tres piezas vienen del teorema 2.14, y la definición 2.9 de la distribución \\(t\\) hace el resto. La independencia de \\(\overline{X}\\) y \\(S^2\\) es la pieza decisiva, y es exclusiva de la población normal.

**Distractores.** B) El teorema central del límite conduce a la normal, y solo de manera asintótica (teorema 2.26). C) \\(S\\) no es insesgado para \\(\sigma\\) (por la desigualdad de Jensen, \\(\mathbb{E}[S] < \sigma\\)), y además el sesgo no determina la distribución. D) es falso.

*Dónde se estudia:* sección 2.2.3; el apéndice F da demostraciones alternativas de la independencia.

---

### D.12 Reactivo EST2-U3-01 [Analizar]: Insesgamiento y consistencia

Analice la diferencia entre un estimador insesgado y uno consistente.

- **A) Insesgado: \\(\mathbb{E}[\hat{\theta}] = \theta\\) para todo \\(n\\). Consistente: \\(\hat{\theta} \to \theta\\) en probabilidad cuando \\(n \to \infty\\). Hay estimadores sesgados pero consistentes, como \\(\hat{\sigma}^2 = \frac{1}{n}\sum (X\_i - \overline{X})^2\\)** *(correcta)*
- B) Son sinónimos
- C) Todo estimador consistente es insesgado
- D) Todo estimador insesgado es consistente

**Solución.** Las definiciones 3.16 y 3.20 describen propiedades distintas: la primera, del promedio del estimador para cada \\(n\\); la segunda, de su comportamiento cuando \\(n\\) crece. El estimador \\(\hat{\sigma}^2\\) tiene sesgo \\(-\sigma^2/n\\). Si la población tiene cuarto momento finito (por ejemplo, si es normal), su ECM tiende a cero y es consistente por el teorema 3.21. Con varianza finita basta la ley de los grandes números: \\(\hat{\sigma}^2 = \frac{1}{n}\sum X\_i^2 - \overline{X}^2 \to \mathbb{E}[X^2] - \mu^2 = \sigma^2\\) en probabilidad.

**Distractores.** B) y C) se refutan con \\(\hat{\sigma}^2\\). D) se refuta con \\(\hat{\mu} = X\_1\\), que es insesgado para \\(\mu\\) pero tiene la misma distribución para todo \\(n\\) y no converge.

*Dónde se estudia:* secciones 3.2.1 y 3.2.2.

---

### D.13 Reactivo EST2-U3-02 [Evaluar]: Cota de Cramér-Rao en el modelo de Poisson

Para una muestra de una Poisson\\((\lambda)\\), evalúe la afirmación: «Existe un estimador insesgado de \\(\lambda\\) con varianza menor que \\(\lambda/n\\)».

- **A) Falsa. La información de Fisher es \\(I(\lambda) = 1/\lambda\\), así que la cota de Cramér-Rao es \\(\lambda/n\\); \\(\overline{X}\\) la alcanza y ningún estimador insesgado puede tener varianza menor** *(correcta)*
- B) Verdadera: la mediana muestral tiene menor varianza
- C) Verdadera si \\(n\\) es grande
- D) No puede evaluarse sin conocer \\(\lambda\\)

**Solución.** Con \\(\ln f(x;\lambda) = -\lambda + x\ln\lambda - \ln x!\\), la función puntaje es \\(x/\lambda - 1\\), cuya varianza es \\(\mathrm{Var}(X)/\lambda^2 = 1/\lambda\\). El modelo cumple las condiciones de regularidad, y por el teorema 3.31 todo estimador insesgado de \\(\lambda\\) tiene varianza al menos \\(1/(nI(\lambda)) = \lambda/n\\). Como \\(\mathrm{Var}(\overline{X}) = \lambda/n\\), el estimador \\(\overline{X}\\) es eficiente.

**Distractores.** B) La mediana ni siquiera es insesgada para \\(\lambda\\) en este modelo, y en todo caso la cota no admite excepciones. C) La cota vale para cada \\(n\\). D) La afirmación debe valer para cada \\(\lambda\\), y la cota se compara valor por valor.

*Dónde se estudia:* secciones 3.3.2 y 3.3.3.

---

### D.14 Reactivo EST2-U4-01 [Aplicar]: Intervalo t

Construya el intervalo de confianza de 95 % para \\(\mu\\) con \\(\bar{x} = 45\\), \\(s = 10\\) y \\(n = 25\\) (población normal).

- **A) \\(45 \pm 2.064 \cdot 10/5 = (40.87,\ 49.13)\\)** *(correcta)*
- B) \\(45 \pm 1.96 \cdot 10/5\\)
- C) \\(45 \pm 2.064 \cdot 10/25\\)
- D) \\(45 \pm 10\\)

**Solución.** Con \\(\sigma\\) desconocida y población normal, el pivote es \\(T \sim t\_{24}\\) (corolario 2.16), y el intervalo es \\(\bar{x} \pm t\_{0.025,24}\\, s/\sqrt{n} = 45 \pm 2.064 \cdot 2 = 45 \pm 4.13\\).

**Distractores.** B) usa el valor crítico normal; con \\(n = 25\\) la diferencia es pequeña (el intervalo correcto es 5 % más ancho), pero el intervalo de B) no tiene nivel exacto 95 %. C) divide \\(s\\) entre \\(n\\). D) omite el valor crítico y el error estándar.

*Dónde se estudia:* sección 4.2.1.

---

### D.15 Reactivo EST2-U5-01 [Analizar]: Prueba más potente para una media normal

Para \\(X\_1, \dots, X\_n\\) de \\(\mathcal{N}(\mu, \sigma^2)\\) con \\(\sigma\\) conocida, analice la forma de la prueba más potente de \\(H\_0 : \mu = \mu\_0\\) contra \\(H\_1 : \mu = \mu\_1\\), con \\(\mu\_1 > \mu\_0\\).

- **A) Por el lema de Neyman-Pearson, la razón de verosimilitudes es creciente en \\(\bar{x}\\), así que se rechaza \\(H\_0\\) cuando \\(\bar{x} > c\\), con \\(c\\) fijado por \\(\alpha\\)** *(correcta)*
- B) Se rechaza cuando \\(\bar{x} < c\\)
- C) Se rechaza cuando \\(\lvert \bar{x} - \mu\_0 \rvert > c\\)
- D) Se rechaza cuando \\(S^2 > c\\)

**Solución.** Es el ejemplo 5.10. La razón

\\[
\frac{f\_1(\mathbf{x})}{f\_0(\mathbf{x})} = \exp\Big(\frac{n(\mu\_1 - \mu\_0)}{\sigma^2}\\,\bar{x} - \frac{n(\mu\_1^2 - \mu\_0^2)}{2\sigma^2}\Big)
\\]

es creciente en \\(\bar{x}\\) cuando \\(\mu\_1 > \mu\_0\\), de modo que la región \\(\\{f\_1 > k f\_0\\}\\) del teorema 5.9 es \\(\\{\bar{x} > c\\}\\), con \\(c = \mu\_0 + z\_\alpha\\,\sigma/\sqrt{n}\\). Como la región no depende de \\(\mu\_1\\), la prueba es además uniformemente más potente contra \\(\mu > \mu\_0\\).

**Distractores.** B) invierte el sentido: valores pequeños de \\(\bar{x}\\) apoyan a \\(H\_0\\). C) es la prueba bilateral, que tiene menos potencia contra una alternativa unilateral. D) se refiere a la varianza, que no está en cuestión.

*Dónde se estudia:* sección 5.2.1.

---

### D.16 Reactivo EST2-U6-01 [Aplicar]: Grados de libertad con parámetros estimados

Se quiere probar si unos datos agrupados en 6 clases provienen de una Poisson, estimando \\(\lambda\\) con los mismos datos. ¿Cuántos grados de libertad tiene el estadístico ji cuadrada de bondad de ajuste?

- **A) \\(4\\)** *(correcta)*
- B) \\(5\\)
- C) \\(6\\)
- D) \\(3\\)

**Solución.** Con \\(k\\) clases y \\(m\\) parámetros estimados (por máxima verosimilitud con los datos agrupados), los grados de libertad son \\(k - 1 - m = 6 - 1 - 1 = 4\\) (sección 6.1.1).

**Distractores.** B) no descuenta el parámetro estimado, lo que hace a la prueba conservadora. C) es el número de clases. D) descuenta un parámetro de más, como si se hubieran estimado dos.

*Dónde se estudia:* sección 6.1.1.

---

### D.17 Reactivo EST2-U7-01 [Evaluar]: Coeficiente de determinación y causalidad

Evalúe la afirmación: «En una regresión lineal simple se obtuvo \\(R^2 = 0.95\\); por lo tanto, \\(X\\) causa \\(Y\\)».

- **A) Falsa. \\(R^2\\) mide la proporción de variabilidad explicada por el ajuste lineal; la causalidad requiere un diseño experimental o argumentos externos al ajuste** *(correcta)*
- B) Verdadera, porque \\(R^2\\) está cerca de 1
- C) Verdadera si la pendiente es significativa
- D) Falsa, porque \\(R^2\\) debe ser exactamente 1 para concluir causalidad

**Solución.** Por la definición 7.13, \\(R^2 = SCR/SCT\\), que en la regresión simple es \\(r^2\\): una medida de asociación lineal, simétrica en \\(x\\) e \\(y\\). Una variable de confusión puede producir un \\(R^2\\) alto sin relación causal; la asignación aleatoria del tratamiento, propia de un experimento, es lo que permite atribuir el efecto a partir de los datos (sección 1.4.2). Sin ella, la atribución causal necesita argumentos externos al ajuste, como dice la opción A.

**Distractores.** B) y C) confunden asociación con causalidad; la significancia de la pendiente solo indica que la asociación lineal difícilmente se debe al azar. D) Ningún valor de \\(R^2\\) establece causalidad.

*Dónde se estudia:* secciones 1.4.2 y 7.1.4.

---

*Referencias del banco:* Wackerly, D. D., Mendenhall, W. y Scheaffer, R. L. (2010). *Estadística matemática con aplicaciones* (7.ª ed.). Cengage Learning. Hogg, R. V., McKean, J. W. y Craig, A. T. (2019). *Introduction to Mathematical Statistics* (8.ª ed.). Pearson.
