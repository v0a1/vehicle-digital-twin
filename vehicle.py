class Vehicle:
    def __init__(self, mass=1500):
        self.mass = mass          # weight of car (kg)
        self.speed = 0.0          # m/s
        self.acceleration = 0.0   # m/s^2

    def update(self, throttle, brake, dt=0.1):
        # Engine force (gas pedal)
        engine_force = 28000 * throttle

        # Brake force
        brake_force = 8000 * brake

        # Air resistance (drag)
        drag_force = 70.0* self.speed ** 2
        rolling_resistance = 80

        total_resistance = drag_force + rolling_resistance

        # Total force
        net_force = engine_force - brake_force - total_resistance

        # Newton's law: F = m * a → a = F / m
        self.acceleration = net_force / self.mass

        # Update speed
        self.speed += self.acceleration * dt

        # Prevent negative speed
        self.speed = max(self.speed, 0)