import tkinter as tk
from tkinter import ttk, messagebox

from process_generator import generate_all_processes
from algorithms import (
    fcfs,
    sjf,
    priority_scheduling,
    round_robin,
    multilevel_queue,
    calculate_averages
)


processes = []


root = tk.Tk()
root.title("CPU Scheduling Simulator")
root.geometry("1100x750")
root.minsize(850, 600)


# -------------------------
# Title
# -------------------------

title_label = tk.Label(
    root,
    text="CPU Scheduling Simulator",
    font=("Arial", 22, "bold")
)
title_label.pack(pady=15)


# -------------------------
# Process Generation
# -------------------------

generate_button = tk.Button(
    root,
    text="Generate Processes",
    font=("Arial", 11, "bold"),
    command=lambda: generate_processes()
)
generate_button.pack(pady=5)


# -------------------------
# Processes Table
# -------------------------

process_frame = tk.LabelFrame(
    root,
    text="Generated Processes",
    font=("Arial", 12, "bold")
)
process_frame.pack(fill="both", padx=15, pady=10)

process_columns = (
    "ID",
    "Arrival",
    "Burst",
    "Priority"
)

process_table = ttk.Treeview(
    process_frame,
    columns=process_columns,
    show="headings",
    height=6
)

for column in process_columns:
    process_table.heading(column, text=column)
    process_table.column(column, width=150, anchor="center")

process_table.pack(fill="both", expand=True, padx=5, pady=5)


# -------------------------
# Scheduler Controls
# -------------------------

control_frame = tk.LabelFrame(
    root,
    text="Scheduler Controls",
    font=("Arial", 12, "bold")
)
control_frame.pack(fill="x", padx=15, pady=10)


tk.Label(
    control_frame,
    text="Select Algorithm:"
).grid(row=0, column=0, padx=5, pady=10)

algorithm_box = ttk.Combobox(
    control_frame,
    values=[
        "FCFS",
        "SJF",
        "Priority",
        "Round Robin",
        "Multilevel Queue"
    ],
    state="readonly",
    width=20
)

algorithm_box.current(0)
algorithm_box.grid(row=0, column=1, padx=5)


tk.Label(
    control_frame,
    text="Time Quantum:"
).grid(row=0, column=2, padx=5)

quantum_entry = tk.Entry(
    control_frame,
    width=10
)

quantum_entry.insert(0, "2")
quantum_entry.grid(row=0, column=3, padx=5)


run_button = tk.Button(
    control_frame,
    text="Run Scheduler",
    command=lambda: run_scheduler()
)

run_button.grid(row=0, column=4, padx=10)


compare_button = tk.Button(
    control_frame,
    text="Compare All",
    command=lambda: compare_all()
)

compare_button.grid(row=0, column=5, padx=10)


# -------------------------
# Results Table
# -------------------------

result_frame = tk.LabelFrame(
    root,
    text="Scheduling Results",
    font=("Arial", 12, "bold")
)
result_frame.pack(fill="both", expand=True, padx=15, pady=10)


result_columns = (
    "ID",
    "Arrival",
    "Burst",
    "Priority",
    "Completion",
    "Turnaround",
    "Waiting"
)

result_table = ttk.Treeview(
    result_frame,
    columns=result_columns,
    show="headings",
    height=10
)

for column in result_columns:
    result_table.heading(column, text=column)
    result_table.column(column, width=125, anchor="center")

result_table.pack(fill="both", expand=True, padx=5, pady=5)


# -------------------------
# Average Labels
# -------------------------

average_frame = tk.Frame(root)
average_frame.pack(pady=10)

waiting_label = tk.Label(
    average_frame,
    text="Average Waiting Time: --",
    font=("Arial", 12, "bold")
)
waiting_label.grid(row=0, column=0, padx=20)


turnaround_label = tk.Label(
    average_frame,
    text="Average Turnaround Time: --",
    font=("Arial", 12, "bold")
)
turnaround_label.grid(row=0, column=1, padx=20)


# -------------------------
# Generate Processes Function
# -------------------------

def generate_processes():
    global processes

    try:
        processes = generate_all_processes()

        for item in process_table.get_children():
            process_table.delete(item)

        for item in result_table.get_children():
            result_table.delete(item)

        for process in processes:
            process_table.insert(
                "",
                "end",
                values=(
                    process["process_id"],
                    process["arrival_time"],
                    process["burst_time"],
                    process["priority"]
                )
            )

        waiting_label.config(
            text="Average Waiting Time: --"
        )

        turnaround_label.config(
            text="Average Turnaround Time: --"
        )

        messagebox.showinfo(
            "Success",
            "Processes generated successfully!"
        )

    except Exception as error:
        messagebox.showerror(
            "Error",
            str(error)
        )


# -------------------------
# Run Scheduler Function
# -------------------------

def run_scheduler():
    if not processes:
        messagebox.showwarning(
            "Warning",
            "Generate processes first."
        )
        return

    selected_algorithm = algorithm_box.get()

    try:
        quantum = float(quantum_entry.get())

        if quantum <= 0:
            raise ValueError("Time Quantum must be positive.")

        if selected_algorithm == "FCFS":
            results = fcfs(processes)

        elif selected_algorithm == "SJF":
            results = sjf(processes)

        elif selected_algorithm == "Priority":
            results = priority_scheduling(processes)

        elif selected_algorithm == "Round Robin":
            results = round_robin(processes, quantum)

        elif selected_algorithm == "Multilevel Queue":
            results = multilevel_queue(processes, quantum)

        else:
            return

        display_results(results)

    except Exception as error:
        messagebox.showerror(
            "Error",
            str(error)
        )


# -------------------------
# Display Results Function
# -------------------------

def display_results(results):

    for item in result_table.get_children():
        result_table.delete(item)

    for result in results:
        result_table.insert(
            "",
            "end",
            values=(
                result["process_id"],
                f"{result['arrival_time']:.2f}",
                f"{result['burst_time']:.2f}",
                result["priority"],
                f"{result['completion_time']:.2f}",
                f"{result['turnaround_time']:.2f}",
                f"{result['waiting_time']:.2f}"
            )
        )

    avg_waiting, avg_turnaround = calculate_averages(results)

    waiting_label.config(
        text=f"Average Waiting Time: {avg_waiting:.2f}"
    )

    turnaround_label.config(
        text=f"Average Turnaround Time: {avg_turnaround:.2f}"
    )


# -------------------------
# Save Comparison Function
# -------------------------

def save_comparison(comparison_results):

    from pathlib import Path

    output_file = (
        Path(__file__).resolve().parent / "comparison.txt"
    )

    with open(output_file, "w") as file:

        file.write("CPU Scheduling Algorithms Comparison\n")
        file.write("=" * 45 + "\n\n")

        for result in comparison_results:

            file.write(
                f"Algorithm: {result['name']}\n"
            )

            file.write(
                f"Average Waiting Time: "
                f"{result['waiting']:.2f}\n"
            )

            file.write(
                f"Average Turnaround Time: "
                f"{result['turnaround']:.2f}\n"
            )

            file.write("-" * 45 + "\n")

    messagebox.showinfo(
        "Saved",
        f"Comparison saved to:\n{output_file}"
    )


# -------------------------
# Compare All Function
# -------------------------

def compare_all():

    if not processes:
        messagebox.showwarning(
            "Warning",
            "Generate processes first."
        )
        return

    try:
        quantum = float(quantum_entry.get())

        if quantum <= 0:
            raise ValueError("Time Quantum must be positive.")

        all_results = {
            "FCFS": fcfs(processes),
            "SJF": sjf(processes),
            "Priority": priority_scheduling(processes),
            "Round Robin": round_robin(processes, quantum),
            "Multilevel Queue": multilevel_queue(processes, quantum)
        }

        comparison_results = []

        for name, results in all_results.items():

            avg_waiting, avg_turnaround = calculate_averages(results)

            comparison_results.append({
                "name": name,
                "waiting": avg_waiting,
                "turnaround": avg_turnaround
            })

        save_comparison(comparison_results)

        comparison_window = tk.Toplevel(root)
        comparison_window.title("Algorithms Comparison")
        comparison_window.geometry("650x400")

        tk.Label(
            comparison_window,
            text="Scheduling Algorithms Comparison",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        columns = (
            "Algorithm",
            "Average Waiting",
            "Average Turnaround"
        )

        table = ttk.Treeview(
            comparison_window,
            columns=columns,
            show="headings"
        )

        for column in columns:
            table.heading(column, text=column)
            table.column(column, width=190, anchor="center")

        table.pack(fill="both", expand=True, padx=10, pady=10)

        for result in comparison_results:
            table.insert(
                "",
                "end",
                values=(
                    result["name"],
                    f"{result['waiting']:.2f}",
                    f"{result['turnaround']:.2f}"
                )
            )

        best = min(
            comparison_results,
            key=lambda result: result["waiting"]
        )

        tk.Label(
            comparison_window,
            text=(
                f"Lowest Average Waiting Time: "
                f"{best['name']}"
            ),
            font=("Arial", 12, "bold")
        ).pack(pady=10)

    except Exception as error:
        messagebox.showerror(
            "Error",
            str(error)
        )


# -------------------------
# Start Application
# -------------------------

root.mainloop()