
import pandas as pd
import matplotlib.pyplot as plt

# Read the experimental results
data = pd.read_csv("evaluation_scenario_results_10_trials.csv")

# Separate the two methods
rule_based = data[data["method"] == "RULE-BASED"]
agentic = data[data["method"] == "AGENTIC"]

# Create the graph
plt.figure(figsize=(9, 5))

plt.plot(
    rule_based["trial"],
    rule_based["total_distance"],
    marker="o",
    label="Rule-Based"
)

plt.plot(
    agentic["trial"],
    agentic["total_distance"],
    marker="o",
    label="Agentic"
)

# Add graph details
plt.title("Total Mission Distance Across 10 Trials")
plt.xlabel("Trial Number")
plt.ylabel("Total Distance (Grid Units)")

plt.xticks(range(1, 11))
plt.legend()
plt.grid(True)

# Display and save
plt.ylim(0, 120)
plt.savefig("total_distance_comparison.png", dpi=300)
plt.show()


# GRAPH 2: Decision Time Comparison


# GRAPH 2: Decision Time Comparison

plt.figure(figsize=(9, 5))

methods = ["Rule-Based", "Agentic"]

decision_times = [
    rule_based["average_decision_time"].mean(),
    agentic["average_decision_time"].mean()
]

plt.bar(
    methods,
    decision_times,
    color=["skyblue", "orange"]
)

plt.title("Average Decision Time Comparison")
plt.xlabel("Method")
plt.ylabel("Decision Time (Seconds)")
plt.yscale("log")

plt.grid(axis="y")

plt.savefig("decision_time_comparison.png", dpi=300)
plt.show()



# GRAPH 3: Fallback Decisions

plt.figure(figsize=(9, 5))

plt.bar(
    agentic["trial"],
    agentic["fallback_count"]
)

plt.title("Fallback Decisions Across 10 Agentic Trials")
plt.xlabel("Trial Number")
plt.ylabel("Number of Fallback Decisions")

plt.xticks(range(1, 11))
plt.yticks(range(0, 5))
plt.grid(axis="y")

plt.savefig("agentic_fallbacks_per_trial.png", dpi=300)
plt.show()
