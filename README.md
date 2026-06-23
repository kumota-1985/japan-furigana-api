# Japanese Furigana / Kana Converter API

日本語(漢字)テキストを ひらがな / カタカナ / ローマ字 に変換する小さなREST API。
エンジン = pykakasi(辞書同梱・外部データ/APIキー不要 = 純コンピュート = ToSフリー)。

## エンドポイント
- `GET /v1/furigana?text=東京都千代田区` — ひら/カナ/ローマ字 + 単語分割
- `GET /v1/convert?text=...&to=hiragana|katakana|romaji` — 1形だけ

## ローカル実行
```bash
pip install -r requirements.txt
uvicorn app:app --reload --port 8005   # http://127.0.0.1:8005/docs
```

## デプロイ / 出品
- `render.yaml`(Render free)。純コンピュートなので軽量。
- `openapi_rapidapi.json` を RapidAPI に / `DOCS_TAB.md` を Docs に / `furigana_logo.png` をロゴに。

## 注意
辞書ベースのため**人名・地名の読みは完璧ではない**(一般テキストは十分)。Docsに明記済み。
