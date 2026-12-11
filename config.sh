#!/usr/bin/env bash
STORAGE_ROOT="/goinfre/$USER"
mkdir -p "$STORAGE_ROOT" 2>/dev/null || STORAGE_ROOT="/sgoinfre/$USER"
mkdir -p "$STORAGE_ROOT"

export UV_CACHE_DIR="$STORAGE_ROOT/.cache/uv"             # cache des paquets
export UV_PROJECT_ENVIRONMENT="$STORAGE_ROOT/venv_call"   # emplacement du venv
export HF_HOME="$STORAGE_ROOT/.cache/huggingface"         # cache du modèle
export UV_LINK_MODE=copy                                  # voir ci-dessous

mkdir -p "$UV_CACHE_DIR" "$UV_PROJECT_ENVIRONMENT" "$HF_HOME"
