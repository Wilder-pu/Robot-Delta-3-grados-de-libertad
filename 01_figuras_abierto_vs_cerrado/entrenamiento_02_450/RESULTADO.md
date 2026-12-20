# Comprobación de 450 mm/s con las 4 figuras (18/12/2026) — EXCLUIDAS del análisis

Una réplica por celda, `corrida.py`, `protocolo/plan_entrenamiento_450.csv`, z = −350. Generador con tramo mínimo 0,2 s (el hexágono ahora sí llega a su velocidad nominal) y la estrella nueva (pentagrama de un trazo en circunferencia de R = 50 mm).

| id | modo | figura | contorno FK RMS / p95 / máx (mm) | contorno cámara RMS / p95 / máx (mm) | detección | cuadros en movimiento |
|---|---|---|---|---|---|---|
| E_007 | cerrado | círculo R50 | 0,48 / 0,98 / 1,15 | 1,38 / 2,72 / 3,91 | 99,8 % | 25 |
| E_008 | abierto | círculo R50 | 1,75 / 3,07 / 3,13 | 3,09 / 6,65 / 7,01 | 100 % | 26 |
| E_009 | cerrado | cuadrado 100 | 0,27 / 0,49 / 0,63 | 1,41 / 3,64 / 4,52 | 100 % | 33 |
| E_010 | abierto | cuadrado 100 | 2,13 / 3,43 / 3,88 | 3,20 / 6,30 / 6,60 | 100 % | 33 |
| E_011 | cerrado | hexágono 100 | 0,28 / 0,50 / 0,65 | 1,55 / 3,87 / 4,59 | 98,8 % | 27 |
| E_012 | abierto | hexágono 100 | 2,04 / 3,43 / 3,58 | 2,90 / 5,01 / 7,58 | 100 % | 29 |
| E_013 | cerrado | estrella R50 | 0,21 / 0,38 / 0,64 | 1,94 / 4,19 / 4,95 | 100 % | 38 |
| E_014 | abierto | estrella R50 | 1,80 / 2,84 / 3,11 | 2,77 / 5,13 / 6,16 | 95,8 % (3 cuadros) | 39 |

## Conclusión
- **Los 450 mm/s son viables con las 4 figuras:** las 8 corridas completas, sin alarmas ni huecos de cola, detección de la cámara 95,8–100 %. Entran en la Fase 3 las 8 velocidades 100–450 mm/s.
- **Cerrado a 450 mm/s:** 0,21–0,48 mm RMS por encoders (el círculo es el peor); **abierto:** 1,75–2,13 mm. Cociente abierto/cerrado: 3,6× (círculo), 8× (cuadrado), 7× (hexágono), 8,5× (estrella).
- **Cámara a 450 mm/s:** solo 25–39 cuadros por corrida dentro del movimiento (a 30 fps) y el marcador avanza ~15 mm entre cuadros; el contorno por cámara tiene pocas muestras y una incertidumbre de sincronía de ±15 ms ≈ ±7 mm a lo largo del recorrido. La métrica principal de alta velocidad la dan los encoders; la cámara aporta la brecha (0,9–1,7 mm) y se interpreta con esa reserva. La corrida E_014 (95,8 %) es la más cercana al umbral del 95 %.
- Latencia cámara ↔ STM32: 0,175–0,185 s en las 8 corridas.
