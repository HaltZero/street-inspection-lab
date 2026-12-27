# Smart Road Guardian · 智环卫士 — `street-inspection-lab`

> **Boundary Notice / 数据边界声明**：本仓库中的 `inspection.py`、`test_inspection.py` 与下列结果表**仅为独立合成示例（synthetic example only）**，用于说明“漏巡（`None`）”与“零观测（`0`）”对均值边界及街道排名的影响。**不包含**任何真实街景数据、未公开实验指标、论文细节或私有业务源码。

---

## Project Context · 项目背景

**English**  
*Smart Road Guardian (智环卫士)* is a street-inspection workflow spanning vehicle-mounted vision capture, a management backend/portal, and a worker-side mobile/client interface for closed-loop work orders. I **led a 5-person team**, coordinating end-to-end integration across vehicle-mounted vision, the management side, and the worker-side client.

**中文**  
**智环卫士**是一个面向道路环卫巡检的协同系统，覆盖车载视觉采集、管理端与工人端工单闭环。本人**带 5 人团队**，负责协调**车载视觉、管理端与工人端**之间的联调与集成。

---

## Case Study: Missed Visits vs. Zero Observations · 漏巡与零观测的排名敏感性

### Why it matters

In scheduled street inspections, a **missed visit (`None`)** means no observation was recorded, whereas an **observed zero (`0`)** means the street was inspected and zero defects/events were found. Treating `None` and `0` interchangeably — or ranking streets solely by their **observed mean** — can hide uncertainty and even invert a ranking.

在按计划巡检的场景中：
- **漏巡（`None`）**：该次未采集到有效观测，真实数量未知（在合成上界假设下取 `[0, cap]`）。
- **零观测（`0`）**：实际完成巡检，且确认该次计数为 `0`。

若只按“已观测均值”排序，或将漏巡直接当作 `0`，会掩盖覆盖率差异带来的不确定性，甚至导致两条街道的相对排名反转。

### Synthetic Setup (`inspection.py`)

- Four equal-length scheduled visits per street (`scheduled = 4`), count cap per visit `CAP = 6`.
- `Cedar = (4, 2, None, None)` — 2 observed visits, 2 missed visits.
- `Elm   = (2, 1, 3, 2)` — 4 observed visits, 0 missed visits.

### Exact Result Table (`python inspection.py`)

| Street | Visits (Synthetic) | Coverage | Observed Mean | Full-Schedule Bounds (`cap=6`) |
| --- | --- | :---: | :---: | :---: |
| `Cedar` | `(4, 2, None, None)` | `2/4` | `3.00` | `[1.50, 4.50]` |
| `Elm` | `(2, 1, 3, 2)` | `4/4` | `2.00` | `[2.00, 2.00]` |

Enumerating all `(6 + 1)^2 = 49` integer assignments for Cedar's two missed slots (scenario counts, **not** probabilities):

| Comparison (`Cedar` vs. `Elm`) | Scenario Count | Share of Scenarios | Interpretation |
| --- | :---: | :---: | --- |
| `below` (`Cedar < Elm`) | `3` | `3/49` | e.g., `(0, 0)`, `(0, 1)`, `(1, 0)` — ranking **reverses** |
| `equal` (`Cedar == Elm`) | `3` | `3/49` | e.g., `(0, 2)`, `(1, 1)`, `(2, 0)` — tied |
| `above` (`Cedar > Elm`) | `43` | `43/49` | Cedar remains higher than Elm |

> Compare this with observed zeros `(4, 2, 0, 0)`: coverage becomes `4/4`, the mean drops sharply to `1.50`, and the full-schedule bounds collapse to `[1.50, 1.50]` — strictly **below** Elm (`2.00`).

---

## Run & Verify · 运行与测试

Requires Python 3.10+ (standard library only, zero external dependencies).

```sh
python inspection.py
python -m unittest -v test_inspection.py
```

Expected output from `python inspection.py`:

```text
Street  Coverage  Observed mean  Full-schedule bounds
Cedar   2/4        3.00          [1.50, 4.50]
Elm     4/4        2.00          [2.00, 2.00]
Cedar vs Elm: {'below': 3, 'equal': 3, 'above': 43}
```

## Public Scope · 公开范围说明

- Included: standalone synthetic sensitivity script (`inspection.py`), standard-library unit tests (`test_inspection.py`), and bilingual documentation.
- Excluded: production/private source code, teacher/advisor code, real inspection imagery or records, paper drafts, and unpublished benchmark metrics.
