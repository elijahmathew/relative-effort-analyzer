
from dataclasses import dataclass
import numpy as np

@dataclass
class EffortConfig:
    # FTP in watts (functional threshold power), HRmax in bpm.
    ftp: float = 260.0
    hr_max: float = 190.0
    grade_bias: float = 0.08  # additional weighting for climbs (per 1.0 = 100% grade)
    smooth_sec: int = 15      # rolling window seconds for smoothing

def effort_score(power_w, grade, hr_bpm, cfg: EffortConfig) -> float:
    """Compute a unified effort score ~1..5 for a single sample.
    Heuristic blend:
      - Power component: normalized to FTP (0..~2), sigmoid-compressed to 0..5.
      - HR component: normalized to HRmax (0..1), mapped to 0..5.
      - Grade bias: boosts effective power on climbs.
    """
    # Effective power is higher on steeper grades (small bias so flats aren't punished)
    eff_power = power_w * (1.0 + cfg.grade_bias * max(0.0, grade))
    # Normalize to FTP and compress via logistic to avoid runaway scores
    p_ratio = eff_power / max(1e-6, cfg.ftp)
    p_term = 5.0 / (1.0 + np.exp(-3.0*(p_ratio - 1.0)))  # ~0..5 around FTP
    # Heart-rate term
    h_ratio = (hr_bpm or 0.0) / max(1e-6, cfg.hr_max)
    h_term = 5.0 * np.clip(h_ratio, 0.0, 1.2) / 1.2  # cap at ~5 above HRmax
    # Blend: more weight to power; HR as sanity check
    score = 0.7 * p_term + 0.3 * h_term
    return float(np.clip(score, 0.5, 5.0))

def rolling_effort(power_series, grade_series, hr_series, cfg: EffortConfig, fs_hz: float = 1.0):
    """Compute rolling effort for time series arrays (same length).
    Returns numpy array of scores (0.5..5.0)."""
    power = np.asarray(power_series, dtype=float)
    grade = np.asarray(grade_series, dtype=float)
    hr = np.asarray(hr_series, dtype=float) if hr_series is not None else np.zeros_like(power)
    assert len(power)==len(grade)==len(hr), "series length mismatch"
    scores = np.array([effort_score(p, g, h, cfg) for p,g,h in zip(power, grade, hr)])
    # Simple moving average smoothing
    win = max(1, int(cfg.smooth_sec * fs_hz))
    if win > 1:
        kernel = np.ones(win)/win
        scores = np.convolve(scores, kernel, mode="same")
    return scores
