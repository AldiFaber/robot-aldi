cat << 'EOF' > firmware/pid_controller.py
class PIDController:
    def __init__(
        self,
        kp: float = 1.0,
        ki: float = 0.1,
        kd: float = 0.05,
        dt: float = 0.1,
        output_limit: float = 80.0,
        integral_limit: float = 50.0,
    ):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.dt = dt
        self.output_limit = output_limit
        self.integral_limit = integral_limit
        self._integral = 0.0
        self._prev_error = 0.0

    def step(self, setpoint: float, measurement: float) -> float:
        error = setpoint - measurement
        self._integral = max(
            -self.integral_limit,
            min(self.integral_limit, self._integral + error * self.dt),
        )
        derivative = (error - self._prev_error) / self.dt
        self._prev_error = error

        raw_output = (self.kp * error) + (self.ki * self._integral) + (self.kd * derivative)
        return max(-self.output_limit, min(self.output_limit, raw_output))

EOF
