# Actuadores y geometría (ficha 0.5, parcial) — 20/12/2026

- **Motores:** NEMA 23 serie **23HS**, bipolares, paso de **1,8°** (200 pasos/vuelta), 3 unidades (dato dado por el usuario el 20/12/2026). Referencia completa, corriente nominal y par de retención: sin confirmar (no están en la placa o no se leyeron).
- **Drivers:** DM556 (3), configurados por el usuario a **25 000 pulsos por vuelta** (micropaso 125) y **4,3 A** de corriente.
- **Encoders:** GHST58-6G2000BMP526, 2000 pulsos por canal, x4 = 8000 cuentas/vuelta (0,045°), con índice Z; montados en el eje del motor, sin reducción.
- **Controlador:** STM32F407 (F4VE), firmware `delta_stm32f4ve.ino` (DELTA-FW 4, tick 20 kHz, MAX_SPS 8000). Host: Raspberry Pi 5.
- **Geometría:** la del CAD (Rb 86,5 mm, L1 137,746 mm, L2 340 mm, Re 25,786 mm), validada por el usuario (20/12/2026) como correcta. Una medición previa dio Rb = 87,502 mm (1 mm más) y no se adopta.
- **Firmware:** `codigo/delta_stm32f4ve.ino`, SHA-256 `e9798761628d88fd44c5f65c7bcb3bc1a4f80bee1335029d842669a993cd142f` (último commit del archivo `4d0bcaa`). Es el hash del código fuente; la placa responde «DELTA-FW 4» pero el binario cargado no se puede comprobar byte a byte.
- **Ángulo de HOME:** el código usa 34,77° sobre la horizontal; el encoder dio 33,975° (M1) y el usuario ≈ 33,9°. Se conserva 34,77° (ver `angulo_home/RESULTADO.md`). M2 y M3 se asumen iguales a M1 por simetría geométrica (decisión del usuario, 20/12/2026); no se midieron.
