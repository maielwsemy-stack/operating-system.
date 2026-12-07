from collections import deque


def make_result(process, completion_time):
    turnaround_time = (
        completion_time - process["arrival_time"]
    )

    waiting_time = (
        turnaround_time - process["burst_time"]
    )

    return {
        "process_id": process["process_id"],
        "arrival_time": process["arrival_time"],
        "burst_time": process["burst_time"],
        "priority": process["priority"],
        "completion_time": completion_time,
        "turnaround_time": turnaround_time,
        "waiting_time": waiting_time
    }


def fcfs(processes):
    ordered = sorted(
        processes,
        key=lambda p: (p["arrival_time"], p["process_id"])
    )

    current_time = 0
    results = []

    for process in ordered:
        if current_time < process["arrival_time"]:
            current_time = process["arrival_time"]

        current_time += process["burst_time"]

        results.append(
            make_result(process, current_time)
        )

    return sorted(results, key=lambda p: p["process_id"])


def sjf(processes):
    current_time = 0
    completed = set()
    results = []

    while len(completed) < len(processes):

        available = [
            p for p in processes
            if p["arrival_time"] <= current_time
            and p["process_id"] not in completed
        ]

        if not available:
            next_process = min(
                (
                    p for p in processes
                    if p["process_id"] not in completed
                ),
                key=lambda p: (p["arrival_time"], p["process_id"])
            )

            current_time = next_process["arrival_time"]
            continue

        process = min(
            available,
            key=lambda p: (p["burst_time"], p["process_id"])
        )

        current_time += process["burst_time"]

        results.append(
            make_result(process, current_time)
        )

        completed.add(process["process_id"])

    return sorted(results, key=lambda p: p["process_id"])


def priority_scheduling(processes):
    current_time = 0
    completed = set()
    results = []

    while len(completed) < len(processes):

        available = [
            p for p in processes
            if p["arrival_time"] <= current_time
            and p["process_id"] not in completed
        ]

        if not available:
            next_process = min(
                (
                    p for p in processes
                    if p["process_id"] not in completed
                ),
                key=lambda p: (p["arrival_time"], p["process_id"])
            )

            current_time = next_process["arrival_time"]
            continue

        process = max(
            available,
            key=lambda p: (
                p["priority"],
                -p["process_id"]
            )
        )

        current_time += process["burst_time"]

        results.append(
            make_result(process, current_time)
        )

        completed.add(process["process_id"])

    return sorted(results, key=lambda p: p["process_id"])


def round_robin(processes, quantum):
    if quantum <= 0:
        raise ValueError("Time Quantum must be greater than zero.")

    ordered = sorted(
        processes,
        key=lambda p: (p["arrival_time"], p["process_id"])
    )

    ready_queue = deque()

    remaining = {
        p["process_id"]: p["burst_time"]
        for p in ordered
    }

    results = []
    current_time = 0
    index = 0
    eps = 1e-9

    while index < len(ordered) or ready_queue:

        if not ready_queue and index < len(ordered):
            current_time = max(
                current_time,
                ordered[index]["arrival_time"]
            )

        while (
            index < len(ordered)
            and ordered[index]["arrival_time"] <= current_time + eps
        ):
            ready_queue.append(ordered[index])
            index += 1

        process = ready_queue.popleft()
        pid = process["process_id"]

        execution_time = min(
            quantum,
            remaining[pid]
        )

        current_time += execution_time
        remaining[pid] -= execution_time

        while (
            index < len(ordered)
            and ordered[index]["arrival_time"] <= current_time + eps
        ):
            ready_queue.append(ordered[index])
            index += 1

        if remaining[pid] > eps:
            ready_queue.append(process)
        else:
            results.append(
                make_result(process, current_time)
            )

    return sorted(results, key=lambda p: p["process_id"])


def multilevel_queue(
    processes,
    quantum,
    priority_threshold=8
):
    if quantum <= 0:
        raise ValueError("Time Quantum must be greater than zero.")

    ordered = sorted(
        processes,
        key=lambda p: (p["arrival_time"], p["process_id"])
    )

    high_queue = deque()
    low_queue = deque()

    remaining = {
        p["process_id"]: p["burst_time"]
        for p in ordered
    }

    results = []
    current_time = 0
    index = 0
    eps = 1e-9

    while (
        index < len(ordered)
        or high_queue
        or low_queue
    ):

        while (
            index < len(ordered)
            and ordered[index]["arrival_time"] <= current_time + eps
        ):
            process = ordered[index]

            if process["priority"] >= priority_threshold:
                high_queue.append(process)
            else:
                low_queue.append(process)

            index += 1

        if not high_queue and not low_queue:

            if index < len(ordered):
                current_time = max(
                    current_time,
                    ordered[index]["arrival_time"]
                )

                continue

        if high_queue:
            process = high_queue.popleft()
            execution_time = remaining[process["process_id"]]

        else:
            process = low_queue.popleft()

            execution_time = min(
                quantum,
                remaining[process["process_id"]]
            )

        pid = process["process_id"]

        current_time += execution_time
        remaining[pid] -= execution_time

        while (
            index < len(ordered)
            and ordered[index]["arrival_time"] <= current_time + eps
        ):
            new_process = ordered[index]

            if new_process["priority"] >= priority_threshold:
                high_queue.append(new_process)
            else:
                low_queue.append(new_process)

            index += 1

        if remaining[pid] <= eps:
            results.append(
                make_result(process, current_time)
            )

        elif process["priority"] < priority_threshold:
            low_queue.append(process)

    return sorted(results, key=lambda p: p["process_id"])


def calculate_averages(results):
    if not results:
        return 0, 0

    average_waiting = sum(
        p["waiting_time"] for p in results
    ) / len(results)

    average_turnaround = sum(
        p["turnaround_time"] for p in results
    ) / len(results)

    return average_waiting, average_turnaround