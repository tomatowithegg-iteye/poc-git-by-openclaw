#!/usr/bin/env python3
import argparse
import json
import os
import pathlib
import re
import sys
import ssl
import urllib.request

# 创建不验证SSL的上下文
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

TAVILY_URL = "https://api.tavily.com/search"

def load_key():
    key = os.environ.get("TAVILY_API_KEY")
    if key:
        return key.strip()

    env_path = pathlib.Path.home() / ".openclaw" / ".env"
    if env_path.exists():
        try:
            txt = env_path.read_text(encoding="utf-8", errors="ignore")
            m = re.search(r'^\s*TAVILY_API_KEY\s*=\s*(.+?)\s*$', txt, re.M)
            if m:
                v = m.group(1).strip().strip('"').strip("'")
                if v:
                    return v
        except Exception:
            pass

    return None

def tavily_search(query: str, max_results: int):
    key = load_key()
    if not key:
        raise SystemExit("Missing TAVILY_API_KEY")

    payload = {
        "api_key": key,
        "query": query,
        "max_results": max_results,
        "search_depth": "basic",
        "include_answer": False,
        "include_images": False,
        "include_raw_content": False,
    }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        TAVILY_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        # 使用不验证SSL的上下文
        with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
            result = json.load(resp)
            return result
    except Exception as e:
        return {"error": str(e), "query": query}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", required=True)
    parser.add_argument("--max-results", type=int, default=3)
    args = parser.parse_args()
    
    result = tavily_search(args.query, args.max_results)
    print(json.dumps(result, indent=2, ensure_ascii=False))
