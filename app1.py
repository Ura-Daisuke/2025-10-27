import os
from datetime import datetime
import shutil
from glob import glob

file_paths = glob('memo/*.txt')

for file_path in file_paths:
  stat = os.stat(file_path)

  creat_time = stat.st_birthtime
  creat_time = datetime.fromtimestamp(creat_time)

  file_path.split('/')[1]
  file_name = file_path.split('/')[1]
  
  year = creat_time.year
  month = creat_time.month
  day = creat_time.day

  new_file_name = f'{year}年{month}月{day}日_{file_name}'

  os.rename(file_path,f'memo/{new_file_name}')

  new_dir = f'interview/{year}年/{month}月'
  if not os.path.exists(new_dir):
    os.makedirs(new_dir)

  dest = f'interview/{year}年/{month}月/{new_file_name}'

  shutil.move(f'memo/{new_file_name}',dest)