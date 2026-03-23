import matplotlib.pyplot as plt

def plot_speed(time_data, speed_data):
    plt.plot(time_data, speed_data)
    plt.xlabel("Time (steps)")
    plt.ylabel("Speed (m/s)")
    plt.title("Vehicle Speed Over Time")
    plt.grid()
    plt.show()