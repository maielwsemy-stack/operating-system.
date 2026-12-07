from process_generator import generate_all_processes
from algorithms import (
    fcfs,
    sjf,
    priority_scheduling,
    round_robin,
    multilevel_queue,
    calculate_averages
)


def main():
    processes = generate_all_processes()

    print("\nGenerated Processes:")
    print("-" * 55)

    for p in processes:
        print(
            f"P{p['process_id']} | "
            f"Arrival: {p['arrival_time']} | "
            f"Burst: {p['burst_time']} | "
            f"Priority: {p['priority']}"
        )

    quantum = 2

    algorithms = {
        "FCFS": fcfs(processes),
        "SJF": sjf(processes),
        "Priority": priority_scheduling(processes),
        "Round Robin": round_robin(processes, quantum),
        "Multilevel Queue": multilevel_queue(processes, quantum)
    }

    print("\nScheduling Comparison")
    print("=" * 65)

    for name, results in algorithms.items():
        avg_waiting, avg_turnaround = calculate_averages(results)

        print(f"\nAlgorithm: {name}")
        print(f"Average Waiting Time: {avg_waiting:.2f}")
        print(f"Average Turnaround Time: {avg_turnaround:.2f}")

    print("\nProcesses saved in output.txt")


if __name__ == "__main__":
    main()