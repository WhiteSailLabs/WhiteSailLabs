# Local Asset Navigator · When search finds its own test script

[Back to profile](../README.md) · [简体中文](local-asset-navigator.zh-CN.md)

Searching for `自动对账` (“automatic reconciliation”) ranked `run.py` first. The test script contained the exact query. Excluding the experiment directory left the same search with no result.

## Fixed queries, changing documents

The index covered historical snapshots of this public repository. Ten queries targeted the English and Chinese profiles and four case studies in both languages. Appending `项目` (“project”) to each query produced ten more. A hit required the intended file to rank first.

| Snapshot | Index and ranking | First-result hits |
| --- | --- | ---: |
| `5dab502` | Count terms, weight path matches and include experiment files | 7/20 |
| `a79e61e` | Exclude experiments and give titles more weight | 8/20 |
| `3de2781` | Keep the ranking code and revise the documents | 9/20 |

The last two runs used identical search code. After the text changed, `manual retriever 项目` returned the intended English case study ahead of the Chinese profile. These scores alone cannot isolate the effect of ranking.

## A cleaner comparison

Freeze the document snapshot and test index exclusions and title weights separately. Count wrong files and empty results separately, too. The first points to distracting matches. The second may call for synonyms that reflect how people describe the file.
