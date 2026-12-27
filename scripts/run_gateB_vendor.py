# -*- coding: utf-8 -*-
"""Gate B vendor caller for the BLFW time-of-day measurement audit. API keys are
read from ~/.dsh/.credentials.yaml at runtime and never written to disk or stdout."""
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-THOR职业病监测审计"

PROVIDERS = {
    "deepseek": ("https://api.deepseek.com/chat/completions", "DEEPSEEK_API_KEY"),
    "zhipu": ("https://open.bigmodel.cn/api/paas/v4/chat/completions", "GLM_API_KEY"),
    "siliconflow": ("https://api.siliconflow.cn/v1/chat/completions", "SILICONFLOW_API_KEY"),
}


def load_key(name):
    cred = os.path.expanduser("~/.dsh/.credentials.yaml")
    if os.path.exists(cred):
        try:
            import yaml
            d = yaml.safe_load(open(cred, encoding="utf-8"))
            refs = d.get("refs") or {}
            if refs.get(name):
                return str(refs[name]).strip()
        except Exception:
            pass
        s = open(cred, encoding="utf-8").read()
        m = re.search(name + r":\s*(\S+)", s)
        if m:
            return m.group(1).strip('"').strip("'")
    return os.environ.get(name, "")


def main():
    if len(sys.argv) < 6:
        print("usage: provider model prompt_file out_file max_tokens [timeout_sec] [temperature]")
        return 2
    provider = sys.argv[1]
    model = sys.argv[2]
    prompt_file = sys.argv[3]
    out_file = sys.argv[4]
    max_tokens = int(sys.argv[5])
    timeout = int(sys.argv[6]) if len(sys.argv) > 6 else 900
    temperature = float(sys.argv[7]) if len(sys.argv) > 7 else 0.2
    if provider not in PROVIDERS:
        print("unknown provider", provider)
        return 2
    url, key_name = PROVIDERS[provider]
    key = load_key(key_name)
    if not key:
        print("missing key", key_name)
        return 2
    prompt_path = prompt_file if os.path.isabs(prompt_file) else os.path.join(STAGE3, prompt_file)
    prompt = open(prompt_path, encoding="utf-8").read()
    body = {"model": model, "messages": [{"role": "user", "content": prompt}],
            "temperature": temperature, "max_tokens": max_tokens}
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
                                 headers={"Authorization": "Bearer " + key, "Content-Type": "application/json",
                                          "User-Agent": "Mozilla/5.0"})
    t0 = time.time()
    out_path = out_file if os.path.isabs(out_file) else os.path.join(STAGE3, out_file)
    res = {"provider": provider, "model": model, "prompt_file": os.path.basename(prompt_path),
           "prompt_chars": len(prompt),
           "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
           "requested_at": time.strftime("%Y-%m-%dT%H:%M:%S")}
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            d = json.load(r)
        ch = d["choices"][0]
        text = ch["message"].get("content") or ""
        res.update({"ok": True, "elapsed_sec": round(time.time() - t0, 1), "usage": d.get("usage"),
                    "finish_reason": ch.get("finish_reason"), "text": text})
        open(out_path, "w", encoding="utf-8", newline="\n").write(json.dumps(res, ensure_ascii=False, indent=2))
        print("OK", provider, model, "chars", len(text), "elapsed", res["elapsed_sec"],
              "finish", res["finish_reason"])
        print("usage", res["usage"])
    except urllib.error.HTTPError as e:
        res.update({"ok": False, "elapsed_sec": round(time.time() - t0, 1),
                    "error": "HTTP %s %s" % (e.code, e.read().decode("utf-8", "replace")[:500])})
        open(out_path, "w", encoding="utf-8", newline="\n").write(json.dumps(res, ensure_ascii=False, indent=2))
        print("FAIL", json.dumps(res, ensure_ascii=False)[:600])
        return 1
    except Exception as e:
        res.update({"ok": False, "elapsed_sec": round(time.time() - t0, 1), "error": repr(e)[:500]})
        open(out_path, "w", encoding="utf-8", newline="\n").write(json.dumps(res, ensure_ascii=False, indent=2))
        print("FAIL", json.dumps(res, ensure_ascii=False)[:600])
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
