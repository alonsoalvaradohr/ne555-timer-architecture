# PLAN.md — Proyecto 02: Circuito Integrado Temporizador LM555 (Arquitectura Interna a Nivel Silicio)

**Document ID:** `PLAN-TATTO-02-CANDIDATE`
**Dominio:** Electrónica Analógica-Digital
**Estado:** `CANDIDATE_PARTIAL_REVIEW`

---

## 1. Compuertas de Fase (Phase Gates)

| Compuerta | Fase | Entregables Clave | Estado |
| :--- | :--- | :--- | :--- |
| **Gate 0** | Especificación e I+D | `GOAL.md`, `PLAN.md`, `KnowledgeBase/CATALOG_PRIMARY_SOURCES.md`, `01_lm555_silicon_theory.md` | `[DONE]` |
| **Gate 1** | Preámbulos y Teoría | `preamble/{packages,macros,circuitikz_styles}.tex`, `chapters/01..04_*` (`wrapper` + `body`) | `[DONE]` |
| **Gate 2** | Síntesis Vectorial | `master_lm555_silicon`, `lm555_forearm_{clean,math_clean,overlay}`, `equations/eq_01..07` (PDF + PNG 300 dpi) | `[DONE]` |
| **Gate 3** | Validación Computacional | `simulations/spice/lm555_silicon_core.cir`, `simulations/python/validate_lm555_agnostic.py`, `simulations/matlab/validate_lm555_agnostic.m`, JSONs y `validation_lm555_modes.png` | `[PARCIAL: RC ideal; SPICE pendiente]` |
| **Gate 4** | Integración y Auditoría | `main.tex` -> `main.pdf` (ISO 32000-1, 5 adjuntos), autoverificación 300 dpi, purga de temporales | `[S7 PENDIENTE]` |

## 2. Resumen de Métricas Clave
- Invariancia verificada en 4 juegos ($\VCC\in[5,15]\text{ V}$, $R_A\in[1,100]\text{ k}\Omega$, $C\in[10\text{ nF},10\text{ }\mu\text{F}]$, $4.6405$ décadas en $f$).
- Correlación Python/SciPy (`RK45`) vs. MATLAB R2026b (`ode45`): `max_rel_diff_vs_python = 2.230e-12`. (métrica histórica, sin nueva ejecución MATLAB; no es validación SPICE).
- Stencils de antebrazo: MediaBox exacto `1516.535 x 892.913 pt`, `0 G / 0 g` puro, `max_RGB_spread = 0`, `0 px` colisión entre capas, `0 px` error de registro. (evidencia previa, sin nueva revisión integral de todos los stencils).
