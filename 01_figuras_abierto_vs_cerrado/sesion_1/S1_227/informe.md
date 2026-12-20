# S1\_227 cerrado cuadrado\_100 400

- Controlador: PD → PI en cascada
- ID: `S1_227`
- Estado: completo
- Entorno: robot físico
- Trayectoria: cuadrado · 400 mm/s
- Identificador de trayectoria: `01aef1e9263bb0e5`
- Duración de referencia: 1.875 s
- Huecos de cola: 0
- Parámetros de la pasada: kpp=10, kdp=0, kpv=0, kiv=0, alfa=0.4, beta=0.1, slew=40000, vmax=2500.
- Error temporal por cinemática directa: 0.399 mm RMS, 0.728 mm pico y 0.644 mm P95.
- Vibración 4–35 Hz: 2.600 m/s² RMS.

La posición se reconstruye con los encoders mediante cinemática directa.
La medición óptica, al procesarse, se guarda en optica.json y optica.csv.

[Referencia](referencia.csv) · [Seguimiento](seguimiento.csv) · [IMU](imu.csv) · [Resumen](resumen.json)
