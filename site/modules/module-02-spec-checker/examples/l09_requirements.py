import os
import shutil

GB = 1000 ** 3
NEED_CORES = 4
NEED_FREE_GB = 50

cores = os.cpu_count()
free_gb = shutil.disk_usage("/").free / GB

if cores >= NEED_CORES:
    print(f"Cores: {cores} (need {NEED_CORES})  PASS")
else:
    print(f"Cores: {cores} (need {NEED_CORES})  FAIL")
if free_gb >= NEED_FREE_GB:
    print(f"Free space: {free_gb:.0f} GB (need {NEED_FREE_GB})  PASS")
else:
    print(f"Free space: {free_gb:.0f} GB (need {NEED_FREE_GB})  FAIL")
