# IC-555-01 — Fuentes y alcance

## Fuente primaria

Texas Instruments, **xx555 Precision Timers** (incluye NA555, NE555, SA555 y SE555), hoja técnica **SLFS022K, Rev. K**, revisada marzo de 2026.
[Hoja técnica oficial en PDF](https://www.ti.com/lit/ds/symlink/ne555.pdf)

La selección de variante para esta lámina es el **NE555 bipolar de TI**. El documento agrupa varios miembros de la familia xx555; las afirmaciones eléctricas del diagrama se limitan a las funciones comunes descritas por esa hoja y a sus niveles nominales.

## Trazabilidad del diagrama

| Detalle mostrado | Fuente de TI |
|---|---|
| Pines 1–8: GND, TRIG, OUT, RESET, CONT, THRES, DISCH y VCC | Fig. 6-1 y notas de encapsulado, p. 10 |
| Divisor de tres resistencias; comparador de TRIG, comparador de THRES, latch SR, driver OUT y switch Q1 de descarga | Fig. 6-1, “Simplified Schematic”, p. 10; bloque funcional, §6.2, pp. 10–11 |
| Niveles de trigger y threshold nominales ≈1/3 VCC y ≈2/3 VCC; ajuste por CONT | Overview, §6.1, p. 10; Fig. 6-1, p. 10 |
| RESET activo en LOW; salidas OUT/DISCH para las condiciones nominales; retención | Tabla 6-1, §6.4, p. 13 |
| Precedencia RESET > TRIG > THRES; en el caso TRIG bajo junto con THRES alto prevalece TRIG/SET | Nota bajo Fig. 6-1, p. 10; fila TRIG < 1/3 VCC con THRES irrelevante, Tabla 6-1, p. 13 |
| Conexiones externas monoestables | Fig. 6-2, §6.3.1, p. 11 |
| Conexiones externas astables | Fig. 6-5, §6.3.2, p. 12 |
| Conexión biestable | Derivación didáctica de la Tabla 6-1, p. 13; TI no identifica un circuito de aplicación biestable separado en esta hoja |

## Convenciones y límites

- TI llama CONT al pin 5; CTRL aparece aquí como alias solicitado en el ticket.
- Los cocientes 1/3 y 2/3 son referencias nominales/aproximadas. CONT modifica la referencia superior; no se presentan como límites exactos universales.
- La tabla no asigna un resultado para igualdad exacta en los umbrales.
- El transistor Q1 se muestra como bloque/interruptor de descarga funcional siguiendo la Fig. 6-1. El esquema no afirma un conteo de transistores ni una topología interna idéntica entre fabricantes. No se proporciona una reconstrucción transistorizada.
- La aplicación biestable usa TRIG normalmente alto con pulsador SET a GND y THRES normalmente bajo con pulsador de RESET a VCC; se deriva de la tabla funcional, y no se atribuye como figura de aplicación de TI.


## Reproducción

La fuente TikZ/CircuiTikZ IC-555-01_NE555_architecture.tex es autónoma (standalone) y compila con LuaLaTeX. El PDF y el PNG de revisión se generan desde esa fuente.
