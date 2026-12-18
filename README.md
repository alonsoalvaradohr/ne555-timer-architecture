# Proyecto 02: Circuito Integrado Temporizador LM555 (y Variantes 555)

**Dominio:** Electrónica Analógica-Digital  
**Estado:** FASE 1: ESTRUCTURA MINIMA CREADA / PENDIENTE DE ESPECIFICACION DETALLADA  
**Gobernanza Raíz:** [../README.md](../README.md) | [../GOAL.md](../GOAL.md) | [../AGENTS.md](../AGENTS.md) | [../PLAN.md](../PLAN.md)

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