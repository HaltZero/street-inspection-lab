# Smart Road Guardian · 智环卫士

Smart Road Guardian connects a wheeled inspection prototype, a cloud dispatch dashboard, and a mobile app for field crews. The prototype detects litter on the road and marks its location on a shared map.

智环卫士用于道路垃圾巡检。轮式样机识别路面垃圾并记录位置，调度员在地图上查看事件，参考车辆状态和距离选择车辆派工。现场人员通过手机接单，处理后提交说明和照片，管理端同步显示回执。

<p align="center">
  <img src="assets/prototype.jpg" width="320" alt="Smart Road Guardian prototype with a raised camera assembly, metal chassis and red wheels"><br>
  <em>Smart Road Guardian wheeled prototype for road litter inspection.</em>
</p>

## From detection to completion

1. **Inspection.** The prototype processes camera images on board and attaches a location to each litter report.
2. **Dispatch.** The dashboard shows reports and tasks on a map. It recommends a vehicle based on its current status and distance from the report. The dispatcher assigns the work order.
3. **Field work.** A crew member accepts the order on a phone, handles the task, and sends back notes and site photos. The dispatcher can review the update in the dashboard.

**Role** · Project lead. Coordinated project planning, task assignments, and team communication.

## Technical example

<details>
<summary>Inspection coverage and street rankings with synthetic data</summary>

This independent [Python example](inspection.py) uses two fictional streets. It contains no field records or private system code.

Each street has four scheduled visits of equal length. A zero means the inspection took place and found no issues. `None` marks a missed visit. Each missing count can be an integer from 0 to 6.

| Street | Counts in visit order | Visits completed | Observed mean | Possible mean over all four visits |
| --- | --- | ---: | ---: | ---: |
| Cedar | `(4, 2, None, None)` | 2/4 | 3.00 | 1.50–4.50 |
| Elm | `(2, 1, 3, 2)` | 4/4 | 2.00 | 2.00–2.00 |

Cedar’s two completed visits average 3 issues, compared with Elm’s 2. Replacing both missing counts with zeros lowers Cedar’s mean to 1.5 and reverses the ranking. Two actual zero counts would give Cedar full coverage and a fixed mean of 1.5.

The two missing visits allow 7 × 7 = 49 ordered pairs. Cedar has 6 recorded issues and Elm has 8, so a total of 2 more would put them level.

| Cedar’s mean relative to Elm’s | Counts in the two gaps | Combinations |
| --- | --- | ---: |
| Below | `(0, 0)`, `(0, 1)`, `(1, 0)` | 3/49 |
| Equal | `(0, 2)`, `(1, 1)`, `(2, 0)` | 3/49 |
| Above | Any pair with a sum of 3 or more | 43/49 |

The fractions count scenarios. The example assigns no probabilities to the pairs.

The [tests](test_inspection.py) cover the bounds, zero counts, missed visits, and all 49 combinations. Both files use the Python 3.10+ standard library.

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

</details>
