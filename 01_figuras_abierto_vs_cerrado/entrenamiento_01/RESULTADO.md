# Corridas de entrenamiento (18/12/2026) — EXCLUIDAS del análisis

Sesión única, un homing, `codigo/pruebas/corrida.py`, plan `protocolo/plan_entrenamiento.csv`, z = −350. Cerrado = candidato 02 (kpp 10, sin PI de velocidad); abierto = lazo abierto con el mismo generador de trayectorias. Una réplica por celda: **no son estadística**, solo comprueban que el sistema, el controlador y la cámara funcionan.

| id | modo | figura | v (mm/s) | contorno FK RMS / p95 / máx (mm) | contorno cámara RMS / p95 / máx (mm) | detección | latencia cámara |
|---|---|---|---|---|---|---|---|
| E_001 | cerrado | círculo R50 | 90 | 0,11 / 0,24 / 0,32 | 0,82 / 1,31 / 1,52 | 100 % | 0,175 s |
| E_002 | cerrado | círculo R50 | 300 | 0,32 / 0,66 / 0,84 | 1,04 / 1,78 / 4,58 | 100 % | 0,175 s |
| E_003 | cerrado | cuadrado 100 | 300 | 0,21 / 0,38 / 0,51 | 1,38 / 3,79 / 4,39 | 100 % | 0,175 s |
| E_004 | cerrado | hexágono 100 | 300 | 0,20 / 0,37 / 0,44 | 1,44 / 4,00 / 4,64 | 100 % | 0,175 s |
| E_005 | abierto | círculo R50 | 300 | 1,85 / 3,26 / 3,53 | 3,08 / 6,22 / 8,17 | 98,9 % (1 hueco) | 0,19 s |
| E_006 | abierto | cuadrado 100 | 300 | 2,26 / 3,52 / 4,06 | 2,74 / 4,36 / 6,54 | 100 % | 0,18 s |

## Lectura
- **El controlador cerrado funciona con figuras reales**, incluidas las esquinas a 300 mm/s (la resonancia de 17 Hz no aparece como problema): contorno por encoders 0,11–0,32 mm RMS. Las 6 corridas terminaron completas, sin huecos de cola ni alarmas.
- **Abierto vs cerrado a 300 mm/s (encoders):** círculo 1,85 → 0,32 mm (≈ 6×), cuadrado 2,26 → 0,21 mm (≈ 11×). Con la cámara la diferencia es menor (círculo 3,08 → 1,04; cuadrado 2,74 → 1,38) porque la cámara añade 0,7–1,2 mm de error propio.
- **Brecha cámara − encoders** (contorno): 0,71 (E_001), 0,73, 1,17, 1,25 mm en cerrado; 1,23 y 0,48 mm en abierto. Con el robot lento (E_001) ya es 0,7 mm: coincide con el error de la calibración XY validada de forma independiente (0,73 mm RMS, `docs/calibracion_camara.md` §5b), es decir, mayormente sesgo estático de la cámara; a 300 mm/s crece en las figuras con esquinas (p95 de 3,8–4,0 mm), con ruido de sincronía (±15 ms a 300 mm/s son 4,5 mm), desenfoque y el efector, que no se separan con estos datos.
- **Latencia cámara ↔ STM32 estimada: 0,175–0,19 s** (alineando la trayectoria de la cámara con la FK). Sustituye provisionalmente al paso 0.2 (sin LED); la dispersión entre corridas es de ±15 ms.
- E_005 tuvo 1 cuadro sin detectar en movimiento (98,9 %); los cuadros fallidos y el AVI se guardan solo si la detección baja de 95 %.
- El error de contorno es insensible a la sincronía; el error temporal (`seguimiento_temporal_fk_mm`) es mayor en abierto (hasta 3,1 mm RMS).

## Pendiente / límites
Réplicas y sesiones de la Fase 3 (144 corridas); el efecto de la carga; separar sesgo estático, sincronía y desenfoque de la cámara a alta velocidad (p. ej. con LED); el abierto se ejecutó por la ruta «cinemática» del Comparador (mismos pasos que el cerrado, sin realimentación).

**Corrección (18/12):** el generador de trayectorias imponía 0,4 s mínimos por tramo, así que el hexágono (lado 57,7 mm) nunca superaba ≈270 mm/s de velocidad pico: E_004 «300» fue en realidad ≈270 mm/s. Con el mínimo de 0,2 s (`trayectoria.py`, `t_min`) el hexágono llega a su velocidad nominal; se repite en `plan_entrenamiento_450.csv` (E_013). Círculo y cuadrado no cambian.
