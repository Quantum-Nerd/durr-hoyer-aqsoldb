import os
import shutil
import kagglehub

path = kagglehub.dataset_download(
    "sorkun/aqsoldb-a-curated-aqueous-solubility-dataset"
)
for name in os.listdir(path):
  shutil.move(os.path.join(path, name), name)