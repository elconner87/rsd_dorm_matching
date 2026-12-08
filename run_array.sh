#!/bin/bash
#SBATCH --job-name=rsd
#SBATCH --account=compfor203f26s001_class
#SBATCH --partition=standard
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=300M          (was 1G: 99 MB used so have some wiggle room)
#SBATCH --time=00:03:00     (was 00:10:00: each task needs about 1 minute)
#SBATCH --array=0-10
#SBATCH --output=logs/%x-%A_%a.out
#SBATCH --error=logs/%x-%A_%a.err

# Full run so 11 array tasks, one per alpha value (0.0, 0.1, ..., 1.0).
# Each task simulates 1,000 markets of 1,000 students on 1 core.

cd "$SLURM_SUBMIT_DIR"
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK

module load mamba/py3.12
eval "$(conda shell.bash hook)"
conda activate rsd-dorms

echo "Job $SLURM_ARRAY_JOB_ID, task $SLURM_ARRAY_TASK_ID   Host: $(hostname)"
python rsd.py 1000
