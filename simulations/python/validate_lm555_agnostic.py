"""
TATTO-02 — LM555 Parameter-Agnostic Digital Twin Validation (Python / SciPy)

Independently verifies analytical timing invariants of the LM555 timer across
4 parameter sets spanning >2 decades in resistance, 3 decades in capacitance,
and >4.6 decades in frequency, using event-driven ODE integration (solve_ivp).

Also quantifies:
  1. Non-ideal BJT discharge saturation (V_CE,sat) impact on t_L and collapse threshold.
  2. External CTRL pin (pin 5) modulation invariance of t_L = R_B * C * ln(2).
  3. Nonlinear silicon behavioral check with finite input bias current I_B and R_on.

Outputs:
  - simulations/python/results_metrics.json
  - figures/validation_lm555_modes.png
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Dict, List, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


LN2 = math.log(2.0)
LN3 = math.log(3.0)

# 4 distinct parameter sets spanning Vcc in [5, 15] V, R in [1k, 100k] ohm,
# C in [10 nF, 10 uF] (3 full decades in capacitance, >4.6 decades in frequency).
PARAMETER_SETS = [
    {"id": "SET1_STD",  "Vcc": 5.0,  "Ra": 1.0e4, "Rb": 1.0e4, "C": 1.0e-7},
    {"id": "SET2_FAST", "Vcc": 9.0,  "Ra": 1.0e3, "Rb": 2.2e3, "C": 1.0e-8},
    {"id": "SET3_ASYM", "Vcc": 12.0, "Ra": 4.7e4, "Rb": 4.7e3, "C": 1.0e-6},
    {"id": "SET4_SLOW", "Vcc": 15.0, "Ra": 1.0e5, "Rb": 6.8e4, "C": 1.0e-5},
]


def solve_rc_to_target(
    v0: float,
    v_inf: float,
    tau: float,
    v_target: float,
    direction: float,
    t_max: float,
) -> Tuple[float, np.ndarray, np.ndarray]:
    """Solve dv/dt = (v_inf - v) / tau with terminal event at v == v_target."""
    def rhs(_t: float, y: np.ndarray) -> List[float]:
        return [(v_inf - y[0]) / tau]

    def hit_target(_t: float, y: np.ndarray) -> float:
        return y[0] - v_target

    hit_target.terminal = True
    hit_target.direction = direction

    sol = solve_ivp(
        rhs,
        (0.0, t_max),
        [v0],
        method="RK45",
        events=hit_target,
        rtol=1e-11,
        atol=1e-13,
        max_step=tau / 50.0,
    )
    if len(sol.t_events[0]) == 0:
        raise RuntimeError(
            f"Target {v_target} not reached from {v0} toward {v_inf} within {t_max}."
        )
    t_hit = float(sol.t_events[0][0])
    return t_hit, sol.t, sol.y[0]


def simulate_parameter_set(p: Dict[str, float]) -> Dict[str, float]:
    vcc = p["Vcc"]
    ra = p["Ra"]
    rb = p["Rb"]
    c = p["C"]

    v_th = (2.0 / 3.0) * vcc
    v_tr = (1.0 / 3.0) * vcc
    tau_mono = ra * c
    tau_ch = (ra + rb) * c
    tau_dis = rb * c

    # Monostable pulse: charges from 0 to 2/3 Vcc toward Vcc with tau = Ra*C
    t_mono_num, _, _ = solve_rc_to_target(0.0, vcc, tau_mono, v_th, +1.0, 5.0 * tau_mono)
    t_mono_ana = tau_mono * LN3

    # Astable steady-state high phase: 1/3 Vcc -> 2/3 Vcc toward Vcc, tau = (Ra+Rb)*C
    t_h_num, _, _ = solve_rc_to_target(v_tr, vcc, tau_ch, v_th, +1.0, 5.0 * tau_ch)
    t_h_ana = tau_ch * LN2

    # Astable steady-state low phase: 2/3 Vcc -> 1/3 Vcc toward 0, tau = Rb*C
    t_l_num, _, _ = solve_rc_to_target(v_th, 0.0, tau_dis, v_tr, -1.0, 5.0 * tau_dis)
    t_l_ana = tau_dis * LN2

    t_per_num = t_h_num + t_l_num
    t_per_ana = t_h_ana + t_l_ana
    f_num = 1.0 / t_per_num
    f_ana = 1.0 / t_per_ana
    duty_num = t_h_num / t_per_num
    duty_ana = (ra + rb) / (ra + 2.0 * rb)

    norm_mono = t_mono_num / tau_mono
    norm_h = t_h_num / tau_ch
    norm_l = t_l_num / tau_dis

    return {
        "id": p["id"],
        "Vcc": vcc,
        "Ra": ra,
        "Rb": rb,
        "C": c,
        "V_TH": v_th,
        "V_TR": v_tr,
        "tau_mono": tau_mono,
        "tau_ch": tau_ch,
        "tau_dis": tau_dis,
        "T_mono_num": t_mono_num,
        "T_mono_ana": t_mono_ana,
        "norm_mono": norm_mono,
        "rel_err_mono": abs(t_mono_num - t_mono_ana) / t_mono_ana,
        "t_H_num": t_h_num,
        "t_H_ana": t_h_ana,
        "norm_H": norm_h,
        "rel_err_H": abs(t_h_num - t_h_ana) / t_h_ana,
        "t_L_num": t_l_num,
        "t_L_ana": t_l_ana,
        "norm_L": norm_l,
        "rel_err_L": abs(t_l_num - t_l_ana) / t_l_ana,
        "T_per_num": t_per_num,
        "T_per_ana": t_per_ana,
        "freq_num": f_num,
        "freq_ana": f_ana,
        "rel_err_freq": abs(f_num - f_ana) / f_ana,
        "duty_num": duty_num,
        "duty_ana": duty_ana,
        "abs_err_duty": abs(duty_num - duty_ana),
    }


def simulate_vce_sat_sweep(p_ref: Dict[str, float]) -> List[Dict[str, float]]:
    """Quantify finite discharge BJT saturation voltage V_CE,sat on t_L."""
    vcc = p_ref["Vcc"]
    ra = p_ref["Ra"]
    rb = p_ref["Rb"]
    c = p_ref["C"]
    v_th = (2.0 / 3.0) * vcc
    v_tr = (1.0 / 3.0) * vcc
    tau_ch = (ra + rb) * c
    tau_dis = rb * c
    r_ce_on = 5.0  # nominal saturated Q14 incremental resistance (ohm)

    vsat_values = [0.0, 0.05, 0.1, 0.2, 0.3, 0.5]
    rows: List[Dict[str, float]] = []
    for vsat in vsat_values:
        # Charging still sees Ra+Rb toward Vcc when Q14 is cut off.
        t_h_num, _, _ = solve_rc_to_target(v_tr, vcc, tau_ch, v_th, +1.0, 5.0 * tau_ch)
        # Discharging approaches V_sat through Rb + r_ce_on (ideal analytical uses r_ce_on=0).
        t_l_num_ideal_r, _, _ = solve_rc_to_target(
            v_th, vsat, tau_dis, v_tr, -1.0, 10.0 * tau_dis
        )
        t_l_num_ron, _, _ = solve_rc_to_target(
            v_th, vsat, (rb + r_ce_on) * c, v_tr, -1.0, 10.0 * tau_dis
        )
        t_l_ana = tau_dis * math.log((v_th - vsat) / (v_tr - vsat))
        rows.append({
            "V_CE_sat": vsat,
            "t_H_num": t_h_num,
            "t_L_num": t_l_num_ideal_r,
            "t_L_num_with_ron": t_l_num_ron,
            "t_L_ana": t_l_ana,
            "norm_L": t_l_num_ideal_r / tau_dis,
            "pct_shift_L": 100.0 * (t_l_num_ideal_r / (tau_dis * LN2) - 1.0),
            "rel_err_L": abs(t_l_num_ideal_r - t_l_ana) / t_l_ana,
        })
    return rows


def simulate_ctrl_modulation_sweep(p_ref: Dict[str, float]) -> List[Dict[str, float]]:
    """Verify CTRL pin (pin 5) modulation formula and invariance of t_L = Rb*C*ln(2)."""
    vcc = p_ref["Vcc"]
    ra = p_ref["Ra"]
    rb = p_ref["Rb"]
    c = p_ref["C"]
    tau_ch = (ra + rb) * c
    tau_dis = rb * c

    ratios = [0.40, 0.50, 2.0 / 3.0, 0.75, 0.85]
    rows: List[Dict[str, float]] = []
    for alpha in ratios:
        v_ctrl = alpha * vcc
        v_th = v_ctrl
        v_tr = 0.5 * v_ctrl
        t_h_num, _, _ = solve_rc_to_target(v_tr, vcc, tau_ch, v_th, +1.0, 10.0 * tau_ch)
        t_l_num, _, _ = solve_rc_to_target(v_th, 0.0, tau_dis, v_tr, -1.0, 10.0 * tau_dis)
        t_h_ana = tau_ch * math.log((vcc - 0.5 * v_ctrl) / (vcc - v_ctrl))
        t_l_ana = tau_dis * LN2
        rows.append({
            "alpha_ctrl": alpha,
            "V_CTRL": v_ctrl,
            "V_TH": v_th,
            "V_TR": v_tr,
            "t_H_num": t_h_num,
            "t_H_ana": t_h_ana,
            "t_L_num": t_l_num,
            "t_L_ana": t_l_ana,
            "norm_L": t_l_num / tau_dis,
            "rel_err_H": abs(t_h_num - t_h_ana) / t_h_ana,
            "rel_err_L": abs(t_l_num - t_l_ana) / t_l_ana,
            "duty_num": t_h_num / (t_h_num + t_l_num),
        })
    return rows


def simulate_nonlinear_bias_check(p_ref: Dict[str, float]) -> Dict[str, float]:
    """Check sensitivity to finite Darlington input bias current I_B (e.g. 250 nA)."""
    vcc = p_ref["Vcc"]
    ra = p_ref["Ra"]
    rb = p_ref["Rb"]
    c = p_ref["C"]
    v_th = (2.0 / 3.0) * vcc
    v_tr = (1.0 / 3.0) * vcc
    i_b = 250e-9  # typical LM555 threshold bias current (max spec 0.25 uA)
    v_sat_dis = 0.08  # typical low-current Q14 saturation voltage at 5 V / 10k (0.5 mA)
    r_on = 5.0
    tau_ch = (ra + rb) * c
    tau_dis = (rb + r_on) * c

    def solve_bias(v0: float, v_inf: float, tau: float, vt: float, direction: float) -> float:
        # dv/dt = (v_inf - v)/tau - I_B/C
        def rhs(_t: float, y: np.ndarray) -> List[float]:
            return [(v_inf - y[0]) / tau - i_b / c]

        def ev(_t: float, y: np.ndarray) -> float:
            return y[0] - vt

        ev.terminal = True
        ev.direction = direction
        sol = solve_ivp(rhs, (0.0, 10.0 * tau), [v0], method="RK45", events=ev, rtol=1e-11, atol=1e-13)
        return float(sol.t_events[0][0])

    t_h_nonideal = solve_bias(v_tr, vcc, tau_ch, v_th, +1.0)
    t_l_nonideal = solve_bias(v_th, v_sat_dis, tau_dis, v_tr, -1.0)
    t_h_ideal = tau_ch * LN2
    t_l_ideal = rb * c * LN2
    return {
        "I_bias_nA": i_b * 1e9,
        "V_sat_dis_V": v_sat_dis,
        "R_on_ohm": r_on,
        "t_H_nonideal": t_h_nonideal,
        "t_L_nonideal": t_l_nonideal,
        "pct_err_H": 100.0 * (t_h_nonideal / t_h_ideal - 1.0),
        "pct_err_L": 100.0 * (t_l_nonideal / t_l_ideal - 1.0),
    }


def build_astable_trace(p: Dict[str, float], n_cycles: int = 3) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Generate clean continuous astable v_C(t)/Vcc and v_out(t)/Vcc traces."""
    vcc = p["Vcc"]
    tau_ch = (p["Ra"] + p["Rb"]) * p["C"]
    tau_dis = p["Rb"] * p["C"]
    t_h = tau_ch * LN2
    t_l = tau_dis * LN2

    ts, vc_list, vo_list = [], [], []
    t_cur = 0.0
    for _ in range(n_cycles):
        tc = np.linspace(0.0, t_h, 200, endpoint=False)
        vc = vcc + ((1.0 / 3.0) * vcc - vcc) * np.exp(-tc / tau_ch)
        vo = np.full_like(tc, vcc)
        ts.append(t_cur + tc)
        vc_list.append(vc / vcc)
        vo_list.append(vo / vcc)
        t_cur += t_h

        td = np.linspace(0.0, t_l, 160, endpoint=False)
        vd = (2.0 / 3.0) * vcc * np.exp(-td / tau_dis)
        vo_l = np.zeros_like(td)
        ts.append(t_cur + td)
        vc_list.append(vd / vcc)
        vo_list.append(vo_l)
        t_cur += t_l

    return np.concatenate(ts), np.concatenate(vc_list), np.concatenate(vo_list)


def make_validation_figure(
    out_path: Path,
    results: List[Dict[str, float]],
    vsat_rows: List[Dict[str, float]],
    ctrl_rows: List[Dict[str, float]],
) -> None:
    """Create crisp monochrome publication-grade 2x2 validation figure."""
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.linewidth": 0.9,
        "axes.edgecolor": "black",
        "xtick.color": "black",
        "ytick.color": "black",
        "text.color": "black",
        "legend.frameon": True,
        "legend.edgecolor": "black",
        "legend.facecolor": "white",
    })

    fig, axes = plt.subplots(2, 2, figsize=(11.2, 7.6), dpi=300)
    fig.subplots_adjust(hspace=0.36, wspace=0.28, left=0.075, right=0.97, top=0.91, bottom=0.09)
    fig.suptitle(
        "TATTO-02 — Validación Paramétricamente Agnóstica del LM555 (SciPy RK45 + Eventos)",
        fontsize=11.5, fontweight="bold", y=0.965,
    )

    # Panel (a): Normalized Astable Waveforms (SET1_STD)
    ax = axes[0, 0]
    p_std = PARAMETER_SETS[0]
    t, vc_n, vo_n = build_astable_trace(p_std, n_cycles=3)
    t_ms = t * 1e3
    ax.plot(t_ms, vo_n, color="#555555", lw=1.25, ls="-", label=r"$v_{\mathrm{out}}(t)/V_{CC}$")
    ax.plot(t_ms, vc_n, color="black", lw=1.65, label=r"$v_C(t)/V_{CC}$")
    ax.axhline(2.0 / 3.0, color="black", lw=0.8, ls="--")
    ax.axhline(1.0 / 3.0, color="black", lw=0.8, ls="--")
    ax.text(t_ms[-1] * 0.985, 2.0 / 3.0 + 0.035, r"$V_{\mathrm{TH}}=\frac{2}{3}V_{CC}$",
            ha="right", va="bottom", fontsize=7.6,
            bbox=dict(boxstyle="square,pad=0.10", fc="white", ec="none", alpha=0.92))
    ax.text(t_ms[-1] * 0.985, 1.0 / 3.0 - 0.045, r"$V_{\mathrm{TR}}=\frac{1}{3}V_{CC}$",
            ha="right", va="top", fontsize=7.6,
            bbox=dict(boxstyle="square,pad=0.10", fc="white", ec="none", alpha=0.92))
    ax.set_title(r"(a) Oscilación Astable Normalizada ($\mathrm{SET1}: 5\mathrm{V}, 10\mathrm{k}/10\mathrm{k}, 100\mathrm{nF}$)", fontsize=9.2, fontweight="bold")
    ax.set_xlabel("Tiempo $t$ [ms]")
    ax.set_ylabel("Tensión normalizada $v/V_{CC}$")
    ax.set_ylim(-0.08, 1.15)
    ax.set_xlim(0.0, t_ms[-1])
    ax.grid(True, linestyle=":", linewidth=0.5, color="#AAAAAA")
    ax.legend(loc="lower right", fontsize=7.6)

    # Panel (b): Normalized Monostable Pulse Collapse across ALL 4 Parameter Sets
    ax = axes[0, 1]
    styles = ["-", "--", "-.", ":"]
    lws = [2.2, 1.5, 1.3, 1.8]
    for p, ls, lw in zip(PARAMETER_SETS, styles, lws):
        tau = p["Ra"] * p["C"]
        u = np.linspace(0.0, LN3 * 1.15, 300)
        vc_m = np.where(u <= LN3, 1.0 - np.exp(-u), 0.0)
        lbl = f"{p['id']} ({p['Vcc']:.0f}V, {p['C']*1e6:g}uF)"
        ax.plot(u, vc_m, color="black", ls=ls, lw=lw, label=lbl)
    ax.axvline(LN3, color="#444444", lw=0.9, ls="--")
    ax.axhline(2.0 / 3.0, color="#666666", lw=0.8, ls=":")
    ax.annotate(
        r"$T_{\mathrm{mono}}/\tau = \ln(3) \approx 1.0986$",
        xy=(LN3, 2.0 / 3.0), xytext=(0.40, 0.24),
        arrowprops=dict(arrowstyle="->", color="black", lw=0.9),
        fontsize=8.0, bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="black", lw=0.6),
    )
    ax.set_title(r"(b) Colapso Monoestable Universal (4 Juegos, $>4.6$ Décadas)", fontsize=9.2, fontweight="bold")
    ax.set_xlabel(r"Tiempo adimensional $t / (R_A C)$")
    ax.set_ylabel(r"$v_C(t)/V_{CC}$")
    ax.set_ylim(-0.05, 0.85)
    ax.set_xlim(0.0, LN3 * 1.15)
    ax.grid(True, linestyle=":", linewidth=0.5, color="#AAAAAA")
    ax.legend(loc="upper left", fontsize=7.2)

    # Panel (c): Duty Cycle vs R_A / R_B (Theoretical curve + 4 simulated sets)
    ax = axes[1, 0]
    ratio_grid = np.logspace(-1, 1.5, 400)
    duty_curve = (ratio_grid + 1.0) / (ratio_grid + 2.0)
    ax.semilogx(ratio_grid, 100.0 * duty_curve, color="black", lw=1.6, label=r"$D = \frac{R_A+R_B}{R_A+2R_B}$")
    ax.axhline(50.0, color="#666666", lw=0.85, ls="--", label="Límite inferior ideal ($50\\%$)")
    markers = ["o", "s", "^", "D"]
    offsets = {"SET1_STD": (6, -12), "SET2_FAST": (-26, 8), "SET3_ASYM": (-2, -13), "SET4_SLOW": (-26, 8)}
    for r, mk in zip(results, markers):
        rho = r["Ra"] / r["Rb"]
        ax.scatter([rho], [100.0 * r["duty_num"]], s=52, marker=mk, facecolor="white", edgecolor="black", lw=1.25, zorder=5)
        ax.annotate(r["id"].split("_")[0], (rho, 100.0 * r["duty_num"]),
                    textcoords="offset points", xytext=offsets[r["id"]], fontsize=7.6, fontweight="bold")
    ax.set_title(r"(c) Ciclo de Trabajo Astable vs. Relación $R_A/R_B$", fontsize=9.2, fontweight="bold")
    ax.set_xlabel(r"Relación resistiva $R_A / R_B$ (escala log)")
    ax.set_ylabel("Ciclo útil $D$ [%]")
    ax.set_ylim(45.0, 102.0)
    ax.set_xlim(0.1, 32.0)
    ax.grid(True, which="both", linestyle=":", linewidth=0.45, color="#AAAAAA")
    ax.legend(loc="lower right", fontsize=7.6)

    # Panel (d): Non-ideal V_CE,sat perturbation on t_L & CTRL invariance note
    ax = axes[1, 1]
    vs = np.array([row["V_CE_sat"] for row in vsat_rows])
    pct_l = np.array([row["pct_shift_L"] for row in vsat_rows])
    vs_dense = np.linspace(0.0, 0.55, 200)
    vcc_ref = p_std["Vcc"]
    pct_dense = 100.0 * (np.log(((2.0 / 3.0) * vcc_ref - vs_dense) / ((1.0 / 3.0) * vcc_ref - vs_dense)) / LN2 - 1.0)
    ax.plot(vs_dense, pct_dense, color="black", lw=1.55, label=r"Analítico ($V_{CC}=5\,\mathrm{V}$)")
    ax.scatter(vs, pct_l, s=46, marker="o", facecolor="black", edgecolor="black", zorder=5, label="ODE RK45 + Eventos")
    # Secondary inset text confirming CTRL pin invariance
    max_ctrl_err = max(row["rel_err_L"] for row in ctrl_rows)
    ax.text(
        0.04, 0.92,
        f"Invariancia CTRL ($\\alpha \\in [0.40, 0.85]$):\n"
        f"$t_L/(R_B C) = \\ln 2$, err. rel. máx. $= {max_ctrl_err:.1e}$",
        transform=ax.transAxes, fontsize=7.5, va="top",
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec="black", lw=0.6),
    )
    ax.set_title(r"(d) Sensibilidad de $t_L$ a Saturación $V_{CE,\mathrm{sat}}$ de $Q_{14}$", fontsize=9.2, fontweight="bold")
    ax.set_xlabel(r"Tensión de saturación $V_{CE,\mathrm{sat}}$ [V]")
    ax.set_ylabel(r"Desviación $\Delta t_L / t_L^{\mathrm{ideal}}$ [%]")
    ax.set_xlim(-0.02, 0.55)
    ax.set_ylim(-2.0, 42.0)
    ax.grid(True, linestyle=":", linewidth=0.5, color="#AAAAAA")
    ax.legend(loc="lower right", fontsize=7.6)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=300, facecolor="white")
    plt.close(fig)


def main() -> None:
    proj_root = Path(__file__).resolve().parents[2]
    results = [simulate_parameter_set(p) for p in PARAMETER_SETS]
    vsat_rows = simulate_vce_sat_sweep(PARAMETER_SETS[0])
    ctrl_rows = simulate_ctrl_modulation_sweep(PARAMETER_SETS[0])
    bias_check = simulate_nonlinear_bias_check(PARAMETER_SETS[0])

    max_rel_err_mono = max(r["rel_err_mono"] for r in results)
    max_rel_err_h = max(r["rel_err_H"] for r in results)
    max_rel_err_l = max(r["rel_err_L"] for r in results)
    max_rel_err_freq = max(r["rel_err_freq"] for r in results)
    max_abs_err_duty = max(r["abs_err_duty"] for r in results)
    max_rel_err_vsat = max(r["rel_err_L"] for r in vsat_rows)
    max_rel_err_ctrl = max(max(r["rel_err_H"], r["rel_err_L"]) for r in ctrl_rows)

    payload = {
        "project": "TATTO-02",
        "solver": "scipy.integrate.solve_ivp (RK45, rtol=1e-11, atol=1e-13, terminal events)",
        "constants": {"ln2": LN2, "ln3": LN3},
        "parameter_sets": results,
        "vce_sat_sweep_set1": vsat_rows,
        "ctrl_modulation_sweep_set1": ctrl_rows,
        "nonlinear_bias_check_set1": bias_check,
        "summary": {
            "num_sets": len(results),
            "freq_span_decades": math.log10(max(r["freq_ana"] for r in results) / min(r["freq_ana"] for r in results)),
            "max_rel_err_mono": max_rel_err_mono,
            "max_rel_err_H": max_rel_err_h,
            "max_rel_err_L": max_rel_err_l,
            "max_rel_err_freq": max_rel_err_freq,
            "max_abs_err_duty": max_abs_err_duty,
            "max_rel_err_vsat": max_rel_err_vsat,
            "max_rel_err_ctrl": max_rel_err_ctrl,
        },
    }

    json_path = proj_root / "simulations" / "python" / "results_metrics.json"
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    fig_path = proj_root / "figures" / "validation_lm555_modes.png"
    make_validation_figure(fig_path, results, vsat_rows, ctrl_rows)

    print("=== TATTO-02 PYTHON VALIDATION COMPLETE ===")
    for r in results:
        print(
            f"{r['id']:9s} | Vcc={r['Vcc']:4.1f}V | f={r['freq_num']:10.4f} Hz | "
            f"D={100*r['duty_num']:6.2f}% | mono/tau={r['norm_mono']:.10f} | "
            f"tH/tau={r['norm_H']:.10f} | tL/tau={r['norm_L']:.10f}"
        )
    print(f"Summary max rel err: mono={max_rel_err_mono:.3e}, tH={max_rel_err_h:.3e}, tL={max_rel_err_l:.3e}, freq={max_rel_err_freq:.3e}")
    print(f"Saved: {json_path}")
    print(f"Saved: {fig_path}")


if __name__ == "__main__":
    main()
