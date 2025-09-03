
import numpy as np
import matplotlib.pyplot as plt
from rel_effort import rolling_effort, EffortConfig

# Load sample data (1 Hz)
data = np.genfromtxt('data/sample_ride.csv', delimiter=',', names=True)
power = data['power_w']
grade = data['grade']
hr = data['hr_bpm']

cfg = EffortConfig(ftp=260.0, hr_max=190.0, grade_bias=0.12, smooth_sec=20)
scores = rolling_effort(power, grade, hr, cfg, fs_hz=1.0)

plt.figure()
plt.plot(scores)
plt.xlabel('Time [s]'); plt.ylabel('Relative Effort (1–5)'); plt.title('Rolling Effort')
plt.grid(True)
plt.show()
