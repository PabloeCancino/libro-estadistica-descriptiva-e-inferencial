# Autoexamen semestral

Este autoexamen es un simulacro del examen final de Estadística Descriptiva e Inferencial (CBIMAT-244). Cubre las siete unidades con la estructura y el nivel de exigencia de un examen final: reactivos de opción múltiple, problemas de cálculo y demostraciones. Su propósito es mostrar con precisión qué temas se dominan y cuáles deben repasarse; por eso cada reactivo indica la sección donde se estudia su contenido.

---

## Instrucciones de aplicación

1. **Momento recomendado:** dos o tres semanas antes del examen final, para tener tiempo de repasar los temas débiles.
2. **Condiciones de examen:** 3 horas continuas, sin apuntes, sin el libro y sin consultar las soluciones. Se permite una calculadora científica no programable y las tablas abreviadas de abajo.
3. **Distribución del tiempo sugerida:**

| Parte | Contenido | Reactivos | Puntos | Tiempo |
|---|---|---|---|---|
| I | Opción múltiple | 1 a 20 | 20 | 30 min |
| II | Cálculo y respuesta corta | 21 a 28 | 32 | 60 min |
| III | Demostraciones | 29 a 34 | 48 | 90 min |
| | **Total** | **34** | **100** | **3 h** |

4. **Al terminar:** califíquese con la clave y las rúbricas del final. Sea estricto: un resultado correcto sin planteamiento no recibe el puntaje completo, y una demostración con la idea correcta pero mal justificada tampoco. Después llene la tabla de diagnóstico.

### Tablas abreviadas

**Normal estándar:** \\(\Phi(z) = \mathbb{P}(Z \le z)\\), con \\(\Phi(-z) = 1 - \Phi(z)\\).

| \\(z\\) | 1.00 | 1.28 | 1.60 | 1.645 | 1.96 | 2.00 | 2.45 | 2.576 |
|---|---|---|---|---|---|---|---|---|
| \\(\Phi(z)\\) | 0.8413 | 0.8997 | 0.9452 | 0.9500 | 0.9750 | 0.9772 | 0.9929 | 0.9950 |

**Valores críticos de cola superior de la \\(t\\):** \\(t\_{\alpha,\nu}\\).

| \\(\nu\\) | 5 | 10 | 15 | 24 |
|---|---|---|---|---|
| \\(\alpha = 0.05\\) | 2.015 | 1.812 | 1.753 | 1.711 |
| \\(\alpha = 0.025\\) | 2.571 | 2.228 | 2.131 | 2.064 |

**Valores críticos de cola superior de la ji cuadrada:** \\(\chi^2\_{0.05,1} = 3.841\\), \\(\chi^2\_{0.05,2} = 5.991\\); con \\(\nu = 15\\): \\(\chi^2\_{0.975} = 6.26\\), \\(\chi^2\_{0.95} = 7.26\\), \\(\chi^2\_{0.10} = 22.31\\), \\(\chi^2\_{0.05} = 25.00\\), \\(\chi^2\_{0.025} = 27.49\\).

**Convenciones del libro:** \\(\mathcal{N}(\mu, \sigma^2)\\) se escribe con la varianza; \\(\mathrm{Exp}(\lambda)\\) tiene densidad \\(\lambda e^{-\lambda x}\\) y media \\(1/\lambda\\); \\(z\_\alpha\\), \\(t\_{\alpha,\nu}\\) y \\(\chi^2\_{\alpha,\nu}\\) son valores críticos de cola superior \\(\alpha\\).

---

## Parte I. Opción múltiple (20 puntos, 1 punto cada reactivo)

Elija una sola respuesta en cada reactivo.

### Unidad 1. Análisis exploratorio de datos

**1.** Para los datos \\(1, 2, 3, 4, 100\\), ¿cuál de las siguientes medidas cambia menos si el valor 100 se sustituye por 5?

- A) La media
- B) La desviación estándar
- C) La mediana
- D) El rango

**2.** Si la correlación entre \\(x\\) e \\(y\\) es \\(r = 0.6\\), y se definen \\(u = 3 - 2x\\) y \\(v = 4y + 1\\), la correlación entre \\(u\\) y \\(v\\) es:

- A) \\(0.6\\)
- B) \\(-0.6\\)
- C) \\(-1.2\\)
- D) \\(-4.8\\)

**3.** Los datos ordenados son \\(3, 5, 7, 8, 9, 11, 12, 14, 15, 20\\). Con la definición de cuantil muestral del libro, \\(Q\_n(0.25) = x\_{(\lceil np \rceil)}\\), el primer cuartil es:

- A) \\(6\\)
- B) \\(7\\)
- C) \\(7.5\\)
- D) \\(8\\)

### Unidad 2. Muestras aleatorias y distribuciones muestrales

**4.** Si \\(X\_1, \dots, X\_{25}\\) es una muestra de una población con varianza \\(\sigma^2 = 100\\), entonces \\(\mathrm{Var}(\overline{X})\\) es:

- A) \\(0.4\\)
- B) \\(2\\)
- C) \\(4\\)
- D) \\(20\\)

**5.** Si \\(T \sim t\_\nu\\), entonces \\(T^2\\) tiene distribución:

- A) \\(\chi^2\_1\\)
- B) \\(F\_{1,\nu}\\)
- C) \\(F\_{\nu,1}\\)
- D) \\(t\_{2\nu}\\)

**6.** Si \\(X\_1, \dots, X\_n\\) son iid \\(\mathrm{Exp}(\lambda)\\), el mínimo \\(X\_{(1)}\\) tiene distribución:

- A) \\(\mathrm{Exp}(\lambda/n)\\)
- B) \\(\mathrm{Exp}(\lambda)\\)
- C) \\(\mathrm{Exp}(n\lambda)\\)
- D) \\(\mathrm{Gamma}(n, \lambda)\\)

### Unidad 3. Estimación puntual

**7.** El estimador por el método de momentos de \\(\theta\\) en una muestra de \\(\mathrm{Unif}(0, \theta)\\) es:

- A) \\(X\_{(n)}\\)
- B) \\(\overline{X}\\)
- C) \\(2\overline{X}\\)
- D) \\(\frac{n+1}{n}X\_{(n)}\\)

**8.** Para una muestra de \\(\mathrm{Bernoulli}(p)\\), un estadístico suficiente para \\(p\\) es:

- A) \\(\sum X\_i\\)
- B) \\(X\_1\\)
- C) \\(\max X\_i\\)
- D) \\(S^2\\) solamente

**9.** Un estimador tiene varianza 4 y sesgo 1. Su error cuadrático medio es:

- A) \\(3\\)
- B) \\(4\\)
- C) \\(5\\)
- D) \\(17\\)

### Unidad 4. Estimación por intervalos

**10.** Se obtuvo el intervalo de 95 % \\([12.1,\ 15.3]\\) para una media \\(\mu\\). ¿Qué afirmación es correcta?

- A) \\(\mathbb{P}(12.1 \le \mu \le 15.3) = 0.95\\)
- B) El 95 % de los datos está entre 12.1 y 15.3
- C) El procedimiento produce intervalos que contienen a \\(\mu\\) en el 95 % de las muestras posibles
- D) Si se repite el estudio, la nueva media muestral estará en \\([12.1,\ 15.3]\\) con probabilidad 0.95

**11.** ¿Qué tamaño de muestra garantiza un margen de error de 0.05 para una proporción, con 95 % de confianza y sin información previa sobre \\(p\\)?

- A) \\(97\\)
- B) \\(271\\)
- C) \\(385\\)
- D) \\(1537\\)

**12.** En el intervalo \\(\bar{x} \pm z\_{\alpha/2}\\,\sigma/\sqrt{n}\\), si el tamaño de muestra se multiplica por 4, la longitud del intervalo:

- A) se reduce a la cuarta parte
- B) se reduce a la mitad
- C) no cambia
- D) se duplica

### Unidad 5. Pruebas de hipótesis

**13.** Una prueba da valor \\(p = 0.03\\). ¿Qué afirmación es correcta?

- A) La probabilidad de que \\(H\_0\\) sea cierta es 0.03
- B) Si \\(H\_0\\) fuera cierta, la probabilidad de obtener un estadístico al menos tan extremo como el observado sería 0.03
- C) El efecto es grande
- D) La probabilidad de error tipo II es 0.97

**14.** Con \\(\alpha\\) fijo, al aumentar el tamaño de muestra la potencia de la prueba \\(z\\) contra una alternativa fija:

- A) disminuye
- B) no cambia
- C) aumenta
- D) se iguala a \\(\alpha\\)

**15.** El intervalo de 95 % para \\(\mu\\) es \\([2.1,\ 5.3]\\). La prueba bilateral de \\(H\_0 : \mu = 5\\) al nivel 0.05, basada en el mismo pivote:

- A) rechaza \\(H\_0\\)
- B) no rechaza \\(H\_0\\)
- C) no puede decidirse sin el valor \\(p\\)
- D) rechaza \\(H\_0\\) solo si \\(n > 30\\)

### Unidad 6. Pruebas ji cuadrada y no paramétricas

**16.** Se prueba si datos agrupados en 5 clases provienen de una normal, estimando \\(\mu\\) y \\(\sigma^2\\) con los datos. Los grados de libertad del estadístico \\(X^2\\) son:

- A) \\(2\\)
- B) \\(3\\)
- C) \\(4\\)
- D) \\(5\\)

**17.** Bajo \\(H\_0\\), con \\(n = 10\\) diferencias, la esperanza del estadístico de rangos con signo de Wilcoxon \\(W^+\\) es:

- A) \\(25\\)
- B) \\(27.5\\)
- C) \\(55\\)
- D) \\(96.25\\)

**18.** Bajo \\(H\_0 : F = G\\), con muestras de tamaños \\(n\_1 = 4\\) y \\(n\_2 = 5\\), la esperanza del estadístico de Mann-Whitney \\(U\\) es:

- A) \\(4.5\\)
- B) \\(10\\)
- C) \\(20\\)
- D) \\(22.5\\)

### Unidad 7. Modelo lineal simple y análisis de varianza

**19.** En una regresión lineal simple, el coeficiente de correlación es \\(r = -0.8\\). El coeficiente de determinación es:

- A) \\(-0.64\\)
- B) \\(0.64\\)
- C) \\(0.8\\)
- D) \\(0.89\\)

**20.** En un análisis de varianza de un factor con \\(k = 4\\) grupos y \\(N = 24\\) observaciones, los grados de libertad del error son:

- A) \\(3\\)
- B) \\(4\\)
- C) \\(20\\)
- D) \\(23\\)

---

## Parte II. Cálculo y respuesta corta (32 puntos, 4 puntos cada reactivo)

**21.** (U1) Para los datos \\(12, 15, 9, 20, 14, 30, 11, 13\\): (a) calcule la media, la mediana y la desviación estándar muestral; (b) calcule los cuartiles \\(Q\_n(0.25)\\) y \\(Q\_n(0.75)\\) con la definición 1.20 y decida, con la regla de \\(1.5\\) veces el rango intercuartílico, si hay valores atípicos.

**22.** (U2) Sea \\(X\_1, \dots, X\_{16}\\) una muestra de \\(\mathcal{N}(50, 100)\\). Calcule (a) \\(\mathbb{P}(\overline{X} > 54)\\); (b) entre qué valores de la tabla queda \\(\mathbb{P}(S^2 > 150)\\).

**23.** (U3) Sea \\(X\_1, \dots, X\_n\\) una muestra de la densidad \\(f(x;\theta) = \theta x^{\theta - 1}\\), \\(0 < x < 1\\), \\(\theta > 0\\). (a) Encuentre el estimador de máxima verosimilitud de \\(\theta\\). (b) Encuentre el estimador por momentos. (c) Evalúe ambos con los datos \\(0.3, 0.6, 0.8, 0.5, 0.9\\).

**24.** (U3) Sea \\(X\_1, \dots, X\_n\\) una muestra con densidad \\(f(x;\theta) = \theta^{-1}e^{-x/\theta}\\), \\(x > 0\\) (exponencial con media \\(\theta\\)). Calcule la información de Fisher \\(I(\theta)\\) y la cota de Cramér-Rao, y decida si \\(\overline{X}\\) es eficiente.

**25.** (U4) Seis estudiantes presentaron un examen antes y después de un taller. Las mejoras observadas fueron \\(2.1, 3.4, 1.8, 4.0, 2.7, 3.2\\) puntos. Suponiendo normalidad de las diferencias, construya el intervalo de 95 % para la mejora media e interprételo.

**26.** (U5) En una encuesta, 60 de 150 personas apoyan una propuesta. Pruebe \\(H\_0 : p = 0.5\\) contra \\(H\_1 : p < 0.5\\) al nivel 0.01: calcule el estadístico, el valor \\(p\\) y la decisión.

**27.** (U6) Se clasificó a 100 personas según dos variables binarias:

| | B | no B |
|---|---|---|
| A | 30 | 20 |
| no A | 20 | 30 |

Calcule las frecuencias esperadas bajo independencia, el estadístico \\(X^2\\) (sin corrección de Yates) y la decisión al nivel 0.05.

**28.** (U7) En una regresión lineal simple con \\(n = 12\\) se obtuvo \\(\bar{x} = 5\\), \\(\bar{y} = 20\\), \\(S\_{xx} = 40\\), \\(S\_{xy} = 60\\) y \\(S\_{yy} = 120\\). Calcule \\(\hat{\beta}\_0\\), \\(\hat{\beta}\_1\\), \\(SCE\\), \\(s^2\\) y \\(R^2\\), y pruebe \\(H\_0 : \beta\_1 = 0\\) al nivel 0.05.

---

## Parte III. Demostraciones (48 puntos, 8 puntos cada una)

**29.** (U2) Sea \\(X\_1, \dots, X\_n\\) (\\(n \ge 2\\)) una muestra de una población con media \\(\mu\\) y varianza \\(\sigma^2\\) finita. Demuestre que \\(\mathbb{E}[S^2] = \sigma^2\\). ¿Se usa la normalidad en algún paso?

**30.** (U3) Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Poisson}(\lambda)\\). (a) Demuestre con el criterio de factorización que \\(T = \sum X\_i\\) es suficiente para \\(\lambda\\). (b) Calcule \\(I(\lambda)\\) y demuestre que \\(\overline{X}\\) es un estimador eficiente de \\(\lambda\\).

**31.** (U3) Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Unif}(0, \theta)\\). (a) Demuestre que \\(X\_{(n)}\\) es un estimador sesgado de \\(\theta\\) y encuentre \\(c\_n\\) tal que \\(c\_n X\_{(n)}\\) sea insesgado. (b) Compare las varianzas de \\(c\_n X\_{(n)}\\) y de \\(2\overline{X}\\), y concluya cuál es preferible.

**32.** (U4) Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Exp}(\lambda)\\). (a) Demuestre, con funciones generadoras, que \\(2\lambda\sum X\_i \sim \chi^2\_{2n}\\). (b) Deduzca un intervalo de confianza exacto de nivel \\(1 - \alpha\\) para \\(\lambda\\).

**33.** (U5) Con la muestra del reactivo 32, encuentre la prueba más potente de nivel \\(\alpha\\) de \\(H\_0 : \lambda = \lambda\_0\\) contra \\(H\_1 : \lambda = \lambda\_1\\), con \\(\lambda\_1 < \lambda\_0\\). Exprese el valor crítico con un cuantil de la ji cuadrada y explique por qué la prueba es uniformemente más potente contra \\(H\_1 : \lambda < \lambda\_0\\).

**34.** (U7) En el modelo de regresión lineal simple con los supuestos (1) a (3) de la definición 7.1: (a) demuestre que \\(\hat{\beta}\_1\\) es insesgado con \\(\mathrm{Var}(\hat{\beta}\_1) = \sigma^2/S\_{xx}\\); (b) demuestre que \\(\mathrm{Cov}(\overline{Y}, \hat{\beta}\_1) = 0\\); (c) deduzca la varianza de \\(\hat{\mu}(x\_0) = \hat{\beta}\_0 + \hat{\beta}\_1 x\_0\\).

---

## Clave de respuestas y soluciones

### Parte I

| Reactivo | Respuesta | Justificación breve | Sección |
|---|---|---|---|
| 1 | C | La mediana es resistente: sigue siendo 3. | 1.2.2 |
| 2 | B | \\(r\\) cambia de signo con un factor negativo y no depende de la escala. | 1.3.2 |
| 3 | B | \\(\lceil 10 \cdot 0.25 \rceil = 3\\), y \\(x\_{(3)} = 7\\). | 1.2.3 |
| 4 | C | \\(\sigma^2/n = 100/25\\). | 2.1 |
| 5 | B | \\(T^2 = Z^2/(V/\nu)\\), cociente de \\(\chi^2\_1/1\\) y \\(\chi^2\_\nu/\nu\\) independientes. | 2.2.1 |
| 6 | C | \\(\mathbb{P}(X\_{(1)} > x) = e^{-n\lambda x}\\). | 2.3.1 |
| 7 | C | \\(\mathbb{E}X = \theta/2\\). | 3.1.1 |
| 8 | A | Factorización: \\(p^{\sum x\_i}(1-p)^{n - \sum x\_i}\\). | 3.3.1 |
| 9 | C | \\(\mathrm{ECM} = \mathrm{Var} + \text{sesgo}^2 = 4 + 1\\). | 3.2.1 |
| 10 | C | La confianza es una propiedad del procedimiento. | 4.1.1 |
| 11 | C | \\(1.96^2/(4 \cdot 0.05^2) = 384.2\\); se redondea hacia arriba. | 4.4.2 |
| 12 | B | La longitud es proporcional a \\(1/\sqrt{n}\\). | 4.2.1 |
| 13 | B | Definición del valor \\(p\\). | 5.1 |
| 14 | C | La potencia \\(1 - \Phi(z\_\alpha - \sqrt{n}\\,\delta/\sigma)\\) crece con \\(n\\). | 5.4.2 |
| 15 | B | 5 está dentro del intervalo; por la dualidad, no se rechaza. | 5.4.1 |
| 16 | A | \\(k - 1 - m = 5 - 1 - 2\\). | 6.1.1 |
| 17 | B | \\(n(n+1)/4 = 110/4\\). | 6.2.2 |
| 18 | B | \\(n\_1 n\_2/2 = 20/2\\). | 6.2.3 |
| 19 | B | \\(R^2 = r^2\\) en la regresión simple. | 7.1.4 |
| 20 | C | \\(N - k = 24 - 4\\). | 7.2.2 |

### Parte II

**21.** (a) Ordenados: \\(9, 11, 12, 13, 14, 15, 20, 30\\). Media \\(124/8 = 15.5\\); mediana \\((13 + 14)/2 = 13.5\\); \\(s = 6.70\\). (b) \\(Q\_n(0.25) = x\_{(2)} = 11\\) y \\(Q\_n(0.75) = x\_{(6)} = 15\\); \\(\mathrm{RIC} = 4\\), cercas en \\(11 - 6 = 5\\) y \\(15 + 6 = 21\\). El valor 30 es atípico. *Puntaje:* 2 puntos cada inciso.

**22.** (a) \\(\overline{X} \sim \mathcal{N}(50, 100/16)\\), con error estándar 2.5; \\(\mathbb{P}(\overline{X} > 54) = \mathbb{P}(Z > 1.6) = 1 - 0.9452 = 0.0548\\). (b) \\(\mathbb{P}(S^2 > 150) = \mathbb{P}(\chi^2\_{15} > 15 \cdot 150/100) = \mathbb{P}(\chi^2\_{15} > 22.5)\\); como \\(22.31 < 22.5 < 25.00\\), la probabilidad está entre 0.05 y 0.10 (su valor es 0.095). *Puntaje:* 2 puntos cada inciso.

**23.** (a) \\(\ell(\theta) = n\ln\theta + (\theta - 1)\sum \ln x\_i\\), \\(\ell'(\theta) = n/\theta + \sum\ln x\_i = 0\\), y \\(\hat{\theta} = -n/\sum \ln x\_i\\); \\(\ell'' = -n/\theta^2 < 0\\). (b) \\(\mathbb{E}X = \theta/(\theta + 1)\\), de donde \\(\tilde{\theta} = \overline{X}/(1 - \overline{X})\\). (c) \\(\sum\ln x\_i = -2.7364\\), \\(\hat{\theta} = 1.83\\); \\(\bar{x} = 0.62\\), \\(\tilde{\theta} = 1.63\\). *Puntaje:* 2, 1 y 1.

**24.** \\(\ln f = -\ln\theta - x/\theta\\); el puntaje es \\(-1/\theta + x/\theta^2 = (x - \theta)/\theta^2\\), con varianza \\(\theta^2/\theta^4 = 1/\theta^2\\). La cota es \\(\theta^2/n\\), y \\(\mathrm{Var}(\overline{X}) = \theta^2/n\\) con \\(\overline{X}\\) insesgado: es eficiente. *Puntaje:* 2 por \\(I(\theta)\\), 2 por la conclusión.

**25.** \\(\bar{d} = 2.867\\), \\(s\_D = 0.829\\), \\(t\_{0.025,5} = 2.571\\); el intervalo es \\(2.867 \pm 2.571 \cdot 0.829/\sqrt{6} = [2.00,\ 3.74]\\). Con 95 % de confianza, la mejora media está entre 2.0 y 3.7 puntos; el procedimiento no permite atribuir la mejora al taller sin un grupo de control (sección 1.4.2). *Puntaje:* 3 por el intervalo, 1 por la interpretación.

**26.** \\(\hat{p} = 0.4\\); \\(z = (0.4 - 0.5)/\sqrt{0.25/150} = -2.45\\); \\(p = \Phi(-2.45) = 0.0071 < 0.01\\). Se rechaza \\(H\_0\\). *Puntaje:* 2 por el estadístico, 1 por el valor \\(p\\), 1 por la decisión.

**27.** Todas las esperadas son \\(50 \cdot 50/100 = 25\\). \\(X^2 = 4 \cdot 5^2/25 = 4.0 > 3.841\\), con 1 grado de libertad: se rechaza la independencia (\\(p = 0.046\\)). Para verificarlo con `stats.chi2_contingency` hay que pasar `correction=False`; con la corrección de Yates, que se aplica por omisión, se obtiene \\(3.24\\) y no se rechazaría. *Puntaje:* 1, 2 y 1.

**28.** \\(\hat{\beta}\_1 = 60/40 = 1.5\\), \\(\hat{\beta}\_0 = 20 - 1.5 \cdot 5 = 12.5\\); \\(SCE = S\_{yy} - \hat{\beta}\_1^2 S\_{xx} = 120 - 90 = 30\\); \\(s^2 = 30/10 = 3\\); \\(R^2 = 90/120 = 0.75\\). \\(t = 1.5/\sqrt{3/40} = 5.48 > t\_{0.025,10} = 2.228\\): se rechaza \\(H\_0\\). *Puntaje:* 1 por los coeficientes, 1 por \\(SCE\\) y \\(s^2\\), 1 por \\(R^2\\), 1 por la prueba.

### Parte III

**Rúbrica general (8 puntos por demostración).** 2 puntos por plantear correctamente lo que se va a demostrar y las herramientas; 4 por el desarrollo, con cada paso justificado; 2 por la conclusión y por señalar dónde se usan las hipótesis. Un argumento circular o que supone lo que se quiere probar recibe a lo más 2 puntos.

**29.** Por la proposición 1.16, \\((n-1)S^2 = \sum X\_i^2 - n\overline{X}^2\\). Como \\(\mathbb{E}[X\_i^2] = \sigma^2 + \mu^2\\) y \\(\mathbb{E}[\overline{X}^2] = \sigma^2/n + \mu^2\\), se obtiene \\(\mathbb{E}[(n-1)S^2] = n(\sigma^2 + \mu^2) - (\sigma^2 + n\mu^2) = (n-1)\sigma^2\\). Solo se usan la independencia (para \\(\mathrm{Var}(\overline{X}) = \sigma^2/n\\)) y la existencia de la varianza; la normalidad no interviene (teorema 2.4).

**30.** (a) \\(\prod\_i e^{-\lambda}\lambda^{x\_i}/x\_i! = \big[e^{-n\lambda}\lambda^{\sum x\_i}\big]\cdot\big[\prod\_i 1/x\_i!\big]\\), que es de la forma \\(g(T;\lambda)\\,h(\mathbf{x})\\) (teorema 3.26). (b) El puntaje es \\(x/\lambda - 1\\), con varianza \\(1/\lambda\\); la cota es \\(\lambda/n = \mathrm{Var}(\overline{X})\\) y \\(\overline{X}\\) es insesgado. Se debe mencionar que el modelo cumple las condiciones de regularidad (el soporte no depende de \\(\lambda\\)).

**31.** (a) \\(\mathbb{P}(X\_{(n)} \le x) = (x/\theta)^n\\), de modo que \\(\mathbb{E}X\_{(n)} = n\theta/(n+1) \ne \theta\\) y \\(c\_n = (n+1)/n\\). (b) \\(\mathbb{E}X\_{(n)}^2 = n\theta^2/(n+2)\\), \\(\mathrm{Var}(X\_{(n)}) = n\theta^2/((n+1)^2(n+2))\\) y \\(\mathrm{Var}(c\_n X\_{(n)}) = \theta^2/(n(n+2))\\). Por otra parte, \\(\mathrm{Var}(2\overline{X}) = 4\theta^2/(12n) = \theta^2/(3n)\\). Como \\(n(n+2) \ge 3n\\), con igualdad solo si \\(n = 1\\), el estimador basado en \\(X\_{(n)}\\) es preferible; su varianza decrece como \\(1/n^2\\), lo que no contradice la cota de Cramér-Rao porque el modelo no es regular (ejemplo 3.19).

**32.** (a) \\(M\_{2\lambda X}(t) = \lambda/(\lambda - 2\lambda t) = (1 - 2t)^{-1}\\) para \\(t < 1/2\\), que es la generadora de \\(\chi^2\_2\\). Por independencia, \\(M\_{2\lambda\sum X\_i}(t) = (1 - 2t)^{-n}\\), la de \\(\chi^2\_{2n}\\), y se concluye por la unicidad (teorema 4.26 de *Probabilidad*). (b) Con el pivote \\(2\lambda\sum X\_i\\), \\(\mathbb{P}\big(\chi^2\_{1-\alpha/2,2n} \le 2\lambda\sum X\_i \le \chi^2\_{\alpha/2,2n}\big) = 1 - \alpha\\), de donde el intervalo es \\(\Big[\dfrac{\chi^2\_{1-\alpha/2,\\,2n}}{2\sum X\_i},\ \dfrac{\chi^2\_{\alpha/2,\\,2n}}{2\sum X\_i}\Big]\\).

**33.** La razón es \\(f\_1/f\_0 = (\lambda\_1/\lambda\_0)^n\exp\big((\lambda\_0 - \lambda\_1)\sum x\_i\big)\\), creciente en \\(\sum x\_i\\) porque \\(\lambda\_0 > \lambda\_1\\). Por el lema de Neyman-Pearson, la región es \\(\\{\sum x\_i > c\\}\\). Bajo \\(H\_0\\), \\(2\lambda\_0\sum X\_i \sim \chi^2\_{2n}\\), de modo que \\(c = \chi^2\_{\alpha,2n}/(2\lambda\_0)\\). La región no depende de \\(\lambda\_1\\), de modo que la misma prueba es la más potente contra cada \\(\lambda\_1 < \lambda\_0\\): es UMP.

**34.** (a) y (b) son la proposición 7.5: con \\(c\_i = (x\_i - \bar{x})/S\_{xx}\\), \\(\sum c\_i = 0\\), \\(\sum c\_i x\_i = 1\\), \\(\sum c\_i^2 = 1/S\_{xx}\\). (c) \\(\hat{\mu}(x\_0) = \overline{Y} + \hat{\beta}\_1(x\_0 - \bar{x})\\) y, por (b), \\(\mathrm{Var}(\hat{\mu}(x\_0)) = \sigma^2/n + (x\_0 - \bar{x})^2\sigma^2/S\_{xx}\\). Se debe señalar que no se usó la normalidad.

---

## Diagnóstico y plan de repaso

### Tabla de diagnóstico

Anote los puntos obtenidos en cada unidad y calcule el porcentaje.

| Unidad | Reactivos | Puntos posibles | Puntos obtenidos | % |
|---|---|---|---|---|
| 1. Análisis exploratorio | 1, 2, 3, 21 | 7 | | |
| 2. Distribuciones muestrales | 4, 5, 6, 22, 29 | 15 | | |
| 3. Estimación puntual | 7, 8, 9, 23, 24, 30, 31 | 27 | | |
| 4. Intervalos | 10, 11, 12, 25, 32 | 15 | | |
| 5. Pruebas de hipótesis | 13, 14, 15, 26, 33 | 15 | | |
| 6. Ji cuadrada y no paramétricas | 16, 17, 18, 27 | 7 | | |
| 7. Modelo lineal y ANOVA | 19, 20, 28, 34 | 14 | | |
| **Total** | | **100** | | |

### Interpretación

- **85 a 100 puntos:** dominio sólido. Repase solo los reactivos fallados y practique demostraciones con límite de tiempo.
- **70 a 84 puntos:** preparación suficiente con lagunas. Repase las unidades con menos de 70 % y rehaga sus ejercicios marcados con (D).
- **50 a 69 puntos:** preparación insuficiente. Vuelva a estudiar las unidades débiles en el orden del libro, porque cada una se apoya en las anteriores, y resuelva el banco del apéndice D.
- **Menos de 50 puntos:** conviene reorganizar el estudio desde la Unidad 2 y pedir asesoría.

### Mapa de repaso

Las unidades 2 y 3 sostienen todo lo demás: si el porcentaje en ellas es bajo, el de las unidades 4 a 7 difícilmente será alto. Un error en los reactivos 5, 22 o 29 indica que debe repasarse la sección 2.2; un error en 23, 24 o 30, las secciones 3.1 y 3.3. Las demostraciones 32 y 33 integran tres unidades (distribuciones, intervalos y pruebas) y son un buen indicador de preparación para el examen final.
