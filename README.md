# TATTO-02 | Temporizador bipolar 555

[Atlas Tatto](https://github.com/alonsoalvaradohr/Tatto) · Electrónica analógica y digital

## Lámina funcional verificada

[![Arquitectura funcional NE555](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.png)](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.pdf)

[PDF vectorial](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.pdf) · [Fuente LaTeX](figures/tikz/IC-555-01/IC-555-01_NE555_architecture.tex) · [Referencias](figures/tikz/IC-555-01/IC-555-01_referencias.md)

## Dossier técnico candidato

[Documento PDF](main.pdf) · [Fuente](main.tex) · [Figura conceptual](figures/tikz/master_lm555_silicon.pdf)

Modelo didáctico bipolar de 25 BJTs, derivaciones de temporización RC, modos monoestable/astable, saturación y modulación CTRL. No representa un netlist de fabricación ni acredita el diseño interno de un fabricante concreto.

| Evidencia | Estado |
|---|---|
| Compilación autónoma de IC-555-01 | Verificada |
| Python/SciPy: modelo RC ideal, cuatro configuraciones | Reproducido el 27/12/2026 |
| MATLAB: comparación RC ideal | Métrica histórica 2,230e-12; no reejecutada en esta revisión |
| SPICE a nivel transistor, contraste <5% | Pendiente; netlist genérico incluido |
| Aceptación integral | Pendiente de revisión y aprobación humana |

El resultado Python/MATLAB no certifica la topología de transistores. La hoja técnica [TI NE555](https://www.ti.com/lit/ds/symlink/ne555.pdf) respalda la descripción funcional; los parámetros Gummel-Poon son genéricos.

## Reproducción

    python simulations/python/validate_lm555_agnostic.py
    matlab -batch "run('simulations/matlab/validate_lm555_agnostic.m')"
    ngspice -b simulations/spice/lm555_silicon_core.cir
    lualatex -interaction=nonstopmode -halt-on-error main.tex
    lualatex -interaction=nonstopmode -halt-on-error main.tex
    pdfdetach -list main.pdf

[Revisión técnica](AUDIT_CANDIDATE.md) · [Criterios de aceptación](GOAL.md) · [Plan](PLAN.md)
