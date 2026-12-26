# Packaging Preflight · Where did the other 25 grams go?

[Back to profile](../README.md) · [简体中文](packaging-preflight.zh-CN.md)

Sample `P03` listed a net weight of 100 g and three servings of 25 g. That adds up to 75 g. A checker can flag the 25 g gap, but those three fields alone cannot tell a reviewer which number to change.

## What the rules caught

The test read structured fields from 12 fictional oat products. Each rule checked one claim a reviewer could verify.

| Check | Planted issues | Detected |
| --- | ---: | ---: |
| Front and back product names agree | 2 | 2 |
| Serving weight times serving count equals net weight | 3 | 3 |
| A product listing nuts has a nonempty allergen notice | 2 | 2 |

The rules found all seven planted issues with zero false positives in this sample. The third rule only checks for an empty notice. Even unrelated text would pass.

## Image recognition remains untested

The experiment used no packaging images or OCR and made no regulatory assessment. The next test would pair each extracted field with its location on the artwork and score reading errors separately from calculation errors. A reviewer could then consult the original before deciding what to change.
