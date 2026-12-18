# 12-19 (Opus; FableAnswer v34 7.8 "the policy side, one per GPU"): the FastWAM policy server's environment for the
# 8-GPU RTX 5090 server. FROM the RoboMME image already on that machine (CUDA 12.8 base, uv, Python 3.11 under /root):
# nothing large is pulled from a registry. FastWAM's own pins (pyproject.toml) go into a separate venv /opt/mwam, so
# RoboMME's /app/.venv is untouched; torch 2.7.1+cu128 runs on Blackwell (sm_120). deepspeed is left out (nothing under
# src/fastwam imports it); ftfy (the T5 tokenizer's cleaner), h5py / scipy / pytest (the unit tests) are added.
# Our code and the model files are NOT baked in: the checkout is mounted at /workspace/FastWAM-memory2 and the resources
# at /workspace/FastWAM (the H200s' layout), so a code change needs no rebuild.
FROM robomme:582ab30
# 12-19 04:4x: the first build failed at uv's bytecode compile ("No file descriptors available (os error 24)"; the
# RoboMME image sets UV_COMPILE_BYTECODE): compiling is off here (Python compiles on first import), the build gets a
# higher open-file limit (robomme_setup_8x5090_b.sh: docker build --ulimit), and uv's download cache is a build cache
# mount, so a failed build does not download torch again.
ENV UV_LINK_MODE=copy UV_HTTP_TIMEOUT=300 PYTHONNOUSERSITE=1 UV_COMPILE_BYTECODE=0 UV_CACHE_DIR=/root/.cache/uv
RUN --mount=type=cache,target=/root/.cache/uv uv venv /opt/mwam --python 3.11 --seed \
 && uv pip install --python /opt/mwam/bin/python --index-url https://download.pytorch.org/whl/cu128 \
      torch==2.7.1+cu128 torchvision==0.22.1+cu128 \
 && uv pip install --python /opt/mwam/bin/python \
      accelerate==1.12.0 av==15.1.0 boto3==1.35.99 datasets==4.8.5 einops==0.8.1 gitpython==3.1.45 \
      huggingface-hub==0.29.2 hydra-core==1.3.2 imageio==2.37.0 imageio-ffmpeg==0.6.0 jsonlines==4.0.0 \
      modelscope==1.34.0 numpy==2.2.6 omegaconf==2.3.0 packaging==25.0 pandas==2.2.3 pillow==12.0.0 pyarrow==24.0.0 \
      regex==2025.11.3 rich==14.2.0 safetensors==0.5.3 termcolor==2.5.0 torchcodec==0.4.0 tqdm==4.68.3 \
      transformers==4.49.0 typing-extensions==4.15.0 wandb==0.23.1 ftfy h5py scipy pytest pyyaml \
 && /opt/mwam/bin/python -c "import torch, torchvision, transformers, einops, safetensors, ftfy; print('mwam venv', torch.__version__, torch.version.cuda)" \
 && /opt/mwam/bin/python -m pip freeze > /opt/mwam/FREEZE.txt
WORKDIR /workspace/FastWAM-memory2
ENTRYPOINT []
CMD ["bash"]
