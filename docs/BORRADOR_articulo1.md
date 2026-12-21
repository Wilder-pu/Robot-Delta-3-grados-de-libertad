# Borrador — Artículo 1: lazo abierto frente a lazo cerrado con encoders en un robot delta de 3 GDL
*(borrador de métodos y resultados, 21/12/2026; las cifras salen de `analisis/salida/RESULTADOS.md` y `RESULTADOS_FASE4.md`)*

## 1. Métodos
**Plataforma.** Robot delta de 3 GDL (base Rb = 86,5 mm, bíceps 137,7 mm, antebrazo 340 mm, efector 25,8 mm). Tres motores paso a paso NEMA 23 bipolares (1,8°, 4,2 A, 2,8 N·m) con drivers DM556 a 25 000 pulsos/vuelta, encoders de 8000 cuentas/vuelta en el eje (≈ 0,32 cuentas por paso) y una STM32F407 que genera los pulsos a 20 kHz y ejecuta el lazo de control. Una Raspberry Pi 5 genera las trayectorias y registra los datos. Un marcador (cuadrado negro de 10 mm) en el efector es seguido por una cámara USB a 1080p/30 fps, que sirve de medida independiente.

**Modos.** *Abierto:* se mandan pasos calculados con la cinemática inversa; los encoders solo registran. *Cerrado:* lazo de posición por articulación (kpp = 10 s⁻¹, sin término integral ni de velocidad) con observador de velocidad (α = 0,4; β = 0,1), diseñado de cero a partir de la identificación de los motores (ganancia 0,320 cuentas/paso, zona muerta ≈ 2 cuentas, resonancia rotor–brazo ≈ 17 Hz que limita kpp < 20) y congelado antes de medir (huellas SHA-256).

**Medición.** Todas las corridas empiezan con homing; la cámara se calibra por planos y se verifica en 5 puntos al inicio de cada sesión (la relación cámara–robot se traslada ≈ 1–2,7 mm entre sesiones, causa desconocida; se corrige por traslación). Retardo cámara–encoders ≈ 0,173 s, estimado por correlación (no hay LED de sincronía). Ruido de la cámara en reposo 0,016 mm RMS; en movimiento es mayor. El error se calcula con los encoders (cinemática directa) y con la cámara.

**Experimentos.** Planes congelados antes de medir, orden aleatorio con semilla fija, homing antes de cada corrida, la pérdida de pasos se registra y no se corrige (la sesión se detiene si la discrepancia pasos–encoder supera 40 cuentas).
1. *Figuras* (01): círculo R50, cuadrado y hexágono de 100 mm y estrella de R50 a z = −350 mm, 100–450 mm/s (8 niveles), 2 modos, 4 réplicas, 2 sesiones: 512 corridas.
2. *20 vueltas* (02): círculo R50, 300 y 450 mm/s, 2 modos × 3 réplicas.
3. *Estrés de velocidad* (03): círculo R50 × 5 vueltas, 500–950 mm/s (paso 50), 2 modos × 3 réplicas, con un firmware con `MAX_SPS` 15 000 (original 8000) y límites del controlador `vmax` 5000 cuentas/s y `slew` 110 000 cuentas/s² (solo en esta prueba); umbral de seguridad 200 cuentas.
4. *ISO 9283* (04): 5 puntos (centro y (±60, ±60) mm) × 30 llegadas, 100 y 300 mm/s, 2 modos; AP = distancia del baricentro al punto mandado y RP = l̄ + 3 S_l. Umbral de seguridad 80 cuentas en lazo abierto (la discrepancia del motor 2 depende de la postura y llega a 40).

**Estadística.** ANOVA sobre el logaritmo de la métrica con modo, figura, velocidad, sesión e interacciones; pruebas pareadas de Wilcoxon; Mann–Whitney y Spearman en las pruebas 02–04; IC95 por remuestreo (bootstrap). Las comparaciones con n = 3 por celda son descriptivas.

## 2. Resultados
**Figuras (512 corridas).** El lazo cerrado reduce el error de contorno medido por los encoders de 1,40 a 0,20 mm (−87 %; Wilcoxon p < 10⁻⁴³) y el medido por la cámara de 2,11 a 1,38 mm (−34 %; p < 10⁻³⁷). En abierto el error es sistemático (motor 2, ≈ 22 cuentas desde el inicio) y no depende de la velocidad. En cerrado los encoders ven 0,1–0,3 mm, pero la cámara ve de 0,57 mm (100 mm/s) a 1,9 mm (450 mm/s): una **brecha** que crece ≈ 0,36 mm por cada 100 mm/s y que los encoders no detectan (Fig. 8). Las trayectorias de la cámara (Fig. 1) muestran que a 450 mm/s ambos modos redondean esquinas; el cerrado conserva mejor la forma y el tamaño. La sesión 2 difiere de la 1 en cerrado (p = 0,003) y no en abierto (p = 0,23).

**20 vueltas (02).** En abierto el motor 2 deriva −0,34 cuentas/vuelta (IC95 [−0,42; −0,25]); en cerrado −0,007 [−0,02; 0,00] (Mann–Whitney p = 0,005). La cámara ve un desplazamiento acumulado de 2,12 mm [1,94; 2,37] en abierto y 1,13 mm [0,96; 1,25] en cerrado (p = 0,002) (Fig. `fig_02`).

**Estrés (03).** No se perdieron pasos en ninguna de las 54 corridas ejecutadas (500–900 mm/s, hasta 13 800 pasos/s): error máximo 33 cuentas en abierto (sin tendencia con la velocidad, pendiente −0,08 ± 0,54 cuentas/100 mm/s) y 7–12 en cerrado (+1,2 ± 0,2 cuentas/100 mm/s). El límite de pérdida de pasos no se alcanzó; el tope lo fijan el firmware y la configuración del driver. A 950 mm/s la referencia excedió el margen del controlador y las seis corridas no se ejecutaron (Fig. `fig_03`).

**ISO 9283 (04).** Abierto: AP 1,8–3,3 mm (2,48 mm por encoders, 2,23 mm por cámara), casi sin efecto de la velocidad, RP 0,25–0,43 mm (encoders). Cerrado: AP por encoders 0,02 mm y por cámara 0,07–0,52 mm (media 0,26 mm); la mediana del error de llegada baja de 2,19 a 0,23 mm por cámara (p < 10⁻⁹⁸). Por cámara la repetibilidad del cerrado (RP 0,18–0,59 mm) es **peor** que la del abierto (0,05–0,17 mm): el lazo cerrado acerca la media al punto, pero la dispersión entre llegadas medida por la cámara es mayor (Fig. 6).

## 3. Puntos a discutir y limitaciones
- Por qué los encoders no ven la brecha cámara–encoders (flexión, holgura de rótulas, retardo dinámico, ruido de la cámara en movimiento): sin explicar.
- El lazo cerrado corrige lo que los encoders ven; el error restante ya no es de pasos sino de estructura/medición.
- Ángulo de HOME del código (34,77°) ≈ 0,8° mayor que el medido en el motor 1; las 512 corridas usan 34,77°.
- Cámara con detección de 86–99,8 % según la velocidad; en la 03 las corridas rápidas pierden cuadros.
- Un solo ejemplar de robot y dos sesiones.
