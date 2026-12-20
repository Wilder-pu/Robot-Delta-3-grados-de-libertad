# S1\_085 cerrado cuadrado\_100 250

- Controlador: PD → PI en cascada
- ID: `S1_085`
- Estado: completo
- Entorno: robot físico
- Trayectoria: cuadrado · 250 mm/s
- Identificador de trayectoria: `ba3095023a4ed26a`
- Duración de referencia: 3.000 s
- Huecos de cola: 0
- Parámetros de la pasada: kpp=10, kdp=0, kpv=0, kiv=0, alfa=0.4, beta=0.1, slew=40000, vmax=2500.
- Error temporal por cinemática directa: 0.288 mm RMS, 0.617 mm pico y 0.489 mm P95.
- Vibración 4–35 Hz: 1.832 m/s² RMS.

La posición se reconstruye con los encoders mediante cinemática directa.
La medición óptica, al procesarse, se guarda en optica.json y optica.csv.

[Referencia](referencia.csv) · [Seguimiento](seguimiento.csv) · [IMU](imu.csv) · [Resumen](resumen.json)
