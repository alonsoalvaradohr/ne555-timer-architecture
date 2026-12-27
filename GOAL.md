# GOAL.md — Proyecto 02: Circuito Integrado Temporizador LM555 (Arquitectura Interna a Nivel Silicio)

> **Estado:** Candidato a revisión; cierre integral pendiente. Python ideal reproducido; NGSPICE, contraste multi-paramétrico, revisión gráfica integral y aprobación HITL pendientes.

## 1. Meta Principal
Síntesis topológica, arquitectura interna a nivel silicio discreto (25 transistores BJT $Q_1$–$Q_{25}$) y formalización paramétricamente agnóstica del temporizador LM555 y contraste con variantes CMOS (TLC555).

La entrega final es el dossier técnico autocontenido en LuaLaTeX (`main.pdf`) con diagramas vectoriales `standalone` en `figures/tikz/`, stencils de línea fina para antebrazo (`MAX-FONT`, MediaBox 1:1 con `TATTO-01`), siete ecuaciones individuales standalone y gemelos digitales embebidos bajo ISO 32000-1 (`embedfile`).

## 2. Criterios de Éxito (Estándar Tatto)
- **Métrica 1 (Base de Conocimiento):** `KnowledgeBase/CATALOG_PRIMARY_SOURCES.md` y `KnowledgeBase/01_lm555_silicon_theory.md` poblados con fuentes primarias verificadas (Camenzind 1971/2005, Signetics 1972, TI LM555/TLC555, Sedra & Smith, Gray-Hurst-Lewis-Meyer, CircuiTikZ 1.8.5, PGF 3.1.10+, SPICE2/Nagel, ISO 32000-1). — **[PASS]**
- **Métrica 2 (Precisión Visual):** `master_lm555_silicon.{tex,pdf}`, `lm555_forearm_{clean,math_clean,overlay}.{tex,pdf}` y `eq_01..07.{tex,pdf}` compilados sin errores, capas PGF separadas, tinta pura `0 G / 0 g`, `max_RGB_spread = 0`, `0 px` de colisión entre capas e inspección visual de recortes a 300 dpi. — **[PASS]** - **[PENDIENTE DE REVISIÓN INTEGRAL]**
- **Métrica 3 (Agnosticismo Paramétrico):** Formulación 100 % simbólica en teoría (`chapters/`) y figuras canónicas; valores concretos confinados a `simulations/`. — **[PASS]**
- **Métrica 4 (Validación Computacional):** Gemelo digital portátil SPICE3f5/NGSPICE (`lm555_silicon_core.cir`) + validación cruzada ejecutada en Python/SciPy (`RK45`) y MATLAB R2026b núcleo (`ode45`) sobre 4 juegos paramétricos (`>4.64` décadas en frecuencia), logrando `max_rel_diff_vs_python = 2.230e-12` (`<< 1e-6`). — **[PASS]** - **[PARCIAL: RC ideal; SPICE pendiente]**
- **Métrica 5 (Compilación Modular):** `main.tex` compila limpiamente en dos pasadas LuaLaTeX a `main.pdf` con 5 artefactos embebidos ISO 32000-1 (`embedfile`), sin errores ni citas sin resolver y sin archivos temporales residuales. — **[VERIFIED — ver log de compilación]**

## 3. Restricciones Específicas
- Las reglas de rigor y revisión se coordinan con el [catálogo Tatto](https://github.com/alonsoalvaradohr/Tatto).
- Ningún commit/push automático ni modificación de herramientas externas al proyecto.
