# Informe 20/12/2026 (c) — Fase 4: pruebas 02 (vueltas) y 04 (ISO 9283) completas

## Condiciones
- Pi reiniciada antes de empezar (motores fríos); `delta-rpi5` detenido para liberar `/dev/delta_stm32` (sigue detenido, no restaurar sin que el usuario lo pida).
- Código congelado sin cambios; `corrida_fase4.py` con umbral de 40 cuentas, excepto **80 solo en la 04 en lazo abierto** (decisión del usuario, a declarar en el artículo).
- Cada corrida con homing previo; verificación XY al inicio de cada prueba (02: sesgo −0,06/−0,50 mm, residuo 0,34 mm; 04: sin abortos por sesgo).
- Al terminar: `E 0` enviado (`ok`), brazos sin par, motores apagados.

## Prueba 02 — 20 vueltas (12 corridas, `02_pasos_perdidos_y_deriva/sesion_1/`)
- Antes se hizo un ensayo en lazo cerrado (`ensayo_1`, P02_002, deriva ≈ 0): primera vez que la 02 se probó cerrada con el robot.
- Diseño: 2 modos × 2 velocidades (300, 450 mm/s) × 3 réplicas; sin abortos; detección de cámara 95–99,8 %.
- Resultados (`analisis/fase4_vueltas.py` → `analisis/salida/fase4_vueltas.csv`):

| Modo | v (mm/s) | M2 en la vuelta 20 (cuentas) | Deriva M2 (cuentas/vuelta) | Desplazamiento de la cámara en 20 vueltas (mm) |
|---|---|---|---|---|
| abierto | 300 | −21,0 | −0,25 | 2,2 |
| abierto | 450 | −23,7 | −0,43 | 2,0 |
| cerrado | 300 | 0,0 | 0,00 | 1,2 |
| cerrado | 450 | −0,5 | −0,02 | 1,1 |

- Abierto: el M2 arrastra el error sistemático conocido (≈ −21 a −24 cuentas) y además pierde 5–9 cuentas más en 20 vueltas; M1 y M3 derivan +0,05 a +0,18 cuentas/vuelta. Cerrado: deriva nula en los tres motores.
- La cámara ve un desplazamiento del orden de 1 mm también en cerrado, con sentido opuesto al del abierto; es la brecha cámara–encoders, sin explicar.

## Prueba 04 — ISO 9283 punto a punto (24 corridas, `04_iso9283_punto_a_punto/sesion_1/`)
- 2 modos × 2 velocidades (100, 300 mm/s) × 6 bloques de 5 ciclos = 30 llegadas por punto (P1 en (0,0); P2–P5 en (±60, ±60), z = −350). Sin abortos; detección 99–100 %.
- Error máximo del M2 en abierto: 24–27 cuentas (umbral 80). Análisis: `analisis/fase4_iso.py` → `analisis/salida/fase4_iso9283.csv`.
- Abierto: AP 1,8–3,3 mm (encoders y cámara coinciden), RP 0,25–0,43 mm (encoders) y 0,05–0,17 mm (cámara); casi sin efecto de la velocidad.
- Cerrado: AP por encoders 0,01–0,03 mm (el lazo cierra sobre ellos), por cámara 0,07–0,52 mm; RP por cámara 0,18–0,59 mm, del orden del ruido de la cámara en movimiento.

## Qué falta del Artículo 1 (estado tras esta sesión)
**Experimentos**
1. Prueba 03 (estrés de velocidad): subir `MAX_SPS`, recompilar y cargar el firmware (la Pi ya puede), definir el plan, congelarlo y medir. Antes, el plan debe tener huella del firmware nuevo.
2. Prueba 05 (perturbación): decidir el método (empujón a mano o masa colgada), diseñar y congelar el plan.
3. Fase 0.2: sincronía cámara–STM32 con LED (falta el LED); hoy hay un retardo ≈ 0,18 s sin incertidumbre.
4. Fase 0.5 (ficha): modelo exacto del NEMA 23 (preguntar al usuario), hash del firmware. Ángulo de HOME: faltan M3, repeticiones y marcar M2 (el código conserva 34,77°; medido M1 33,975°).
5. Fase 1: pendientes cargas y límite real de pasos/s (depende de subir `MAX_SPS`, igual que la 03).

**Preguntas abiertas (necesarias para interpretar)**
6. Brecha cámara–encoders en cerrado (≈ 0,36 mm por cada 100 mm/s en la Fase 3; ≈ 1 mm de corrimiento en la 02): causa sin explicar.
7. Corrimiento de la relación cámara–robot entre sesiones (≈ 1–2,7 mm; causa desconocida): hoy se corrige por traslación y se declara.
8. Diferencia sesión 1 frente a sesión 2 en cerrado (p = 0,003).
9. Revisar los cuadros perdidos de la cámara (`fallo_*.jpg` del ensayo de la 04).

**Análisis y redacción**
10. Figuras pendientes del plan: 1 (trayectorias superpuestas), 2 (error contra el tiempo/posición), 6 (nubes de llegadas ISO 9283 con AP/RP), 7 (perturbación), 8 (presupuesto de error), y la de pasos perdidos contra vueltas (02).
11. Estadística de la 02 y la 04 (hoy solo medias y tablas descriptivas; sin IC ni pruebas).
12. Borrador de métodos y resultados; declarar en el texto: umbral 80 en la 04 abierta, HOME 34,77° frente a ≈ 33,9° medido, corrección por traslación XY, carga no es factor, pérdida de pasos como resultado.
13. Actualizar `docs/PLAN_ARTICULO1.md`: sigue diciendo piso de ruido de la cámara ≈ 1 mm y cargas 0/200 g, contradicho por las mediciones (0,016 mm en reposo) y las decisiones del 14/12.

## Para retomar
Leer este informe y `INFORME_SESION_2026-12-20b.md`. Los motores están apagados; `delta-rpi5` detenido.

## Actualización posterior (20/12/2026)
- Ficha 0.5: motor NEMA 23 serie 57HS de JSS Motor, 1,8° (la página lista 57HS, no 23HS; el código exacto del modelo no se conoce). Se retira el hash del firmware de la ficha por indicación del usuario. M2 y M3 con el mismo ángulo de HOME que M1 (así estaba establecido).
- Retardo cámara–encoders ≈ 0,173 s por estimación (sin LED): el usuario lo da por bueno; la 0.2 queda cerrada con ese método.
- **Prueba 05 omitida:** el robot no está pensado para cargas; el estudio se limita a la precisión del movimiento. Queda fuera del artículo 1 (figura 7 también).
- Pendiente de lo anterior: solo la 03 (MAX_SPS + firmware), si el usuario la quiere, y el análisis/redacción.
