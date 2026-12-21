"""Cinemática inversa articular y lectura de encoders del robot.

Sensores.fk: cuentas de los encoders -> posición cartesiana (cinemática directa).
Cascada.articulares / permitido: consigna cartesiana -> cuentas y velocidades de cada articulación (cinemática inversa), y comprobación del espacio de trabajo.
(El nombre se conserva por compatibilidad con los scripts de las pruebas; el control predictivo que traía este módulo no se usa en el artículo y se retiró.)
"""
import time
import numpy as np


class Sensores:
    """Encoders -> posición cartesiana (FK)."""
    def __init__(self, cfg, ds, imu=None):
        self.cfg, self.ds, self.imu = cfg, ds, imu
        self.P = None; self.n_fk_mal = 0

    def fk(self, cuentas):
        th = self.cfg.de_cuentas(cuentas); P = self.ds.fk_mj(th)
        if P is None or not np.all(np.isfinite(P)): self.n_fk_mal += 1; return self.P
        return np.asarray(P, float)


class Cascada:
    def __init__(self, cfg, ds, LIM, lim, sensores, dt=0.02):
        self.cfg, self.ds, self.LIM, self.lim, self.sen, self.dt = cfg, ds, LIM, lim, sensores, dt

    def _ik(self, P):
        t = self.ds.delta_ik(np.asarray(P, float), self.ds.p)
        return None if t is None else self.ds.theta_a_mj(t)

    def articulares(self, c_mm, cv_mm):
        """Consigna cartesiana (c [mm], c' [mm/s]) -> (cuentas[3], cuentas/s[3], theta_mj[3]) o None si no hay IK."""
        P = np.asarray(c_mm, float) * 1e-3; v = np.asarray(cv_mm, float) * 1e-3
        th = self._ik(P)
        if th is None or not np.all(np.isfinite(th)): return None
        e = 1e-3; tp, tm = self._ik(P + v * e), self._ik(P - v * e)
        thd = (tp - tm) / (2 * e) if (tp is not None and tm is not None) else np.zeros(3)
        cfg = self.cfg
        return cfg.a_cuentas(th), cfg.signo * thd * cfg.pasos_por_rad * cfg.cpp, th

    def permitido(self, c_mm):
        r = self.LIM.razon(np.asarray(c_mm, float) * 1e-3, self.lim)
        return r is None
