#!/bin/bash
# Save SLURM's records for the test job and every task of the array job.
# Run on Great Lakes after the array job finishes:  bash get_accounting.sh

TEST_JOB=529075
ARRAY_JOB=530375

sacct -j $TEST_JOB,$ARRAY_JOB \
    --format=JobID,JobName%12,AllocCPUS,State,Elapsed,TotalCPU,MaxRSS,ReqMem,Timelimit,NodeList \
    > results/sacct_report.txt

for id in $TEST_JOB $(sacct -j $ARRAY_JOB -X -n -o JobID); do
    seff $id
    echo
done > results/seff_report.txt

echo "Saved results/sacct_report.txt and results/seff_report.txt"
