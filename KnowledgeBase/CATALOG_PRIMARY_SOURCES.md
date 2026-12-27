# Catálogo de Fuentes Primarias — `TATTO-02` (LM555 a Nivel Silicio)

**ID de Documento:** `KB-TATTO-02-CATALOG`
**Dominio:** Electrónica Analógica-Digital / Circuitos Integrados Bipolares
**Estándar:** Citas primarias verificables (sin fuentes secundarias informales).

**Nota de trazabilidad:** el catálogo identifica antecedentes; no se ha verificado una correspondencia 1:1 entre Q1–Q25 y el silicio de un producto comercial. Los modelos genéricos no constituyen parámetros de fabricante.

| ID | Autor(es) / Entidad | Título y Datos Bibliográficos | Tipo | Uso Principal en `TATTO-02` |
| :--- | :--- | :--- | :--- | :--- |
| `[REF-01]` | Hans R. Camenzind | *Designing Analog Chips*, Virtualbookworm Publishing, 2005 (Cap. 11: *Timers and Oscillators*, pp. 11-1–11-14; diseño original 1971, Patente US 3,864,637 *Integrated Circuit Timer*, 1975). | Libro / Patente | Topología original de 25 BJTs, justificación del divisor $3\times 5\text{ k}\Omega$, diseño de comparadores PNP/NPN y ausencia de capacitores internos grandes. |
| `[REF-02]` | Signetics Corporation | *SE555/NE555 Timer — Linear Integrated Circuits Data Book*, Sunnyvale, CA, 1972 (primera hoja de datos comercial del 555). | Datasheet histórico | Esquema equivalente original a nivel transistor, nomenclatura canónica de pines 1–8 (`GND`, `TRIG`, `OUT`, `RST`, `CTRL`, `THRES`, `DISCH`, `VCC`) y rangos eléctricos nominales. |
| `[REF-03]` | Texas Instruments | *LM555 Timer Datasheet (SNAS548D / Revised 2015)* y *NE555, SA555, NA555, SE555 Precision Timers (SLFS022I)*, Texas Instruments Inc. | Datasheet vigente | Referencia industrial moderna: esquema funcional/transistor, límites $V_{CC}\in[4.5,16]\text{ V}$, $V_{CE,\mathrm{sat}}$ de descarga, $I_{\mathrm{OUT}}\le 200\text{ mA}$, derivas térmicas típicas ($\sim 50\text{ ppm}/^\circ\text{C}$) y ecuaciones nominales monoestable/astable. |
| `[REF-04]` | Texas Instruments | *TLC555 LinCMOS Timer Datasheet (SLFS043H)*, Texas Instruments Inc. | Datasheet variante CMOS | Comparación breve de variantes 555: impedancia de entrada ($\sim 10^{12}\,\Omega$ CMOS vs. $\sim 10\text{ M}\Omega$ bipolar), consumo de corriente y eliminación del pico de cruce (*shoot-through*). |
| `[REF-05]` | Adel S. Sedra y Kenneth C. Smith | *Microelectronic Circuits*, 8th ed., Oxford University Press, 2020 (Caps. 7–9, 14: espejos de corriente, pares diferenciales con carga activa y multivibradores). | Texto canónico | Análisis en gran y pequeña señal de pares diferenciales Darlington, cargas activas de espejo de corriente, biestables SR y respuesta exponencial RC de primer orden. |
| `[REF-06]` | Paul R. Gray, Paul J. Hurst, Stephen H. Lewis y Robert G. Meyer | *Analysis and Design of Analog Integrated Circuits*, 5th ed., Wiley, 2009 (Caps. 4 y 6: fuentes de corriente bipolares, comparadores integrados y etapas push-pull). | Texto canónico | Comportamiento de transistores NPN verticales vs. PNP laterales en procesos bipolares estándar, efecto Early, saturación $V_{CE,\mathrm{sat}}$ y etapas de salida clase AB/tótem-pole con limitación de corriente. |
| `[REF-07]` | Massimo Redaelli, Stefan Lindner, Romano Giannetti et al. | *CircuiTikZ — Draw electrical networks with TikZ* (Manual CTAN v1.8.5), 2025. | Manual técnico CTAN | Síntesis de esquemáticos IEEE Std 315 con símbolos BJT, diodos, resistores, capacitores y anclajes ortogonales Manhattan. |
| `[REF-08]` | Till Tantau et al. | *The TikZ and PGF Packages Manual* (CTAN `pgf` v3.1.10+), 2023. | Manual técnico CTAN | Separación de capas PGF (`background`, `main`, `foreground`), geometría de nodos y BoundingBox exacto para `standalone`. |
| `[REF-09]` | ISO/IEC | *ISO 32000-1:2008, Document management — Portable document format — Part 1: PDF 1.7* (paquete CTAN `embedfile`). | Norma internacional | Incrustación física verificable de artefactos digitales (`.cir`, `.py`, `.m`, `.json`) dentro de `main.pdf`. |
| `[REF-10]` | Laurence W. Nagel | *SPICE2: A Computer Program to Simulate Semiconductor Circuits*, Memorandum ERL-M520, UC Berkeley, 1975 (base de SPICE3f5/NGSPICE). | Memoria técnica | Modelos Gummel-Poon NPN/PNP, integración numérica implícita Gear (`.options method=gear`) y condiciones iniciales transitorias (`uic`). |

## Notas de Integridad Bibliográfica
- Todas las claves bibliográficas se reflejan 1:1 en `main.tex` (`\begin{thebibliography}`) para garantizar cero citas sin resolver (`?`).
- Los valores numéricos típicos de hoja de datos (por ejemplo, $R_7=R_8=R_9 \approx 5\text{ k}\Omega$ en el NE555/LM555 bipolar o $100\text{ k}\Omega$ en el TLC555 CMOS) se reportan exclusivamente como rangos de proceso físico; el modelo teórico principal y las figuras canónicas permanecen 100 % paramétricamente agnósticos.
