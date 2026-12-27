# Síntesis Teórica — Arquitectura Interna a Nivel Silicio del Temporizador LM555

**ID de Documento:** `KB-TATTO-02-THEORY`
**Alcance:** Arquitectura bipolar de 25 transistores BJT ($Q_1$–$Q_{25}$), ecuaciones dinámicas paramétricamente agnósticas y efectos no ideales.

**Límite de evidencia:** Q1–Q25 y sus parámetros representan un modelo didáctico. La hoja técnica confirma las funciones del temporizador, pero no acredita esa asignación o los parámetros de proceso de una variante comercial. La ejecución SPICE permanece pendiente.

## 1. Contexto Histórico y Principio de Invariancia de Escala
Diseñado por Hans R. Camenzind en 1971 para Signetics (comercializado en 1972 como SE555/NE555 y fabricado por Texas Instruments como LM555), el temporizador 555 resolvió el problema de lograr retardos temporales precisos e independientes de la tensión de alimentación $V_{CC}$ utilizando únicamente procesos bipolares planares económicos.

La idea central es **ratiométrica**: al derivar simultáneamente los umbrales de conmutación ($V_{\mathrm{TH}}=\tfrac{2}{3}V_{CC}$, $V_{\mathrm{TR}}=\tfrac{1}{3}V_{CC}$) y la corriente de carga del capacitor externo desde el mismo riel $V_{CC}$, el factor $V_{CC}$ se cancela algebraicamente en todas las ecuaciones temporales ideales. Los tiempos de conmutación dependen únicamente de constantes de tiempo $RC$ externas y de constantes logarítmicas puras ($\ln 2$ y $\ln 3$).

## 2. Desglose de la Arquitectura Interna de Silicio (25 Transistores BJT)
En la asignación canónica del presente proyecto (alineada con los esquemáticos históricos de Signetics/TI y con el gemelo digital `simulations/spice/lm555_silicon_core.cir`), los 25 transistores bipolares $Q_1$–$Q_{25}$ se organizan en seis bloques funcionales:

### 2.1 Divisor Resistivo Interno ($3\times R$)
Tres resistores monolíticos idénticos $R_7 = R_8 = R_9 = R$ (nominalmente $\approx 5\text{ k}\Omega$ en versión bipolar, de donde proviene el nombre comercial «555»; $\approx 100\text{ k}\Omega$ en la variante CMOS TLC555) en serie entre `VCC` (pin 8) y `GND` (pin 1) fijan, con el pin `CTRL` (pin 5) abierto y corrientes de base despreciables:
$$V_{\mathrm{TH}} = \frac{R_8 + R_9}{R_7 + R_8 + R_9} V_{CC} = \frac{2}{3}V_{CC}, \qquad V_{\mathrm{TR}} = \frac{R_9}{R_7 + R_8 + R_9} V_{CC} = \frac{1}{3}V_{CC}.$$
La alta simetría de *matching* en un mismo sustrato de silicio ($<1\%$) permite que el cociente $2/3 : 1/3$ se conserve con notable estabilidad térmica y entre lotes.

### 2.2 Comparador de Umbral (Par Diferencial NPN Darlington + Espejo PNP)
- **$Q_1, Q_2$ (entrada `THRES`, pin 6)** y **$Q_3, Q_4$ (referencia `CTRL`/$\frac{2}{3}V_{CC}$)** forman un par diferencial NPN en configuración Darlington. El uso de pares Darlington incrementa la impedancia de entrada efectiva y reduce la corriente de polarización de base ($I_B \approx I_{\mathrm{tail}}/(2\beta^2)$, típicamente decenas a centenas de nA) para no cargar redes $RC$ de alta impedancia.
- **$Q_5, Q_6$** forman una carga activa de espejo de corriente PNP lateral (emisor común en `VCC`, $Q_5$ conectado en diodo).
- **$Q_7, Q_8$** constituyen la fuente de corriente de cola hacia `GND` ($Q_8$ en diodo de referencia y $Q_7$ espejo de cola).
- **Polaridad lógica:** cuando $v_{\mathrm{THRES}} > V_{\mathrm{TH}}$, $Q_1,Q_2$ conducen la corriente de cola; $I_{C5}$ crece, $Q_6$ refleja dicha corriente hacia el nodo de salida del comparador y, a través del diodo de aislamiento $D_{\mathrm{TH}}$ (que bloquea descargas inversas en la banda muerta) y $R_{\mathrm{TH}}$, eleva la base de $Q_{16}$.

### 2.3 Comparador de Disparo (Par Diferencial PNP Darlington + Espejo NPN)
- **$Q_{10}, Q_{11}$ (entrada `TRIG`, pin 2)** y **$Q_{12}, Q_{13}$ (referencia $\frac{1}{3}V_{CC}$)** forman un par diferencial PNP Darlington capaz de operar con tensiones de modo común cercanas a `GND` ($0\text{ V}$).
- **$Q_9, Q_{18}$** proporcionan la fuente de corriente de cola desde `VCC`.
- **$Q_{15}, Q_{19}$** forman un espejo de corriente NPN de carga activa (`Q15` en diodo, `Q19` con colector conectado a la base de $Q_{16}$).
- **Prioridad lógica:** cuando $v_{\mathrm{TRIG}} < V_{\mathrm{TR}}$, $Q_{10},Q_{11}$ se polarizan con mayor fuerza, aumentando $I_{C15}$; $Q_{19}$ refleja esa corriente y **drena directamente la base de $Q_{16}$ hacia `GND`**. Como la capacidad de sumidero de $Q_{19}$ supera la corriente limitada por $R_{\mathrm{TH}}$, **`TRIG` domina sobre `THRES`** si ambas entradas se activan simultáneamente.

### 2.4 Biestable SR y Sobrescritura de Reinicio (`RST`, pin 4)
- **$Q_{16}, Q_{17}$** (NPN acoplados de forma cruzada con cargas $R_{L1}, R_{L2}$ y resistores de realimentación $R_{C1}, R_{C2}$) implementan el biestable SR interno. Sea `QINT` el nodo de colector de $Q_{17}$ (`QINT = 1` implica descarga activa y salida baja; `QINT = 0` implica descarga abierta y salida alta).
- **$Q_{25}$ (PNP de reinicio)** tiene base en `RST` (pin 4), colector en `GND` y emisor en el nodo complementario `QB` (colector de $Q_{16}$). Al llevar `RST` por debajo de $\approx 0.7\text{ V}$, $Q_{25}$ sujeta `QB` a un nivel bajo, corta $Q_{17}$ independientemente de `TRIG` y `THRES`, eleva `QINT` y fuerza la descarga activa y salida baja (**máxima prioridad**).

### 2.5 Etapa de Descarga ($Q_{14} \equiv Q_{\mathrm{dis}}$)
- **$Q_{14}$** es un transistor NPN de colector abierto (`DISCH`, pin 7) y emisor a `GND`, excitado desde `QINT`. Cuando `QINT` está en nivel alto, $Q_{14}$ satura ($V_{CE,\mathrm{sat}}$ típico de $0.1\text{ V}$ a $0.3\text{ V}$ dependiendo de $I_{\mathrm{dis}}$) y ofrece una trayectoria de descarga al capacitor externo. En nivel bajo, $Q_{14}$ permanece en corte (alta impedancia).

### 2.6 Etapa de Salida Tótem-Pole ($Q_{20}$–$Q_{24}$)
- **$Q_{20}$** actúa como inversor separador de fase (*phase splitter*): colector en `N_HI` (con carga hacia `VCC`) y emisor en `N_LO` (con carga hacia `GND`).
- **$Q_{21}, Q_{22}$** forman el par Darlington NPN de empuje superior (*pull-up*, con diodo de desplazamiento/aislamiento $D_1$); **$Q_{23}$** actúa como limitador de corriente en cortocircuito midiendo la caída en una pequeña resistencia sensora $R_{\mathrm{sc}}$.
- **$Q_{24}$** es el transistor NPN inferior de absorción (*pull-down*) conectado a `OUT` (pin 3).
- Cuando $Q_{20}$ satura (`QINT = 1`), $N_{\mathrm{LO}}\approx V_{BE24}$ enciende $Q_{24}$, mientras $N_{\mathrm{HI}}\approx V_{BE24}+V_{CE,\mathrm{sat},20}\approx 0.8\text{ V} < 2V_{BE}$, apagando limpiamente $Q_{21},Q_{22}$. Cuando $Q_{20}$ está en corte (`QINT = 0`), $Q_{24}$ se apaga y $Q_{21},Q_{22}$ conducen la salida hacia $\approx V_{CC}-2V_{BE}$ (en el LM555 bipolar real, típicamente $V_{CC}-1.7\text{ V}$ bajo carga moderada).

## 3. Derivaciones Analíticas Exactas (100 % Paramétricamente Agnósticas)
Para cualquier rama RC de primer orden con valor inicial $V_0$, valor asintótico $V_\infty$ y constante de tiempo $\tau > 0$:
$$v_C(t) = V_\infty + (V_0 - V_\infty)e^{-t/\tau}, \qquad t_{\mathrm{cross}}(V_f) = \tau \ln\!\left(\frac{V_\infty - V_0}{V_\infty - V_f}\right).$$

### 3.1 Modo Monoestable
En reposo, `QINT = 1`, $Q_{14}$ mantiene $v_C = 0$ (ideal). Un pulso negativo en `TRIG` ($< \frac{1}{3}V_{CC}$) apaga $Q_{14}$ y lleva `OUT` a nivel alto. El capacitor se carga hacia $V_\infty = V_{CC}$ con $\tau = R_A C$ hasta cruzar $V_f = V_{\mathrm{TH}} = \frac{2}{3}V_{CC}$:
$$T_{\mathrm{mono}} = R_A C \ln\!\left(\frac{V_{CC} - 0}{V_{CC} - \frac{2}{3}V_{CC}}\right) = R_A C \ln(3) \approx 1.0986122887\,R_A C.$$

### 3.2 Modo Astable
Con $R_A$ entre `VCC` y `DISCH`, $R_B$ entre `DISCH` y `THRES`/`TRIG`, y $C$ entre `THRES`/`TRIG` y `GND`, en régimen periódico $v_C$ oscila entre $V_{\mathrm{TR}} = \frac{1}{3}V_{CC}$ y $V_{\mathrm{TH}} = \frac{2}{3}V_{CC}$:
- **Semipulse alto (carga vía $R_A+R_B$, $V_\infty=V_{CC}$, $\tau_{\mathrm{ch}}=(R_A+R_B)C$):**
  $$t_H = (R_A+R_B)C \ln\!\left(\frac{V_{CC}-\frac{1}{3}V_{CC}}{V_{CC}-\frac{2}{3}V_{CC}}\right) = (R_A+R_B)C\ln(2).$$
- **Semipulse bajo (descarga vía $R_B$ hacia $Q_{14}$ en `GND`, $V_\infty=0$, $\tau_{\mathrm{dis}}=R_B C$):**
  $$t_L = R_B C \ln\!\left(\frac{0-\frac{2}{3}V_{CC}}{0-\frac{1}{3}V_{CC}}\right) = R_B C\ln(2).$$
- **Periodo, frecuencia y ciclo de trabajo:**
  $$T = t_H + t_L = (R_A + 2R_B)C\ln(2), \qquad f = \frac{1}{(R_A + 2R_B)C\ln(2)}, \qquad D = \frac{t_H}{T} = \frac{R_A + R_B}{R_A + 2R_B}.$$
Dado que $R_A > 0$ y $R_B > 0$, la configuración estándar satisface estrictamente $\frac{1}{2} < D < 1$.

## 4. Efectos No Ideales y Modulación por Pin `CTRL`
### 4.1 Saturación de Descarga ($V_{CE,\mathrm{sat}} > 0$)
Si el transistor $Q_{14}$ mantiene una tensión de saturación finita $V_{\mathrm{sat}} \equiv V_{CE,\mathrm{sat}}$ (con $V_{\mathrm{sat}} < \frac{1}{3}V_{CC}$), la descarga tiende asintóticamente a $V_\infty = V_{\mathrm{sat}}$:
$$t_L^{\mathrm{sat}} = R_B C \ln\!\left(\frac{\frac{2}{3}V_{CC} - V_{\mathrm{sat}}}{\frac{1}{3}V_{CC} - V_{\mathrm{sat}}}\right) > R_B C \ln(2),$$
mientras que $t_H$ permanece inalterado mientras $v_C$ aún cruce $\frac{1}{3}V_{CC}$. Si $V_{\mathrm{sat}} \ge \frac{1}{3}V_{CC}$ (o si $I_{\mathrm{dis}} = V_{CC}/R_A$ es excesiva), el comparador de disparo nunca vuelve a conmutar y la oscilación colapsa.

### 4.2 Modulación por Tensión de Control (`CTRL`, pin 5)
Aplicar una tensión externa $V_{\mathrm{CTRL}} \in (0, V_{CC})$ en el pin 5 redefine $V_{\mathrm{TH}} = V_{\mathrm{CTRL}}$ y $V_{\mathrm{TR}} = \frac{1}{2}V_{\mathrm{CTRL}}$:
$$t_H(V_{\mathrm{CTRL}}) = (R_A+R_B)C \ln\!\left(\frac{V_{CC}-\frac{1}{2}V_{\mathrm{CTRL}}}{V_{CC}-V_{\mathrm{CTRL}}}\right), \qquad t_L(V_{\mathrm{CTRL}}) = R_B C \ln\!\left(\frac{V_{\mathrm{CTRL}}}{\frac{1}{2}V_{\mathrm{CTRL}}}\right) = R_B C\ln(2).$$
Notablemente, en el modelo ideal $t_L$ permanece **invariante** frente a $V_{\mathrm{CTRL}}$, permitiendo modulación por ancho de pulso (PWM) o frecuencia (FM) mediante el pin 5.

## 5. Variantes Tecnológicas de la Familia 555
| Parámetro típico | LM555 / NE555 (Bipolar) | TLC555 / ICM7555 (CMOS) |
| :--- | :--- | :--- |
| Divisor interno $3\times R$ | $\approx 5\text{ k}\Omega$ c/u | $\approx 100\text{ k}\Omega$ c/u |
| Rango $V_{CC}$ | $4.5$ a $16\text{ V}$ | $2$ a $15\text{ V}$ (TLC555) |
| Corriente de salida máx. | $\sim 200\text{ mA}$ | $\sim 10$–$100\text{ mA}$ (asim.) |
| Impedancia de entrada | $\sim 10\text{ M}\Omega$ (Darlington) | $\sim 10^{12}\,\Omega$ (MOSFET) |
| Consumo de corriente | $\sim 3$–$10\text{ mA}$ | $\sim 100$–$360\text{ }\mu\text{A}$ |
