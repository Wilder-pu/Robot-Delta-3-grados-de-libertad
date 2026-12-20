# Pendientes del Artículo 1 (revisión del 14/12/2026)

Leyenda: 🔴 bloquea las corridas, 🟠 hay que resolverlo antes de congelar el protocolo, 🟢 se mide durante la campaña.

## A. Software y firmware

- [ ] 🔴 **El lazo abierto no puede correr a 300 mm/s.** En `robot_config.json`, los valores `vmax=90 °/s` y `amax=400 °/s²` solo limitan al modo «Solo cinemática». Con ellos se rechazan el cuadrado, el círculo y el hexágono a 300 mm/s. El lazo cerrado usa `vmax=2500 cuentas/s` y `slew=40000`, y sí pasa. Hay que fijar los mismos límites para los dos modos.
- [ ] 🔴 **El lazo abierto se aborta justo cuando pierde pasos.** El banco detiene la pasada si `|e| > 40` cuentas, y el firmware para con la ventana `W 120`. En lazo abierto, `e` es la diferencia entre el encoder y los pasos mandados, que es precisamente lo que se quiere medir. Para las pruebas 02 y 03 hace falta un modo de registro con un límite de seguridad mayor y explícito.
- [ ] 🔴 **Error base de unos 1,1 mm RMS en lazo abierto, aun a 30 mm/s.** Los pilotos del 7/12 dieron 1,12 mm RMS a 30 mm/s y 1,18 mm RMS a 120 mm/s. Que el error no crezca con la velocidad sugiere un desfase sistemático, no un retraso dinámico. Posibles causas: la sincronía entre pasos y encoders tras la aproximación en lazo cerrado, o el instante de muestreo de la referencia. Hay que diagnosticarlo antes de comparar.
- [ ] 🔴 **Faltan trayectorias.** Se necesitan punto a punto ISO 9283 (5 puntos × 30 llegadas con esperas), N vueltas seguidas de una figura (20 vueltas), una espera larga para la perturbación y velocidades mayores de 300 mm/s para el estrés. Hoy la velocidad está limitada entre 5 y 300 mm/s.
- [ ] 🟠 **Faltan datos por corrida.** No se registran la sesión, el orden, la carga, la altura z como campo, las observaciones ni la exclusión con su motivo. Tampoco la referencia articular q, los pasos mandados, el giroscopio, el tiempo de cómputo por ciclo ni el hash del software de la Pi.
- [ ] 🟠 **Generador del protocolo.** `interfaz_paper.py` está hecho para PD→PI frente a MPC a 90, 150 y 300 mm/s. Hay que adaptarlo a lazo abierto frente a cerrado a 90, 180 y 300 mm/s, con semilla, orden aleatorio y dos sesiones.
- [ ] 🟠 **No hay forma de compilar ni cargar el firmware en esta Pi.** No están instalados arduino-cli, el core STM32 ni dfu-util. Solo está openocd, que necesita un ST-Link. El diagnóstico de homing añadido al `.ino` sigue sin cargarse. Tampoco se sabe con certeza si la placa tiene el `.ino` actual: solo responde «DELTA-FW 4».
- [ ] 🟠 **Dos copias del software.** El visor web (`delta-rpi5.service`) corre desde `/home/wilder/DELTA`, que tiene una versión más antigua de `cinematica.py`, `delta_fisico.py`, `imu_bno055.py`, `mpc_delta.py` y `web.py`. Hay que decidir una sola fuente, `Articulo_1/codigo`.

## B. Hardware y montaje

- [ ] 🔴 **Homing intermitente.** M2 no alcanza el final de carrera, y antes M3 también falló. Esto detuvo la serie del 9/12. Hay que revisar el cableado y el montaje del final de M2 y medir la repetibilidad con 10 homings.
- [ ] 🟠 **Cámara.** La Trust USB que está conectada soporta 1920×1080 a 30 fps en MJPG, pero el banco graba a 640×480. A 300 mm/s solo se detectó el marcador en 9 de 50 cuadros. Hace falta exposición corta, más luz y grabar en 1080p.
- [ ] 🟠 **Sincronía con LED.** No hay LED de sincronía. Se propone uno en un GPIO de la Pi, porque la Pi pone la marca de tiempo a los encoders, o en un pin libre de la STM32 si se puede cargar firmware.
- La carga no es un factor del estudio (decisión del 14/12/2026): todas las corridas se hacen sin carga añadida.

## C. Base común (se mide una vez)

- [x] **Espacio de trabajo real**: fase 1 (exploración manual) y volumen de pruebas definido el 14/12/2026 (figuras en z = −350 mm y cubo ISO de 150 mm). Ver [INFORME_SESION_2026-12-14.md](INFORME_SESION_2026-12-14.md).
- [ ] Completar los contornos en lazo abierto (z −330 a −450) y en lazo cerrado (z −290 a −450), y los círculos de la fase 2 en z −350 y −425.
- [ ] Revisar el final de carrera de M3 (85 fallos históricos, 66 de M3) y la corriente y los DIP del DM556 de M2 (ángulo de carga de 33 a 41 cuentas en lazo abierto).

- [ ] **Encoder:** comprobar el PPR real (2000 o 600) girando un motor exactamente 25 000 pasos (1 vuelta) y contando las cuentas, que deberían ser 8000.
- [ ] **Geometría:** Rb del CAD (86,5 mm) o medido (87,502 mm), ángulo de HOME y medidas con incertidumbre.
- [ ] **Masas, datos del motor y del driver:** modelo NEMA23, corriente, micropasos y DIP del DM556, y BOM.
- [ ] **Calibración de la cámara:** intrínseca con el tablero (al menos 15 fotos) y homografía al plano de Z = −255,94 mm.
- [ ] **Calibración cinemática estática:** 20 a 30 puntos en 2 o 3 alturas, comparando comando, FK y cámara.
- [ ] **IMU:** ruido y sesgo en reposo, frecuencia real y alineación de ejes.
