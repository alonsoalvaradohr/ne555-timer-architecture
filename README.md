# NE555 Timer Architecture

**Temporizador bipolar · arquitectura funcional**

**Estado:** Lámina IC-555-01 publicada; dossier técnico en revisión. · `TATTO-02`

[Atlas de ingeniería visual](https://github.com/alonsoalvaradohr/engineering-visual-atlas) · [Objetivo](GOAL.md) · [Plan](PLAN.md)

[![Lámina funcional IC-555-01 del NE555 bipolar](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.png)](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.pdf)

[PDF vectorial](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.pdf) · [Fuente LaTeX](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.tex) · [Dossier candidato en revisión](https://github.com/alonsoalvaradohr/ne555-timer-architecture/pull/1)

La lámina es autónoma y representa la arquitectura funcional; no constituye una extracción ni una certificación de la topología transistor a transistor. El dossier integral aún no está publicado en la rama principal.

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

---

**Licencia:** [licencia publicada del Atlas (CERN-OHL-S-2.0)](https://github.com/alonsoalvaradohr/engineering-visual-atlas/blob/main/LICENSE). Este repositorio independiente no incorpora actualmente un archivo `LICENSE` propio; el enlace no amplía por sí mismo los permisos de reutilización.
