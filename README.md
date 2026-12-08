# Dorm assignment: Random Serial Dictatorship vs. a lottery

**Question:** How much better off are students when dorm rooms are assigned by
Random Serial Dictatorship (RSD) instead of a random lottery, and how does that
depend on how similar students' preferences are?

In RSD, students are put in a random order and each one picks their favorite
room that's still available. In the lottery, every student just gets a random
room. The program simulates many markets of 1,000 students and 1,000 rooms and
measures the average rank of the room each student ends up with (1 = their top
choice).

Students' preferences mix a shared part (a "quality" score for each room that
everyone agrees on) and a personal part (each student's own random taste). The
weight on the shared part is alpha: at alpha = 0 everyone's tastes are
independent, and at alpha = 1 everyone has the exact same ranking.

## Files

- `rsd.py`: preference model, RSD, scoring, and the simulation
- `tests/test_rsd.py`: 6 pytest tests
- `environment.yml`: conda environment (Python 3.12, numpy, matplotlib, pytest)
- `run_test.sh`: small test job (runs the tests and 20 markets)
- `run_array.sh`: full run, a SLURM job array with one task per alpha (11 tasks overall)
- `get_accounting.sh`: saves the sacct and seff reports
- `analyze.py`: makes the results table, theory comparison, and plot
- `results/`: results for each alpha, sacct/seff reports, and the plot
- `logs/`: SLURM .out and .err files for every job
- `job_log.md`: job IDs

## Set up the environment (on Great Lakes)

```bash
git clone https://github.com/elconner87/rsd_dorm_matching.git
cd rsd_dorm_matching
module load mamba/py3.12
conda env create -f environment.yml
mkdir -p logs
```

## Run the tests

```bash
eval "$(conda shell.bash hook)"
conda activate rsd-dorms
python -m pytest
```

All 6 tests should pass. They check a small example worked out by hand, that
every room goes to exactly one student, that the first picker gets their top
choice, the preference model, the scoring function, and that the simulated
average rank at alpha = 0 matches the formula (n+1)/n × (1/2 + 1/3 + … + 1/(n+1)).

## Submit the jobs

1. Small test job (runs the tests plus 20 markets, to check time and memory):
   `sbatch run_test.sh`
2. Full run, 11 tasks with 1,000 markets each: `sbatch run_array.sh`.
   Each task uses 1 core, 300 MB, and a 3-minute limit, based on the test job
   (99 MB used, about 0.03 s per market). If you're on a different SLURM
   account, change the `--account` line in both scripts.
3. After all tasks finish, update the job IDs at the top of `get_accounting.sh`, then:
```bash
bash get_accounting.sh
python analyze.py
```
`analyze.py` prints the table and theory checks and saves
`results/avg_rank_vs_alpha.png`.

The random seed is fixed (2026 + task number), so rerunning gives the same results.


## AI assistance: 
  I used Claude to help draft code and how to convert my economics topic into this project,
  following the course's AI guidelines. Parts drafted with Claude are
  marked in comments. I reviewed all of the code and understand it. The written
  overview is entirely my own writing as instructed.
