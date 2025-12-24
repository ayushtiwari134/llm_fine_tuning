from huggingface_hub import snapshot_download

MODEL_ID = "mistralai/Mistral-7B-Instruct-v0.2"
LOCAL_DIR = "./mistral-7b"

snapshot_download(
    repo_id=MODEL_ID,
    local_dir=LOCAL_DIR,
    local_dir_use_symlinks=False,
    resume_download=True,
)
