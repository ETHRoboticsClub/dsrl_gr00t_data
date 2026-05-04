# dsrl_gr00t_data

Dataset repository for GR00T-compatible teleoperation data.

## Contents

- `.cache/`
- `unitree_g1.LMPnPAppleToPlateDC/`

## Dataset

`unitree_g1.LMPnPAppleToPlateDC` contains a LeRobot / GR00T v2.1-style humanoid teleoperation dataset for Unitree G1.

- Robot type: humanoid
- Episodes: 103
- Frames: 78369
- FPS: 50
- Tasks: 2 task entries in metadata
- Main labeled task: `pick up the apple, walk left, and place the apple on the plate`

## Layout

- `data/chunk-000/`: per-episode parquet files
- `videos/chunk-000/observation.images.ego_view/`: recorded ego-view videos
- `meta/`: dataset schema, stats, tasks, and metadata
- `display_data.py`: plots action trajectories from a sample episode
- `display_parquet.py`: prints parquet columns and sample rows

## Quick Start

From the repository root:

```bash
cd unitree_g1.LMPnPAppleToPlateDC
python3 display_parquet.py
python3 display_data.py
```

## Notes

- The dataset metadata is stored under `unitree_g1.LMPnPAppleToPlateDC/meta/`.
- Parquet episodes follow the path pattern `data/chunk-{episode_chunk:03d}/episode_{episode_index:06d}.parquet`.
- Video files follow the path pattern `videos/chunk-{episode_chunk:03d}/{video_key}/episode_{episode_index:06d}.mp4`.