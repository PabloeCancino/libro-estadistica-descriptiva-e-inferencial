# 3.3 Suficiencia y eficiencia (caso de un parámetro)

Esta sección responde dos preguntas complementarias para el caso \\(\theta \in \Theta \subseteq \mathbb{R}\\). La primera es qué parte de la muestra contiene la información sobre \\(\theta\\); la respuesta es la noción de estadístico suficiente. La segunda es cuán pequeña puede ser la varianza de un estimador insesgado; la respuesta es la cota de Cramér-Rao.

---

## 3.3.1 Estadístico suficiente y criterio de factorización

En una muestra de Bernoulli parece claro que, para estimar \\(p\\), basta saber cuántos éxitos hubo, sin importar en qué orden aparecieron. La definición siguiente formaliza esta intuición.

**Definición 3.24 (Suficiencia).** Un estadístico \\(T = T(X\_1, \dots, X\_n)\\) es **suficiente** para \\(\theta\\) si la distribución condicional de la muestra \\((X\_1, \dots, X\_n)\\) dado \\(T = t\\) no depende de \\(\theta\\), para todo valor \\(t\\).

La interpretación es la siguiente. Una vez conocido \\(T\\), el resto de la muestra puede generarse con un mecanismo aleatorio que no involucra a \\(\theta\\); por eso no aporta información adicional sobre el parámetro. Quien conoce \\(T\\) sabe sobre \\(\theta\\) todo lo que sabe quien conoce la muestra completa.

**Ejemplo 3.25 (Bernoulli).** Sea \\(X\_1, \dots, X\_n\\) una muestra de \\(\mathrm{Bernoulli}(p)\\) y \\(T = \sum X\_i \sim \mathrm{Bin}(n, p)\\). Para \\(\mathbf{x} \in \\{0,1\\}^n\\) con \\(\sum x\_i = t\\),

\\[
\mathbb{P}\_p(\mathbf{X} = \mathbf{x} \mid T = t) = \frac{\mathbb{P}\_p(\mathbf{X} = \mathbf{x})}{\mathbb{P}\_p(T = t)} = \frac{p^t(1-p)^{n-t}}{\binom{n}{t}p^t(1-p)^{n-t}} = \frac{1}{\binom{n}{t}},
\\]

y la probabilidad es cero si \\(\sum x\_i \ne t\\). Dado el número de éxitos, todas las ordenaciones son equiprobables, sea cual sea \\(p\\). Por tanto \\(T\\) es suficiente.

Verificar la definición directamente exige conocer la distribución de \\(T\\) y calcular distribuciones condicionales, lo cual suele ser laborioso. El siguiente criterio lo evita.

**Teorema 3.26 (Criterio de factorización de Fisher-Neyman).** Sea \\(f(\mathbf{x}; \theta)\\) la densidad o función de masa conjunta de la muestra. Un estadístico \\(T(\mathbf{X})\\) es suficiente para \\(\theta\\) si y solo si existen funciones \\(g\\) y \\(h \ge 0\\) tales que

\\[
f(\mathbf{x}; \theta) = g\big(T(\mathbf{x}); \theta\big)\\, h(\mathbf{x})
\\]

para todo \\(\mathbf{x}\\) y todo \\(\theta \in \Theta\\), donde \\(h\\) no depende de \\(\theta\\).

*Demostración (caso discreto).* Supóngase la factorización. Fíjese \\(t\\) con \\(\mathbb{P}\_\theta(T = t) > 0\\), y sea \\(A\_t = \\{\mathbf{y} : T(\mathbf{y}) = t\\}\\). Para \\(\mathbf{x} \in A\_t\\),

\\[
\mathbb{P}\_\theta(\mathbf{X} = \mathbf{x} \mid T = t) = \frac{f(\mathbf{x}; \theta)}{\sum\_{\mathbf{y} \in A\_t} f(\mathbf{y}; \theta)} = \frac{g(t; \theta)\\,h(\mathbf{x})}{g(t; \theta)\sum\_{\mathbf{y} \in A\_t} h(\mathbf{y})} = \frac{h(\mathbf{x})}{\sum\_{\mathbf{y} \in A\_t} h(\mathbf{y})},
\\]

que no depende de \\(\theta\\); para \\(\mathbf{x} \notin A\_t\\) la probabilidad condicional es cero. Luego \\(T\\) es suficiente.

Recíprocamente, si \\(T\\) es suficiente, sea \\(k(\mathbf{x}) = \mathbb{P}(\mathbf{X} = \mathbf{x} \mid T = T(\mathbf{x}))\\), que no depende de \\(\theta\\). Entonces

\\[
f(\mathbf{x}; \theta) = \mathbb{P}\_\theta\big(T = T(\mathbf{x})\big)\\, k(\mathbf{x}),
\\]

que es la factorización con \\(g(t; \theta) = \mathbb{P}\_\theta(T = t)\\) y \\(h = k\\). \\(\blacksquare\\)

La demostración en el caso continuo requiere el concepto general de esperanza condicional y puede consultarse en Casella y Berger (2002, teorema 6.2.6) o en Hogg, McKean y Craig (2019, teorema 7.2.1). El criterio se usa igual en ambos casos.

**Ejemplo 3.27.** El criterio produce estadísticos suficientes casi por inspección.

1. *Poisson.* \\(f(\mathbf{x}; \lambda) = e^{-n\lambda}\lambda^{\sum x\_i}\cdot\big(\prod x\_i!\big)^{-1}\\). Con \\(g(t; \lambda) = e^{-n\lambda}\lambda^t\\) y \\(h(\mathbf{x}) = 1/\prod x\_i!\\), el estadístico \\(T = \sum X\_i\\) es suficiente.
2. *Exponencial.* \\(f(\mathbf{x}; \lambda) = \lambda^n e^{-\lambda\sum x\_i}\\) para \\(x\_i > 0\\): \\(T = \sum X\_i\\) es suficiente.
3. *Normal con varianza conocida.* Desarrollando el cuadrado,

   \\[
f(\mathbf{x}; \mu) = (2\pi\sigma^2)^{-n/2}\exp\Big(-\frac{\sum x\_i^2}{2\sigma^2}\Big)\cdot\exp\Big(\frac{\mu\sum x\_i}{\sigma^2} - \frac{n\mu^2}{2\sigma^2}\Big),
\\]

   y \\(T = \sum X\_i\\) (o, equivalentemente, \\(\overline{X}\\)) es suficiente para \\(\mu\\).
4. *Uniforme.* \\(f(\mathbf{x}; \theta) = \theta^{-n}\\,\mathbf{1}\\{x\_{(n)} \le \theta\\}\cdot\mathbf{1}\\{x\_{(1)} \ge 0\\}\\). Con \\(g(t; \theta) = \theta^{-n}\mathbf{1}\\{t \le \theta\\}\\), el máximo \\(X\_{(n)}\\) es suficiente para \\(\theta\\). La media no lo es: el ejemplo 3.6 mostró que \\(2\overline{X}\\) desperdicia información.

**Observaciones.**

- Cualquier función biyectiva de un estadístico suficiente es suficiente. La muestra completa es siempre suficiente (con \\(h \equiv 1\\)), de modo que la noción solo es interesante cuando \\(T\\) reduce los datos.
- **El EMV depende de los datos solo a través de cualquier estadístico suficiente.** En efecto, por la factorización, \\(L(\theta) = g(T(\mathbf{x}); \theta)\\,h(\mathbf{x})\\), y maximizar \\(L\\) en \\(\theta\\) equivale a maximizar \\(g(T(\mathbf{x}); \theta)\\). Así ocurre en todos los ejemplos de la sección 3.1.
- Si un estimador \\(\hat{\theta}\\) no es función de un estadístico suficiente \\(T\\), puede mejorarse: el estimador \\(\mathbb{E}[\hat{\theta} \mid T]\\) tiene la misma esperanza y varianza menor o igual (**teorema de Rao-Blackwell**). Su demostración usa la ley de varianza total del libro de *Probabilidad* (sección 4.3) y se propone en el ejercicio 15.

---

## 3.3.2 Información de Fisher y cota de Cramér-Rao

En lo que sigue se supone que la familia \\(\\{f(x; \theta)\\}\\) cumple las siguientes **condiciones de regularidad**:

- (R1) \\(\Theta\\) es un intervalo abierto de \\(\mathbb{R}\\);
- (R2) el soporte \\(\\{x : f(x; \theta) > 0\\}\\) no depende de \\(\theta\\);
- (R3) \\(f(x; \theta)\\) es derivable en \\(\theta\\), y la derivada respecto a \\(\theta\\) puede intercambiarse con la integral (o la suma) en \\(x\\) en las expresiones \\(\int f(x;\theta)\\,dx\\) y \\(\int t(\mathbf{x}) f(\mathbf{x};\theta)\\,d\mathbf{x}\\) que aparecen abajo.

Las familias normal (con un parámetro desconocido), Bernoulli, binomial, Poisson, exponencial y gamma con un parámetro desconocido las cumplen. La uniforme en \\((0, \theta)\\) viola (R2).

**Definición 3.28 (Función puntaje e información de Fisher).** La **función puntaje** de una observación es

\\[
s(\theta; X) = \frac{\partial}{\partial\theta}\ln f(X; \theta),
\\]

y la **información de Fisher** contenida en una observación es

\\[
I(\theta) = \mathbb{E}\_\theta\big[s(\theta; X)^2\big] = \mathbb{E}\_\theta\Big[\Big(\frac{\partial}{\partial\theta}\ln f(X; \theta)\Big)^2\Big].
\\]

Para la muestra completa, el puntaje es \\(\ell'(\theta) = \sum\_{i=1}^n s(\theta; X\_i)\\) y la información es \\(I\_n(\theta) = \mathbb{E}\_\theta[\ell'(\theta)^2]\\).

**Proposición 3.29.** Bajo (R1) a (R3):

1. \\(\mathbb{E}\_\theta[s(\theta; X)] = 0\\), de modo que \\(I(\theta) = \mathrm{Var}\_\theta\big(s(\theta; X)\big)\\);
2. \\(I\_n(\theta) = n\\,I(\theta)\\);
3. si además \\(f\\) es dos veces derivable en \\(\theta\\) y la segunda derivada también puede intercambiarse con la integral,

   \\[
I(\theta) = -\mathbb{E}\_\theta\Big[\frac{\partial^2}{\partial\theta^2}\ln f(X; \theta)\Big].
\\]

*Demostración.* (1) Derivando la identidad \\(\int f(x;\theta)\\,dx = 1\\),

\\[
0 = \int \frac{\partial f(x;\theta)}{\partial\theta}\\,dx = \int \frac{\partial\ln f(x;\theta)}{\partial\theta}\\, f(x;\theta)\\,dx = \mathbb{E}\_\theta[s(\theta; X)] .
\\]

(2) \\(\ell'(\theta)\\) es suma de \\(n\\) variables iid de media cero y varianza \\(I(\theta)\\); su varianza es \\(nI(\theta)\\). (3) Derivando otra vez la identidad \\(\int \frac{\partial \ln f}{\partial\theta} f\\,dx = 0\\),

\\[
0 = \int \frac{\partial^2 \ln f}{\partial\theta^2}\\, f\\,dx + \int \frac{\partial\ln f}{\partial\theta}\\,\frac{\partial f}{\partial\theta}\\,dx = \mathbb{E}\_\theta\Big[\frac{\partial^2\ln f}{\partial\theta^2}\Big] + \mathbb{E}\_\theta\big[s(\theta;X)^2\big]. \quad \blacksquare
\\]

La forma (3) suele ser la más cómoda, y explica el nombre: \\(-\ell''(\theta)\\) mide la curvatura de la log-verosimilitud. Una log-verosimilitud muy curvada tiene un máximo bien definido, y los datos discriminan con nitidez entre valores cercanos del parámetro.

**Ejemplo 3.30.**

| Modelo | \\(\ln f(x; \theta)\\) | \\(-\partial^2\_\theta \ln f\\) | \\(I(\theta)\\) |
|---|---|---|---|
| \\(\mathrm{Bernoulli}(p)\\) | \\(x\ln p + (1-x)\ln(1-p)\\) | \\(\frac{x}{p^2} + \frac{1-x}{(1-p)^2}\\) | \\(\frac{1}{p(1-p)}\\) |
| \\(\mathrm{Poisson}(\lambda)\\) | \\(-\lambda + x\ln\lambda - \ln x!\\) | \\(\frac{x}{\lambda^2}\\) | \\(\frac{1}{\lambda}\\) |
| \\(\mathrm{Exp}(\lambda)\\) | \\(\ln\lambda - \lambda x\\) | \\(\frac{1}{\lambda^2}\\) | \\(\frac{1}{\lambda^2}\\) |
| \\(\mathcal{N}(\mu, \sigma^2)\\), \\(\sigma^2\\) conocida | \\(c - \frac{(x-\mu)^2}{2\sigma^2}\\) | \\(\frac{1}{\sigma^2}\\) | \\(\frac{1}{\sigma^2}\\) |
| \\(\mathcal{N}(\mu, v)\\), \\(\mu\\) conocida | \\(c - \frac{1}{2}\ln v - \frac{(x-\mu)^2}{2v}\\) | \\(-\frac{1}{2v^2} + \frac{(x-\mu)^2}{v^3}\\) | \\(\frac{1}{2v^2}\\) |

**Teorema 3.31 (Desigualdad de Cramér-Rao).** Supóngase (R1) a (R3) y \\(0 < I(\theta) < \infty\\). Sea \\(T = t(X\_1, \dots, X\_n)\\) un estadístico con \\(\mathrm{Var}\_\theta(T) < \infty\\) y \\(\tau(\theta) = \mathbb{E}\_\theta[T]\\) derivable. Entonces

\\[
\mathrm{Var}\_\theta(T) \ge \frac{\tau'(\theta)^2}{n\\,I(\theta)} .
\\]

En particular, si \\(T\\) es un estimador insesgado de \\(\theta\\), \\(\mathrm{Var}\_\theta(T) \ge \dfrac{1}{n\\,I(\theta)}\\).

*Demostración.* Sea \\(f(\mathbf{x}; \theta) = \prod\_i f(x\_i; \theta)\\). Derivando \\(\tau(\theta) = \int t(\mathbf{x}) f(\mathbf{x}; \theta)\\,d\mathbf{x}\\) bajo la integral,

\\[
\tau'(\theta) = \int t(\mathbf{x})\\,\frac{\partial \ln f(\mathbf{x};\theta)}{\partial\theta}\\, f(\mathbf{x};\theta)\\,d\mathbf{x} = \mathbb{E}\_\theta\big[T\\,\ell'(\theta)\big] = \mathrm{Cov}\_\theta\big(T, \ell'(\theta)\big),
\\]

donde la última igualdad usa \\(\mathbb{E}\_\theta[\ell'(\theta)] = 0\\). Por la desigualdad de Cauchy-Schwarz para la covarianza,

\\[
\tau'(\theta)^2 = \mathrm{Cov}\_\theta\big(T, \ell'(\theta)\big)^2 \le \mathrm{Var}\_\theta(T)\\,\mathrm{Var}\_\theta\big(\ell'(\theta)\big) = \mathrm{Var}\_\theta(T)\\; n I(\theta),
\\]

y se despeja. \\(\blacksquare\\)

La cota \\(1/(nI(\theta))\\) es un límite fundamental: ningún estimador insesgado, por ingenioso que sea, puede tener una varianza menor. Cuanto más información contiene cada observación, más pequeña es la cota.

**La regularidad importa.** En la familia \\(\mathrm{Unif}(0, \theta)\\), que viola (R2), el estimador insesgado \\(\frac{n+1}{n}X\_{(n)}\\) tiene varianza \\(\theta^2/(n(n+2))\\), del orden de \\(1/n^2\\) (ejemplo 3.19). Si se aplicara mecánicamente la fórmula, con \\(\ln f = -\ln\theta\\) y \\(s = -1/\theta\\), se obtendría \\(I(\theta) = 1/\theta^2\\) y una «cota» \\(\theta^2/n\\), que el estimador viola para todo \\(n\\). El paso que falla es el intercambio de la derivada con la integral: \\(\int\_0^\theta f(x;\theta)\\,dx = 1\\) tiene un límite de integración que depende de \\(\theta\\), y la proposición 3.29 deja de valer (de hecho, \\(\mathbb{E}\_\theta[s] = -1/\theta \ne 0\\)).

---

## 3.3.3 Estimadores eficientes

**Definición 3.32.** Bajo las condiciones del teorema 3.31, un estimador insesgado \\(T\\) de \\(\tau(\theta)\\) es **eficiente** si su varianza alcanza la cota de Cramér-Rao para todo \\(\theta\\). La **eficiencia** de un estimador insesgado \\(T\\) es

\\[
\mathrm{ef}\_\theta(T) = \frac{\tau'(\theta)^2/(nI(\theta))}{\mathrm{Var}\_\theta(T)} \in (0, 1].
\\]

Un estimador eficiente es, en particular, el insesgado de varianza mínima.

**Ejemplo 3.33.** Con la tabla del ejemplo 3.30:

1. *Bernoulli.* \\(\mathrm{Var}(\hat{p}) = p(1-p)/n = 1/(nI(p))\\): la proporción muestral es eficiente.
2. *Poisson.* \\(\mathrm{Var}(\overline{X}) = \lambda/n = 1/(nI(\lambda))\\): \\(\overline{X}\\) es eficiente para \\(\lambda\\).
3. *Normal, \\(\sigma^2\\) conocida.* \\(\mathrm{Var}(\overline{X}) = \sigma^2/n\\): \\(\overline{X}\\) es eficiente para \\(\mu\\).
4. *Normal, \\(\mu\\) conocida.* \\(T = \frac{1}{n}\sum (X\_i - \mu)^2\\) es insesgado para \\(v = \sigma^2\\), y \\(nT/v \sim \chi^2\_n\\), de modo que \\(\mathrm{Var}(T) = 2v^2/n = 1/(nI(v))\\): es eficiente.

¿Cuándo existe un estimador eficiente? La demostración del teorema 3.31 contesta: la igualdad en Cauchy-Schwarz ocurre si y solo si \\(\ell'(\theta)\\) es, con probabilidad uno, una función lineal de \\(T\\).

**Proposición 3.34 (Condición de igualdad).** Bajo las condiciones del teorema 3.31, un estimador insesgado \\(T\\) de \\(\tau(\theta)\\) alcanza la cota para todo \\(\theta\\) si y solo si existe una función \\(a(\theta)\\) tal que

\\[
\ell'(\theta) = a(\theta)\\,\big(T - \tau(\theta)\big)
\\]

con probabilidad uno, para todo \\(\theta\\).

*Demostración.* La igualdad \\(\mathrm{Cov}(U, V)^2 = \mathrm{Var}(U)\mathrm{Var}(V)\\), con \\(\mathrm{Var}(V) > 0\\), ocurre si y solo si \\(U - \mathbb{E}U = b\\,(V - \mathbb{E}V)\\) casi seguramente para alguna constante \\(b\\). Aplíquese con \\(U = T\\) y \\(V = \ell'(\theta)\\), cuya esperanza es cero, y llámese \\(a(\theta) = 1/b\\), que existe porque \\(\tau'(\theta) \neq 0\\) obliga a \\(b \ne 0\\). \\(\blacksquare\\)

**Ejemplo 3.35 (La cota puede no alcanzarse).** Para \\(\mathrm{Exp}(\lambda)\\), \\(\ell'(\lambda) = n/\lambda - \sum X\_i = -n\big(\overline{X} - 1/\lambda\big)\\). Por la proposición 3.34, \\(\overline{X}\\) es eficiente para \\(\tau(\lambda) = 1/\lambda\\), la media. En cambio, ningún estimador insesgado de \\(\lambda\\) es eficiente, porque \\(\ell'\\) no es lineal en ninguna función insesgada de \\(\lambda\\). El estimador insesgado \\(\frac{n-1}{n\overline{X}}\\) tiene varianza \\(\lambda^2/(n-2)\\) para \\(n > 2\\) (ejercicio 17), mayor que la cota \\(\lambda^2/n\\); su eficiencia, \\((n-2)/n\\), tiende a 1.

La forma \\(\ell'(\theta) = a(\theta)(T - \tau(\theta))\\) caracteriza a la **familia exponencial** de un parámetro, cuyas densidades son de la forma \\(f(x;\theta) = h(x)\exp\big(\eta(\theta)\\,t(x) - A(\theta)\big)\\). Todos los modelos de la tabla del ejemplo 3.30 pertenecen a ella. Su estudio sistemático corresponde a un curso de inferencia más avanzado.

### Eficiencia asintótica

El ejemplo 3.35 muestra que la cota puede no alcanzarse para \\(n\\) fijo, pero alcanzarse en el límite. El resultado general, mencionado al final de la sección 3.2, es que bajo condiciones de regularidad el EMV satisface

\\[
\sqrt{n}\\,(\hat{\theta}\_n - \theta) \xrightarrow{d} \mathcal{N}\Big(0, \frac{1}{I(\theta)}\Big):
\\]

su varianza asintótica es la cota de Cramér-Rao. Se dice que el EMV es **asintóticamente eficiente**. Esta es la razón principal por la que la máxima verosimilitud es el método de estimación por defecto en la estadística paramétrica.

Para comparar dos estimadores asintóticamente normales de \\(\theta\\), con varianzas asintóticas \\(\sigma\_1^2/n\\) y \\(\sigma\_2^2/n\\), se usa la **eficiencia relativa asintótica** \\(\sigma\_1^2/\sigma\_2^2\\): es el cociente de los tamaños de muestra que necesitan para lograr la misma precisión. Por ejemplo, en una población \\(\mathcal{N}(\mu, \sigma^2)\\) la mediana muestral es asintóticamente normal con varianza \\(\pi\sigma^2/(2n)\\), de modo que su eficiencia relativa frente a \\(\overline{X}\\) es \\(2/\pi \approx 0.64\\): la mediana necesita alrededor de 57 % más observaciones para igualar la precisión de la media (ejercicio 14 de la Unidad 2). En poblaciones con colas pesadas la comparación se invierte, y esa es una de las razones para estudiar los procedimientos no paramétricos de la Unidad 6.
