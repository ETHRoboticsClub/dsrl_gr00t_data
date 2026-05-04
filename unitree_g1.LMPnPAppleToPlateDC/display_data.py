import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_parquet("data/chunk-000/episode_000000.parquet")

time = df["timestamp"].to_numpy()
actions = np.stack(df["action"].to_numpy())

plt.figure(figsize=(12, 5))
for i in range(min(actions.shape[1], 12)):
    plt.plot(time, actions[:, i], label=f"action[{i}]")

plt.xlabel("Time")
plt.ylabel("Action value")
plt.title("G1 Teleop Actions Over Time")
plt.legend()

plt.tight_layout()
plt.savefig("g1_actions_episode_000000.png", dpi=200)
print("Saved plot to g1_actions_episode_000000.png")