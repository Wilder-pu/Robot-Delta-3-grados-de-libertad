# Robot delta: ¿los encoders mejoran la precisión real del efector? (Artículo 1)

Este repositorio reúne las pruebas, los datos y los resultados de un estudio que compara dos formas de mover un robot delta de 3 grados de libertad: **lazo abierto** (se mandan pasos a los motores y se confía en que se cumplen) y **lazo cerrado** (los encoders de cada motor corrigen la posición). La pregunta es si cerrar el lazo mejora la precisión que realmente tiene el efector, medida con una cámara independiente.

## Plataforma
| Elemento | Detalle |
|---|---|
| Robot | Delta de 3 GDL; recorrido de cada brazo ≈ 30°; trabajo a z = −350 mm |
| Cómputo | Raspberry Pi 5 (trayectorias, registro, cámara) y STM32F407 «F4VE» (genera los pulsos y corre el lazo de control) |
| Actuación | 3 motores NEMA 23 bipolares (1,8°, 4,2 A, 0,9 Ω, 3,8 mH, 2,8 N·m) con drivers DM556 a 25 000 pulsos/vuelta |
| Medición propia | Encoders de 8000 cuentas/vuelta (≈ 0,32 cuentas por paso); IMU BNO055 en el efector |
| Medición independiente | Cámara USB 1080p a 30 fps que sigue un cuadrado negro de 10 mm en el efector; incertidumbre en reposo 0,016 mm RMS |

## Método
- **Controlador de lazo cerrado diseñado de cero** a partir de la identificación de los motores (ganancia, retardo, zona muerta, resonancia rotor–brazo de ≈ 17 Hz) y congelado antes de medir, con huellas SHA-256 del código (`protocolo/`, `00_base_comun/controlador/`).
- **Plan de corridas congelado** y orden aleatorio con semilla fija. Homing antes de cada corrida. Una carpeta por corrida con formato único: referencia, pasos mandados, encoders, error de seguimiento y posición de la cámara.
- **Doble medición:** el error se calcula con los encoders (lo que el robot «cree») y con la cámara (lo que realmente ocurre). La diferencia entre ambos es la brecha que el estudio cuantifica.
- **Seguridad de la prueba:** si la discrepancia pasos–encoder supera 40 cuentas la sesión se detiene (80 solo en la prueba 04 en lazo abierto). La pérdida de pasos se registra como resultado; no se corrige.

## Pruebas
| Carpeta | Prueba | Estado |
|---|---|---|
| `00_base_comun/` | Calibración de cámara, espacio de trabajo, ruido, PPR del encoder, homing, identificación, controlador, ficha de la plataforma | Completa (retardo cámara–encoders estimado por correlación, sin LED) |
| `01_figuras_abierto_vs_cerrado/` | Círculo, cuadrado, hexágono y estrella a 100–450 mm/s, 2 modos, 4 réplicas, 2 sesiones (512 corridas) | Completa |
| `02_pasos_perdidos_y_deriva/` | 20 vueltas seguidas, 2 modos × 2 velocidades × 3 réplicas (12 corridas) | Completa |
| `03_estres_velocidad/` | Círculo R 50 mm a 500–950 mm/s con un firmware de mayor límite de pasos/s; 60 corridas planeadas (54 completas, 6 a 950 mm/s rechazadas antes de moverse) | Completa |
| `04_iso9283_punto_a_punto/` | 5 puntos × 30 llegadas, exactitud (AP) y repetibilidad (RP), 24 corridas | Completa |
| `05_perturbacion/` | Perturbación y recuperación | No se realiza: el estudio se limita a la precisión del movimiento |
| `06_brecha_exposicion/` | Diagnóstico de la brecha cámara–encoders: círculo R 50 mm en cerrado con exposición fija de 6 y 2 ms, 18 corridas | Completa (2 ms demasiado oscuro para interpretarse) |
| `07_exposicion_auto_vs_fija/` | Misma comparación en una sola sesión: exposición automática frente a 6 ms fijos, 24 corridas | Completa |

## Resultados
Detalle y estadística completa en [`analisis/salida/RESULTADOS.md`](analisis/salida/RESULTADOS.md) y figuras en `analisis/salida/figuras/`. Estadística completa de las pruebas 02, 03 y 04 en [`analisis/salida/RESULTADOS_FASE4.md`](analisis/salida/RESULTADOS_FASE4.md) el diagnóstico de la brecha en [`analisis/salida/RESULTADOS_BRECHA.md`](analisis/salida/RESULTADOS_BRECHA.md), [`RESULTADOS_06_exposicion.md`](analisis/salida/RESULTADOS_06_exposicion.md) y [`RESULTADOS_07_exposicion.md`](analisis/salida/RESULTADOS_07_exposicion.md), y el borrador del artículo en [`docs/BORRADOR_articulo1.md`](docs/BORRADOR_articulo1.md). Las figuras numeradas del artículo están en `analisis/salida/figuras_articulo/` con sus pies de figura.

**Figuras de contorno (512 corridas; error RMS del contorno).** El lazo cerrado reduce el error en todas las velocidades; la diferencia es significativa (Wilcoxon pareado, p < 1e-37).

| Medida | Lazo abierto | Lazo cerrado | Reducción |
|---|---|---|---|
| Por encoders | 1,40 mm | 0,20 mm | 87 % |
| Por cámara (error real) | 2,11 mm | 1,38 mm | 34 % |

- En lazo abierto el error es sistemático (el motor 2 acumula ≈ 22 cuentas) y no depende de la velocidad.
- En lazo cerrado los encoders ven 0,1–0,3 mm, pero la cámara ve un error que crece de 0,57 mm a 100 mm/s hasta 1,9 mm a 450 mm/s. Esa **brecha cámara–encoders** aparece igual en lazo abierto y en cerrado, y se debe sobre todo a la exposición automática de la cámara: con exposición fija de 6 ms, en la misma sesión, la redondez del círculo visto por la cámara baja de 0,95 mm a 0,30 mm (los encoders ven 0,09–0,13 mm). Las cifras de cámara en cerrado de esta serie son, por tanto, una cota superior del error real.

**Pasos perdidos en 20 vueltas (prueba 02).**

| Modo | Velocidad | Deriva del motor 2 (cuentas/vuelta) | Desplazamiento visto por la cámara |
|---|---|---|---|
| Abierto | 300–450 mm/s | −0,25 a −0,43 | 2,0–2,2 mm |
| Cerrado | 300–450 mm/s | ≈ 0 | 1,1–1,2 mm |

**Estrés de velocidad (prueba 03).** Círculo de R 50 mm a 500–900 mm/s (hasta 13 800 pasos/s por motor), 3 réplicas por modo. No se perdieron pasos en ninguna corrida: el error máximo fue de 33 cuentas en abierto (el desfase sistemático del motor 2, que no crece con la velocidad) y 12 en cerrado, lejos del umbral de 200. El límite de pérdida de pasos no se alcanzó; el tope lo fija el firmware y la configuración del driver, no el motor. A 950 mm/s la referencia excede el margen del controlador y no se ejecutó.

**Exactitud y repetibilidad punto a punto (prueba 04, ISO 9283).**

| Modo | AP (exactitud) | RP (repetibilidad) |
|---|---|---|
| Abierto | 1,8–3,3 mm, casi independiente de la velocidad | 0,25–0,43 mm (encoders), 0,05–0,17 mm (cámara) |
| Cerrado | 0,01–0,03 mm (encoders), 0,07–0,52 mm (cámara) | 0,18–0,59 mm (cámara, del orden de su ruido en movimiento) |

**Figuras principales** (`analisis/salida/figuras_articulo/`): trayectorias superpuestas, error en el tiempo, error contra la velocidad, presupuesto de error, diagnóstico de la brecha, 20 vueltas, estrés de velocidad, llegadas ISO 9283 y exposición fija (Figs. 1–11).

![Trayectorias](analisis/salida/figuras_articulo/Fig1_trayectorias.png)
![Diagnóstico de la brecha](analisis/salida/figuras_articulo/Fig5_diagnostico_brecha.png)
![Exposición automática frente a fija](analisis/salida/figuras_articulo/Fig11_exposicion_misma_sesion.png)
![ISO 9283](analisis/salida/figuras_articulo/Fig8_iso9283_nubes.png)

**Base común.** Identificación de los motores: sin pérdida de pasos hasta 7000 pasos/s, zona muerta ≈ 2 cuentas. El motor 2 tiene una ganancia 0,7–1,1 % mayor que los otros dos. El homing es repetible a ±1 cuenta (10 de 10 correctos).

## Limitaciones conocidas
- La relación cámara–robot se desplaza ≈ 1–2,7 mm entre sesiones, sin causa identificada; se corrige por traslación medida al inicio de cada prueba y se declara.
- Las 512 corridas de figuras y las pruebas 02–04 se grabaron con exposición automática de la cámara; las pruebas 06 y 07 (exposición fija) cubren solo el círculo en cerrado, con 3 réplicas por celda.
- Un solo robot y dos sesiones; no se estudian cargas ni la aceleración como factor.
- El ángulo de HOME del código (34,77°) difiere ≈ 0,8° del medido en el motor 1 (33,975°).
- Los vídeos (`.avi`, ≈ 2 GB) no se versionan y quedan solo en la Raspberry.

## Estructura
| Carpeta | Contenido |
|---|---|
| `00_base_comun/` | Mediciones comunes y controlador congelado |
| `01_` … `07_` | Pruebas del artículo (una carpeta por corrida) |
| `analisis/` | Scripts de análisis y salidas (tablas, figuras) |
| `protocolo/` | Planes de corridas congelados con su huella SHA-256 |
| `codigo/` | Firmware, cinemática, enlace con la STM32 y scripts de prueba |
| `docs/` | Plan del artículo, notas de calibración e informes de cada sesión (`docs/sesiones/`) |
