#!/bin/bash
# usage: batch_prep.sh <pid> <first> <last>
cd "C:/Users/shj04/AppData/Local/Temp/claude/s/928896886257/scratchpad/sf67"
python -X utf8 wait_pid.py $1 5400 && python -X utf8 fetch_outputs.py $1 img && "C:/Users/shj04/miniconda3/envs/sec_env/python.exe" -X utf8 sheets.py img sheets $2 $3
