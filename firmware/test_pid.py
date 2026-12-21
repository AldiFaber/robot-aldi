cat << 'EOF' > firmware/test_pid.py
from pid_controller import PIDController


def test_proportional_response():
    pid = PIDController(kp=2.0, ki=0.0, kd=0.0, dt=0.1, output_limit=100.0)
    assert pid.step(setpoint=10.0, measurement=5.0) == 10.0


def test_output_saturation():
    pid = PIDController(kp=50.0, ki=0.0, kd=0.0, dt=0.1, output_limit=80.0)
    assert pid.step(setpoint=10.0, measurement=0.0) == 80.0
    assert pid.step(setpoint=-10.0, measurement=0.0) == -80.0
EOF
