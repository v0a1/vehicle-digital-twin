from vehicle import Vehicle
from controller import PIDController
from visualization import plot_speed

car = Vehicle()
pid = PIDController(kp=0.2, ki=0.02, kd=0.2)

target_speed = 20  # m/s

time_data = []
speed_data = []

mode="cruise"

for step in range(200):
     # simulate brake at step 120 → switch to manual
    if step == 120:
        mode = "manual"

    if mode == "cruise":
        throttle = pid.compute(target_speed, car.speed, dt=0.1)
        throttle = max(0, min(throttle, 1))
        brake = 0.0

    else:
        throttle = 0.3
        brake = 0.4   # stronger brake so you SEE effect

    car.update(throttle, brake, dt=0.1)

    time_data.append(step)
    speed_data.append(car.speed)

plot_speed(time_data, speed_data)