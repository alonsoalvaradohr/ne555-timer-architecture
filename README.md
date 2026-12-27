<div align="center">

# NE555 Timer Architecture
### Temporizador bipolar: comparadores, biestable SR y etapas funcionales

[![LaTeX](https://img.shields.io/badge/LaTeX-TikZ-479A5F?style=for-the-badge&logo=latex)](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.tex)
[![Lámina](https://img.shields.io/badge/Lamina-IC--555--01-005596?style=for-the-badge)](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.pdf)
[![Estado](https://img.shields.io/badge/Estado-Dossier_en_revision-64748B?style=for-the-badge)](PLAN.md)

[Atlas de ingeniería](https://github.com/alonsoalvaradohr/engineering-visual-atlas) · [Objetivo](GOAL.md) · [Plan](PLAN.md)

</div>

---

## Vista previa del esquema maestro

<div align="center">

[![NE555 Timer Architecture: figura original](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.png)](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.pdf)

*Lámina funcional original IC-555-01.*

[PDF vectorial](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.pdf) · [Fuente](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.tex)

</div>

Lámina autónoma IC-555-01 publicada. Es una representación funcional, no una extracción certificada de la topología transistor a transistor.

---

## Arquitectura conceptual

Navegación conceptual de los bloques; la representación técnica exacta está en la figura original.

~~~mermaid
flowchart LR
    A["Divisor de referencia"] --> B
    B["Comparadores de umbral y disparo"] --> C
    C["Biestable SR"] --> D
    D["Etapa de salida y descarga"]
    classDef a fill:#1e293b,stroke:#3b82f6,color:#f8fafc
    classDef b fill:#0f172a,stroke:#10b981,color:#f8fafc
    class A,B a
    class C,D b
~~~

---

## 1. Alcance Preliminar

Síntesis topológica, arquitectura interna a nivel transistor/comparador/flip-flop SR y formalización paramétrica del temporizador LM555 y sus variantes (NE555, TLC555/CMOS).

## 2. Estándares Previstos

- **Motor documental:** LuaLaTeX modular (main.tex -> main.pdf) con patrón wrapper + body y embebido ISO 32000-1 (embedfile).
- **Síntesis gráfica:** CircuiTikZ (IEEE Std 315), ruteo ortogonal Manhattan y capas PGF.
- **Validación computacional:** Netlists SPICE (.cir) y scripts MATLAB/Simscape (.m).
- **Rigor paramétrico:** Formulación 100% simbólica/agnóstica en teoría y figuras canónicas; valores concretos confinados a simulations/.

## 3. Estructura del Proyecto

```text
02_circuito_integrado_lm555/
├── README.md          # Esta ficha del proyecto
├── GOAL.md            # Meta, criterios verificables y restricciones (pendiente de detalle)
├── PLAN.md            # Plan táctico de capítulos y Phase Gates (pendiente de detalle)
├── KnowledgeBase/     # Fuentes primarias y catálogo de referencias
├── preamble/          # Preámbulos modulares LaTeX
├── chapters/          # Capítulos del dossier
├── appendices/        # Anexos y modelos embebidos ISO 32000-1
├── figures/tikz/      # Figuras vectoriales standalone
├── simulations/       # Modelos verificables (spice, matlab)
└── attachments/       # Entregables consolidados
```

## Reproducir la lámina publicada

```bash
cd figures/tikz/IC-555-01
lualatex -interaction=nonstopmode -halt-on-error IC-555-01_NE555_architecture.tex
```

Se mantiene la validación del dossier como trabajo pendiente; no equivale a aprobar simulaciones SPICE o un modelo de transistor.


## Estado y continuidad

- [x] Lámina funcional autónoma original publicada.
- [ ] Dossier integral y verificación transistor a transistor pendientes de revisión. [Candidato de dossier](https://github.com/alonsoalvaradohr/ne555-timer-architecture/pull/1).

---

## Contribuciones y comunidad

[Guía de contribución](CONTRIBUTING.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Citación del repositorio](CITATION.cff)

Las sugerencias y revisiones documentadas son bienvenidas mediante issues y pull requests. No se considera aceptado un cambio hasta satisfacer los criterios del proyecto.


**Referencias técnicas:** [objetivo](GOAL.md) y [plan](PLAN.md). Los estándares y métodos previstos deben verificarse antes de declarar cumplimiento.


## Licencia y citación

[Licencia CERN-OHL-S-2.0 del proyecto de referencia original](https://github.com/alonsoalvaradohr/linear-regulated-power-supply/blob/v1.0.0/LICENSE). Este repositorio independiente no incorpora actualmente un archivo LICENSE propio; el enlace no amplía por sí mismo los permisos de reutilización.

<div align="center">
<sub>Alonso Alvarado Hernández · Ingeniería, documentación y reproducibilidad.</sub>
</div>
