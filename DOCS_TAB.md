# Docs タブに貼る内容(英語・Markdown)— Japanese Furigana / Kana Converter API

RapidAPIの **Docs**(About)タブに、下の `---` 内の英語Markdownをそのまま貼ってください。
ロゴは `furigana_logo.png`(500x500)を General の Upload Logo に。

---

# Japanese Furigana / Kana Converter — Documentation

Convert Japanese **kanji text to hiragana, katakana and romaji** in a single call, with a per-word breakdown. The classic use case: **auto-filling the reading (furigana) field** of a name/address form. No external data — pure conversion.

## Authentication
You don't manage any keys yourself. **Subscribe to a plan** (BASIC is free) and use the auto-generated snippets on the **Endpoints** tab — RapidAPI injects your `X-RapidAPI-Key` / `X-RapidAPI-Host` headers automatically.

---

## GET /v1/furigana
Convert text to all three reading forms, plus per-word segments.

| Param | Required | Example |
|---|---|---|
| `text` | **yes** | `東京都千代田区` |

**Example:** `GET /v1/furigana?text=山田太郎`
```json
{
  "text": "山田太郎",
  "hiragana": "やまだたろう",
  "katakana": "ヤマダタロウ",
  "romaji": "yamada tarou",
  "words": [
    { "orig": "山田", "hiragana": "やまだ", "katakana": "ヤマダ", "romaji": "yamada" },
    { "orig": "太郎", "hiragana": "たろう", "katakana": "タロウ", "romaji": "tarou" }
  ]
}
```

## GET /v1/convert
Return just one form.

| Param | Required | Notes |
|---|---|---|
| `text` | **yes** | the Japanese text |
| `to` | no | `hiragana` (default), `katakana`, or `romaji` |

**Example:** `GET /v1/convert?text=日本語&to=katakana` → `{ "text": "日本語", "to": "katakana", "result": "ニホンゴ" }`

---

## Notes & accuracy
- Romaji uses **Hepburn** style.
- Readings come from a **dictionary-based** engine (pykakasi). For **personal/place names**, a kanji can have several valid readings, so the result is a best-effort guess, not guaranteed. For general text it is reliable.
- Max input length: 2000 characters.

## About
Engine: the open-source `pykakasi` library. Independent service.
