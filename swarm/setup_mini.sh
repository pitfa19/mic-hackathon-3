#!/bin/bash
# Clone upstream repos at their recorded commits and build the shared venv.
set -u
cd "$(dirname "$0")/.."
while read -r path url sha; do
  [ -d "$path/.git" ] && continue
  git clone -q --filter=blob:none "$url" "$path" && git -C "$path" checkout -q "$sha" && echo "cloned $path" || echo "FAILED $path"
done < swarm/upstream-repos.txt
uv venv -q --python 3.12 .venv-shared
uv pip install -q --python .venv-shared/bin/python numpy scipy pandas scikit-learn scikit-image matplotlib tifffile mrcfile h5py pillow tqdm opencv-python-headless torch torchvision pyarrow huggingface_hub requests ipykernel nbformat nbconvert
echo "venv done: $(.venv-shared/bin/python -c "import torch,sklearn;print(torch.__version__)")"
