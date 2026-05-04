from pathlib import Path
import shutil
import pandas as pd

ROOT = Path(".")
parquet_paths = sorted((ROOT / "data").glob("chunk-*/episode_*.parquet"))

backup_root = ROOT / "data_before_rewards"

print(f"Found {len(parquet_paths)} parquet episodes")

for path in parquet_paths:
    df = pd.read_parquet(path)

    # Backup original once
    backup_path = backup_root / path.relative_to(ROOT)
    backup_path.parent.mkdir(parents=True, exist_ok=True)

    if not backup_path.exists():
        shutil.copy2(path, backup_path)

    # Sparse reward:
    # every timestep gets 0
    # final timestep gets 1 because this is a successful teleop demo
    df["next.reward"] = 0.0
    df["next.done"] = False
    df["next.success"] = False

    if len(df) > 0:
        last_idx = df.index[-1]
        df.loc[last_idx, "next.reward"] = 1.0
        df.loc[last_idx, "next.done"] = True
        df.loc[last_idx, "next.success"] = True

    df.to_parquet(path, index=False)

    print(
        f"{path} | rows={len(df)} | "
        f"reward_sum={df['next.reward'].sum()} | "
        f"done_count={df['next.done'].sum()}"
    )

print("\nDone.")
print(f"Backups saved in: {backup_root}")