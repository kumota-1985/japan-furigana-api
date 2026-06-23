#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Japanese Furigana / Kana Converter API  --  flip_furiganaapi/app.py
================================================================================
日本語(漢字)テキストを ひらがな / カタカナ / ローマ字 に変換するAPI。
氏名フォームの自動ふりがな入力など、日本のWebで定番のニーズ。
エンジン = pykakasi(辞書同梱・外部データ/APIキー不要 = 純コンピュート = ToSフリー)。

  - GET /v1/furigana?text=東京都   全形(ひら/カナ/ローマ字 + 単語分割)
  - GET /v1/convert?text=...&to=hiragana|katakana|romaji   1形だけ

  pip install -r requirements.txt
  uvicorn app:app --reload --port 8005   → http://127.0.0.1:8005/docs
"""
import os
from typing import Optional

import pykakasi
from fastapi import FastAPI, Header, HTTPException, Query
from fastapi.responses import HTMLResponse, PlainTextResponse

_KKS = pykakasi.kakasi()
MAX_LEN = int(os.environ.get("FURIGANA_MAX_LEN", "2000"))
RAPIDAPI_SECRET = os.environ.get("RAPIDAPI_PROXY_SECRET")
PRO_KEYS = set(k.strip() for k in os.environ.get("FURIGANA_KEYS", "").split(",") if k.strip())

app = FastAPI(
    title="Japanese Furigana / Kana Converter API",
    version="1.0.0",
    description="Convert Japanese (kanji) text to hiragana, katakana and romaji in one call, "
                "with per-word breakdown. Great for auto-filling name readings (furigana) on forms. "
                "Engine: pykakasi (no external data or key).",
)


def auth(x_api_key: Optional[str], rapid_secret: Optional[str]) -> None:
    if RAPIDAPI_SECRET:
        if rapid_secret == RAPIDAPI_SECRET:
            return
        if x_api_key and x_api_key in PRO_KEYS:
            return
        raise HTTPException(status_code=403, detail="Requests must go through the RapidAPI marketplace.")


def _check(text: str) -> str:
    if text is None or text == "":
        raise HTTPException(status_code=422, detail="text is required")
    if len(text) > MAX_LEN:
        raise HTTPException(status_code=422, detail=f"text too long (max {MAX_LEN} chars)")
    return text


def _convert(text: str) -> dict:
    words = _KKS.convert(text)
    return {
        "text": text,
        "hiragana": "".join(w["hira"] for w in words),
        "katakana": "".join(w["kana"] for w in words),
        "romaji": " ".join(w["hepburn"] for w in words).strip(),
        "words": [{"orig": w["orig"], "hiragana": w["hira"], "katakana": w["kana"],
                   "romaji": w["hepburn"]} for w in words],
    }


# --------------------------------------------------------------------------- #
@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def root():
    return ('<h2>Japanese Furigana / Kana Converter API</h2>'
            '<p>Kanji → hiragana / katakana / romaji in one call.</p>'
            '<p>→ <a href="/docs">/docs</a>. <code>/v1/furigana?text=東京都</code></p>')


@app.get("/ping", include_in_schema=False)
def ping():
    return {"status": "ok"}


@app.get("/llms.txt", response_class=PlainTextResponse, include_in_schema=False)
def llms_txt():
    return """# Japanese Furigana / Kana Converter API
> Convert Japanese kanji text to hiragana, katakana and romaji (furigana). No external data or key.

Base URL: https://japan-furigana-api.onrender.com
Docs: https://japan-furigana-api.onrender.com/docs
OpenAPI: https://japan-furigana-api.onrender.com/openapi.json

## Endpoints
- GET /v1/furigana?text=東京都 - full breakdown: hiragana, katakana, romaji + per-word segments
- GET /v1/convert?text=...&to=hiragana|katakana|romaji - just one target form
- Access: via the RapidAPI marketplace (subscribe for a key)
"""


@app.get("/v1/furigana")
def furigana(text: str = Query(..., description="変換する日本語テキスト。例: 東京都千代田区"),
             x_api_key: Optional[str] = Header(None),
             x_rapidapi_proxy_secret: Optional[str] = Header(None)):
    """漢字テキストを ひらがな/カタカナ/ローマ字 に変換(単語分割つき)。"""
    auth(x_api_key, x_rapidapi_proxy_secret)
    return _convert(_check(text))


@app.get("/v1/convert")
def convert(text: str = Query(...),
            to: str = Query("hiragana", description="hiragana / katakana / romaji"),
            x_api_key: Optional[str] = Header(None),
            x_rapidapi_proxy_secret: Optional[str] = Header(None)):
    """1つの形だけ欲しい場合の簡易版。to で出力形式を指定。"""
    auth(x_api_key, x_rapidapi_proxy_secret)
    if to not in ("hiragana", "katakana", "romaji"):
        raise HTTPException(status_code=422, detail="to must be hiragana, katakana or romaji")
    full = _convert(_check(text))
    return {"text": text, "to": to, "result": full[to]}
