# Auditoría candidata · TATTO-02 · 27/12/2026

**Cierre integral: FAIL. Entrega documental: candidata parcial. No se declara S7 ni aceptación final.**

## Reproducción de evidencia
- Python 3.14, NumPy 2.5.3, SciPy 1.18.1 y Matplotlib 3.11.1: ejecución satisfactoria del modelo ideal en cuatro configuraciones. JSON y gráfico reproducidos con SHA-256 idéntico a los originales antes de normalizar los finales de línea del JSON para asegurar coincidencia con los blobs Git.
- Errores relativos máximos observados frente a teoría ideal: monoestable 6.979e-13, tH 8.990e-13, tL 4.583e-13, frecuencia 8.372e-13.
- Comparación MATLAB/Python 2.230e-12: dato histórico conservado; MATLAB no se relanzó por recursos de estación.
- NGSPICE: ejecutable no disponible; falta comprobar el netlist y contrastar sus medidas en varios juegos según el criterio <5%.
- La topología Q1–Q25 y valores Gummel-Poon son reconstrucción didáctica, no parámetros de fabricante.
- Auditoría independiente textual (Antigravity, Gemini Hydrogen Low): FAIL para cierre integral; candidata parcial admisible si se explicitan límites y se comprueba compilación. No constituye auditoría exhaustiva de esquemas ni una validación física.

## Pendiente para aceptación
Verificar fuente y esquemático del modelo, efectuar pruebas SPICE en varias configuraciones, repetir contraste MATLAB cuando haya recursos, revisar de manera independiente todas las láminas y resolver desviaciones antes de la aprobación humana.

- Recompilación LuaLaTeX del dossier: dos pasadas sin errores, 20 páginas A4. Cinco adjuntos extraídos y comprobados por SHA-256 (5/5). Las 20 páginas renderizadas se inspeccionaron a escala de conjunto; no se detectó desbordamiento evidente. Figura maestra recompilada con etiqueta conceptual; su revisión topológica detallada sigue pendiente.
