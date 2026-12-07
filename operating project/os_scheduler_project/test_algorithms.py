from algorithms import (
    fcfs,
    sjf,
    priority_scheduling,
    round_robin,
    multilevel_queue,
    calculate_averages
)


processes = [
    {
        "process_id": 1,
        "arrival_time": 0,
        "burst_time": 5,
        "priority": 3
    },
    {
        "process_id": 2,
        "arrival_time": 1,
        "burst_time": 3,
        "priority": 9
    },
    {
        "process_id": 3,
        "arrival_time": 2,
        "burst_time": 2,
        "priority": 5
    },
    {
        "process_id": 4,
        "arrival_time": 4,
        "burst_time": 4,
        "priority": 8
    }
]


algorithms = {
    "FCFS": fcfs(processes),
    "SJF": sjf(processes),
    "Priority": priority_scheduling(processes),
    "Round Robin": round_robin(processes, 2),
    "Multilevel Queue": multilevel_queue(processes, 2)
}


for name, results in algorithms.items():

    assert len(results) == len(processes), (
        f"{name}: Incorrect number of results"
    )

    for result in results:

        assert result["waiting_time"] >= -1e-9, (
            f"{name}: Negative waiting time"
        )

        assert abs(
            result["turnaround_time"]
            - result["waiting_time"]
            - result["burst_time"]
        ) < 1e-8, (
            f"{name}: Incorrect time calculations"
        )

    average_waiting, average_turnaround = calculate_averages(results)

    assert average_waiting >= 0
    assert average_turnaround >= 0

    print(name, "PASSED")


print("\nAll tests passed!")