"""Collect replies from a local or open-source chat model.

Sends each benchmark prompt, unchanged and in a new conversation, to a server with
an OpenAI-compatible chat API and saves the reply as answers/<name>/<id>.md, ready
for run.py. Works with Ollama (the default URL), llama.cpp's llama-server, LM Studio
and vLLM. Uses only the standard library and contacts only the URL given.

Usage
-----
python collect.py --model qwen3:8b --name ollama-qwen3-8b
python collect.py --model qwen3:8b --name ollama-qwen3-8b --runs 3
python collect.py --model qwen3:8b --name ollama-qwen3-8b --only q007,q016
python collect.py --model my-model --name llamacpp-my-model --base-url http://localhost:8080/v1
python collect.py --model qwen3:8b --name ollama-qwen3-8b-docs --context context/api_docs

Then score:  python run.py answers/<name>   (answers/<name>/run1, ... with --runs)

With --context DIR, the file DIR/<id>.md (if present) is placed before the prompt as
documentation to use (see context/build_api_docs.py). Its length counts against the
model's context window: with Ollama, use a model whose num_ctx is large enough.

Only the final answer is saved: reasoning returned in a separate field or inside
<think> tags is dropped, as a web interface would hide it. Existing answers are
kept unless --overwrite is given.
"""

import argparse
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

from run import ROOT, load_questions

DEFAULT_URL = "http://localhost:11434/v1"  # Ollama
CONTEXT_TEMPLATE = """Use the following MNE-Python documentation to answer the question.

<documentation>
{docs}
</documentation>

Question:
{prompt}"""


def build_prompt(q, context_dir):
    prompt = q["prompt"].strip()
    if context_dir is None:
        return prompt
    docs_file = context_dir / f"{q['id']}.md"
    if not docs_file.exists():
        return prompt
    return CONTEXT_TEMPLATE.format(docs=docs_file.read_text(encoding="utf-8").strip(), prompt=prompt)


def request_json(url, payload=None, api_key=None, timeout=60):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def has_text(path):
    """True if path holds a saved reply. After a hard shutdown, Windows can leave a
    file of the right size that holds only NUL bytes; that counts as missing."""
    if not path.exists():
        return False
    return path.read_bytes().replace(b"\0", b"").strip() != b""


def save(path, text):
    """Write the reply and force it to disk before going on, so a crash or power
    loss right after cannot leave a NUL-filled file behind."""
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as fid:
        fid.write(text)
        fid.flush()
        os.fsync(fid.fileno())
    os.replace(tmp, path)


def list_models(base_url, api_key):
    out = request_json(f"{base_url}/models", api_key=api_key, timeout=30)
    return [m.get("id") for m in out.get("data", [])]


def ask(base_url, model, prompt, temperature, api_key, timeout):
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
    }
    if temperature is not None:
        payload["temperature"] = temperature
    out = request_json(f"{base_url}/chat/completions", payload, api_key, timeout)
    text = out["choices"][0]["message"].get("content") or ""
    return re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()


def ollama_details(base_url, model):
    """Parameter count and quantization from Ollama's /api/show, if available."""
    root = base_url.removesuffix("/v1")
    try:
        info = request_json(f"{root}/api/show", {"model": model}, timeout=30)
    except (urllib.error.URLError, OSError, ValueError):
        return []
    details = info.get("details", {})
    keys = ("family", "parameter_size", "quantization_level")
    return [str(details[k]) for k in keys if details.get(k)]


def write_readme(out_dir, args, details, saved):
    readme = out_dir / "README.md"
    if not readme.exists():
        temp = args.temperature if args.temperature is not None else "server default"
        if args.context:
            mode = f"documentation from {args.context}/<id>.md placed before each prompt"
        else:
            mode = "prompt sent unchanged"
        model = args.model + (f" ({', '.join(details)})" if details else "")
        readme.write_text(
            f"Assistant: {args.name} (collected with collect.py)\n"
            f"Model: {model}\n"
            f"Endpoint: {args.base_url} (OpenAI-compatible chat API)\n"
            f"Mode: new conversation per question, {mode}, no system prompt\n"
            f"Temperature: {temp}\n\n"
            f"Log:\n",
            encoding="utf-8",
        )
    with open(readme, "a", encoding="utf-8") as fid:
        fid.write(
            f"- {datetime.date.today()}: saved {saved} replies "
            f"(runs={args.runs}, only={args.only or 'all'})\n"
        )


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--model", required=True, help="model name as the server knows it")
    parser.add_argument("--name", required=True, help="folder name under answers/")
    parser.add_argument("--base-url", default=DEFAULT_URL)
    parser.add_argument("--runs", type=int, default=1, help="repeat each prompt N times")
    parser.add_argument("--temperature", type=float, help="default: the server's")
    parser.add_argument("--only", default="", help="question ids or prefixes, e.g. q007,q016")
    parser.add_argument("--api-key-env", help="environment variable holding an API key")
    parser.add_argument("--timeout", type=int, default=900, help="seconds per reply")
    parser.add_argument("--context", help="folder of <id>.md documentation to put before each prompt")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    args.base_url = args.base_url.rstrip("/")

    api_key = None
    if args.api_key_env:
        api_key = os.environ.get(args.api_key_env)
        if not api_key:
            sys.exit(f"environment variable {args.api_key_env} is not set")
    try:
        models = list_models(args.base_url, api_key)
    except (urllib.error.URLError, OSError, ValueError) as exc:
        sys.exit(f"cannot reach {args.base_url} ({exc}). Is the server running?")
    if models and args.model not in models:
        print(f"warning: {args.model!r} not in the server's model list: {models}")

    wanted = tuple(s.strip() for s in args.only.split(",") if s.strip())
    questions = [q for q in load_questions() if not wanted or q["id"].startswith(wanted)]
    context_dir = None
    if args.context:
        context_dir = Path(args.context)
        if not context_dir.is_dir():
            sys.exit(f"--context folder not found: {context_dir}")
    out_dir = ROOT / "answers" / args.name
    saved = 0
    for run in range(1, args.runs + 1):
        run_dir = out_dir if args.runs == 1 else out_dir / f"run{run}"
        run_dir.mkdir(parents=True, exist_ok=True)
        for q in questions:
            dest = run_dir / f"{q['id']}.md"
            if has_text(dest) and not args.overwrite:
                print(f"skip {dest.relative_to(ROOT)} (exists)")
                continue
            print(f"run {run}/{args.runs}: {q['id']}", flush=True)
            try:
                text = ask(
                    args.base_url,
                    args.model,
                    build_prompt(q, context_dir),
                    args.temperature,
                    api_key,
                    args.timeout,
                )
            except (urllib.error.URLError, OSError, KeyError, IndexError, ValueError) as exc:
                print(f"  failed: {exc}")
                continue
            save(dest, text + "\n")
            saved += 1
    if saved:
        write_readme(out_dir, args, ollama_details(args.base_url, args.model), saved)
    print(f"saved {saved} replies in {out_dir.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
