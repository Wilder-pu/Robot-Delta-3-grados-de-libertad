# Sesión 1 PRELIMINAR e interrumpida (18/12/2026) — no entra en el análisis final

34 corridas completas (S1_001–S1_034: 19 cerradas y 15 abiertas) y una incompleta (S1_035, abierto, cuadrado 400 mm/s: «Encoders fuera del margen»: el M2 llegó a 41 cuentas de error de seguimiento, umbral 40). La sesión se detuvo sola, sin daños. Se conserva como evidencia; la próxima sesión repite **todas** las corridas desde el principio.

## Por qué no se usa (y qué se aprendió)
- **Sin homing entre corridas, el lazo abierto arrastra un desfase que crece con el orden:** el error de seguimiento inicial del M2 pasó de −17 a −27 cuentas en 16 corridas abiertas (≈ −0,5 cuentas por corrida) y el desfase del efector al empezar subió de 1,6 mm (S1_003) a 3,1 mm (S1_032); el contorno por encoders de las corridas abiertas subió de 2,08 a 2,56 mm. En cerrado el desfase inicial es 0,04–0,14 mm.
- **La pérdida de pasos es un resultado del artículo, no un fallo a esconder:** se mide por corrida (`metricas.json → error_seguimiento_stm32`: e al inicio, al final, máximo y variación en la corrida) y se reporta.
- **Temperatura de los motores:** el usuario midió ≈ 50 °C al final de esta sesión (hipótesis, no comprobada: a mayor temperatura se degrada el lazo abierto; el cerrado la compensa porque las últimas pruebas ya iban a 50 °C sin que se viera pérdida de pasos). En la próxima sesión se mantiene la temperatura ideal y constante y se anota (`--nota`).
- Verificación XY al inicio de esta sesión (con `xy_04`): sesgo cámara − FK (0,10; −0,54) mm, RMS 0,59 mm. El intento anterior con `xy_03` había dado (−0,40; −1,25) mm y abortó antes de mover nada.

## Cambios de protocolo para la sesión definitiva
1. **Homing antes de cada corrida** (abierta y cerrada); `corrida.py` lo hace por defecto (`--sin-homing-por-corrida` para desactivarlo) y guarda las cuentas antes del cero en `corrida.json`.
2. Se mantiene el aborto de la sesión si el error de seguimiento supera 40 cuentas (si ocurre, se reanuda con `--sesion 1`: las corridas completas se omiten) y la pérdida de pasos queda registrada.
3. La temperatura de los motores se anota al empezar (y se mantiene constante).
