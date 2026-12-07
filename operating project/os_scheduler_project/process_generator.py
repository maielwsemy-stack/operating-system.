import random
import math
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "input.txt"
OUTPUT_FILE = BASE_DIR / "output.txt"
def read_input_file():
    with open(INPUT_FILE, "r") as file:
        lines = file.readlines()
    if len(lines) < 4:
        raise ValueError("Input file must contain 4 lines.")
    number_of_processes = int(lines[0])
    arrival_mean, arrival_std = map(float, lines[1].split())
    burst_mean, burst_std = map(float, lines[2].split())
    priority_lambda = float(lines[3])

    if number_of_processes <= 0:
        raise ValueError("Number of processes must be positive.")

    if arrival_std < 0 or burst_std < 0:
        raise ValueError("Standard deviation cannot be negative.")

    if burst_mean <= 0:
        raise ValueError("Burst mean must be positive.")

    if priority_lambda < 0:
        raise ValueError("Lambda cannot be negative.")
    return (
        number_of_processes,
        arrival_mean,
        arrival_std,
        burst_mean,
        burst_std,
        priority_lambda
    )
def generate_arrival_times(number_of_processes, mean, std):
    arrival_times = []
    for i in range(number_of_processes):
        arrival_time = random.gauss(mean, std)
        arrival_time = max(0, arrival_time)
        arrival_times.append(arrival_time)
    return arrival_times
def generate_burst_times(number_of_processes, mean, std):
    burst_times = []
    for i in range(number_of_processes):
        burst_time = random.gauss(mean, std)
        burst_time = max(0.01, burst_time)
        burst_times.append(burst_time)
    return burst_times
def generate_priorities(number_of_processes, lam):
    priorities = []
    L = math.exp(-lam)
    for i in range(number_of_processes):
        k = 0
        p = 1
        while p > L:
            k += 1
            p *= random.random()
        priority = k - 1
        priorities.append(priority)
    return priorities
def save_processes(arrival_times, burst_times, priorities):
    with open(OUTPUT_FILE, "w") as file:
        file.write(str(len(arrival_times)) + "\n")

        for i in range(len(arrival_times)):
            process_id = i + 1

            file.write(
                f"{process_id} "
                f"{arrival_times[i]:.2f} "
                f"{burst_times[i]:.2f} "
                f"{priorities[i]}\n"
            )
def read_processes():
    processes = []
    with open(OUTPUT_FILE, "r") as file:
        lines = file.readlines()

    for line in lines[1:]:
        data = line.split()

        process = {
            "process_id": int(data[0]),
            "arrival_time": float(data[1]),
            "burst_time": float(data[2]),
            "priority": int(data[3])
        }
        processes.append(process)
    return processes
def generate_all_processes():
    (
        number_of_processes,
        arrival_mean,
        arrival_std,
        burst_mean,
        burst_std,
        priority_lambda
    ) = read_input_file()
    arrival_times = generate_arrival_times(
        number_of_processes, arrival_mean, arrival_std
    )
    burst_times = generate_burst_times(
        number_of_processes, burst_mean, burst_std
    )
    priorities = generate_priorities(
        number_of_processes, priority_lambda
    )
    save_processes(arrival_times, burst_times, priorities)
    return read_processes()