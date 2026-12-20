# S1\_146 cerrado cuadrado\_100 150

- Controlador: PD → PI en cascada
- ID: `S1_146`
- Estado: completo
- Entorno: robot físico
- Trayectoria: cuadrado · 150 mm/s
- Identificador de trayectoria: `a0dc3fe438b0aab2`
- Duración de referencia: 5.000 s
- Huecos de cola: 0
- Parámetros de la pasada: kpp=10, kdp=0, kpv=0, kiv=0, alfa=0.4, beta=0.1, slew=40000, vmax=2500.
- Error temporal por cinemática directa: 0.204 mm RMS, 0.524 mm pico y 0.328 mm P95.
- Vibración 4–35 Hz: 1.568 m/s² RMS.

La posición se reconstruye con los encoders mediante cinemática directa.
La medición óptica, al procesarse, se guarda en optica.json y optica.csv.

[Referencia](referencia.csv) · [Seguimiento](seguimiento.csv) · [IMU](imu.csv) · [Resumen](resumen.json)
