from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pid_controller import PIDController


def test_proportional_response():
    pid = PIDController(kp=2.0, ki=0.0, kd=0.0, dt=0.1, output_limit=100.0)
    assert pid.step(setpoint=10.0, measurement=5.0) == 10.0


def test_output_saturation():
    pid = PIDController(kp=50.0, ki=0.0, kd=0.0, dt=0.1, output_limit=80.0)
    assert pid.step(setpoint=10.0, measurement=0.0) == 80.0
    assert pid.step(setpoint=-10.0, measurement=0.0) == -80.0


def test_anti_windup_clamping():
    pid = PIDController(
        kp=0.0,
        ki=10.0,
        kd=0.0,
        dt=0.5,
        output_limit=80.0,
        integral_limit=5.0,
    )
    for _ in range(100):
        pid.step(setpoint=100.0, measurement=0.0)
    assert pid._integral == 5.0
