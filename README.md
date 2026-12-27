# Smart Road Guardian · 智环卫士

If the inspection van never reached a street, can I record a zero?

I used two fictional streets to see how much that choice matters. On Cedar, the crew found 4 issues on the first visit and 2 on the second. They missed the other two visits. That puts Cedar at **3 issues per completed visit**, above Elm’s 2. Fill the two gaps with zeros and Cedar’s average drops to **1.5**, below Elm.

I led a five-person team on Smart Road Guardian. I coordinated integration testing across the vehicle’s vision system, the management portal, and the app field crews use to close work orders. This separate Python example uses synthetic data throughout.

巡检车没来，能给这条街记零吗？我把巡检覆盖率放在平均值旁边，就是想让人一眼看出，Cedar 只巡了两次，Elm 却巡满了四次。把两次漏巡都填成零，两条街的排名就反过来了。

## What a missing count means

Each street has four scheduled visits of equal length. A `0` means the crew inspected the street and found no issues. `None` means the visit was missed. For this example, I let each unknown count range from 0 to 6.

| Street | Counts in visit order | Visits completed | Observed mean | Possible mean over all four visits |
| --- | --- | ---: | ---: | ---: |
| Cedar | `(4, 2, None, None)` | 2/4 | 3.00 | 1.50–4.50 |
| Elm | `(2, 1, 3, 2)` | 4/4 | 2.00 | 2.00–2.00 |

Cedar’s two visits account for 6 issues. The missing visits could add anywhere from 0 to 12, so the four-visit mean ranges from `6 / 4` to `18 / 4`. If the crew had actually recorded `(4, 2, 0, 0)`, coverage would be 4/4 and the mean would be exactly 1.50.

## When does the ranking change?

[The comparison in Python](inspection.py) tries all 7 × 7 = 49 ordered pairs of counts for the two gaps. Elm’s four visits total 8 issues, so Cedar needs exactly 2 more to tie.

| Cedar’s mean relative to Elm’s | Counts in the two gaps | Combinations |
| --- | --- | ---: |
| Below | `(0, 0)`, `(0, 1)`, `(1, 0)` | 3/49 |
| Equal | `(0, 2)`, `(1, 1)`, `(2, 0)` | 3/49 |
| Above | Any pair with a sum of 3 or more | 43/49 |

These are counts of possible scenarios. I haven’t assigned a probability to any pair, so the table can’t tell us how likely Cedar is to rank higher.

## Reproduce the comparison

The [unit tests](test_inspection.py) cover missed visits, observed zeros, a street with no completed visits, and all 49 combinations. Both files use the Python 3.10+ standard library.

```sh
python inspection.py
python -m unittest -v test_inspection.py
```

```text
Street  Coverage  Observed mean  Full-schedule bounds
Cedar   2/4        3.00          [1.50, 4.50]
Elm     4/4        2.00          [2.00, 2.00]
Cedar vs Elm: {'below': 3, 'equal': 3, 'above': 43}
```
