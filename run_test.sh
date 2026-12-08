#!/bin/bash
#SBATCH --job-name=rsd-test
#SBATCH --account=compfor203f26s001_class
#SBATCH --partition=standard
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err

# Small test job which runs the tests then a short simulation of 20 markets with alpha = 0
# to check everything works and to measure time and memory for the full run.

cd "$SLURM_SUBMIT_DIR"
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK

module load mamba/py3.12
eval "$(conda shell.bash hook)"
conda activate rsd-dorms

echo "Job ID: $SLURM_JOB_ID   Host: $(hostname)"
python -m pytest
python rsd.py 20
