# Robot delta: ¿los encoders mejoran la precisión real del efector? (Artículo 1)

Lazo abierto (paso a paso) frente a lazo cerrado con encoders en un robot delta de 3 GDL: Raspberry Pi 5 + STM32F407 (F4VE),
drivers DM556, motores NEMA 23, encoders de 8000 cuentas/vuelta, IMU BNO055 y cámara USB como verdad de campo.

> Estado (20/12/2026): base común, controlador congelado y Fase 3 completas (512 corridas, 2 sesiones). Análisis preliminar en `analisis/salida/RESULTADOS.md`. Pendientes: ficha 0.5, sincronía LED 0.2, brecha cámara–encoders, Fase 4.
> Lo medido antes está en `archivo_previo/` (no se versiona).

## Estructura
| Carpeta | Contenido |
|---|---|
| `codigo/` | Firmware (`delta_stm32f4ve.ino`), cinemática y enlace con la STM32, banco de pruebas (`PRUEBAS_CONTORLADORES/`), interfaz de pruebas (`interfaz_articulo1/`) y scripts (`pruebas/`). |
| `00_base_comun/` | Calibración de la cámara vigente (`calibracion_camara/`), espacio de trabajo (`espacio_trabajo/`) y carpetas de las demás mediciones comunes (PPR, IMU, cinemática, homing, ficha). |
| `01_` … `05_` | Pruebas del artículo (figuras abierto/cerrado, pasos perdidos, estrés de velocidad, ISO 9283, perturbación). |
| `resultados/` | Salida de la interfaz (`Prueba#`); no se versiona. |
| `analisis/` | Scripts del análisis. |
| `protocolo/` | Plan de pruebas congelado y huellas SHA-256 del código. |
| `documentos/`, `docs/` | Plan de artículos, cinemática, informes de sesión, pendientes heredados y notas de calibración. |
| `archivo_previo/` | Resultados anteriores (local, ignorado por Git). |

## Análisis de la Fase 3
`python3 analisis/consolidar.py && python3 analisis/analisis.py` → tablas, ANOVA, Wilcoxon y figuras en `analisis/salida/`. Requiere `pandas scipy statsmodels matplotlib tabulate`.
Los vídeos `.avi` (~2 GB) no se versionan (ver `.gitignore`); quedan solo en la Raspberry.

## Cómo se usa
1. Detener el visor web de la Raspberry: `sudo systemctl stop delta-rpi5`. Despejar la zona y tener el paro a mano.
2. Interfaz: `cd codigo/interfaz_articulo1 && python3 app.py --puerto /dev/delta_stm32` (o `--puerto sim` para simular).
3. Scripts por terminal (ver la cabecera de cada uno): `codigo/pruebas/` — `medir_altura_plano.py`, `capturar_plano.py`, `calibracion_xy.py`,
   `verificar_trayectorias_camara.py`, `velocidad_maxima_camara.py` (+ `visor_vivo.py`).
4. Dependencias: `pip install -r requirements.txt`.

Notas de calibración: [docs/calibracion_camara.md](docs/calibracion_camara.md). Pendientes heredados: [docs/PENDIENTES_heredados.md](docs/PENDIENTES_heredados.md).

## Seguridad
Los scripts mueven el robot real. Homing intermitente conocido (M3): ver los pendientes. Los datos de la STM32 se pierden al cerrar el puerto
(el cero de los encoders se vuelve a fijar en cada conexión).
