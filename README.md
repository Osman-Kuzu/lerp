# lerp

Linear interpolation that stays on the segment. `t` outside `[0, 1]` is an error, not an extrapolation.

```python
import lerp

lerp.lerp(0.0, 10.0, 0.25)  # 2.5
lerp.lerp(0.0, 10.0, 1.0)   # 10.0
lerp.lerp(2.0, 5.0, 0.0)    # 2.0
```

`python lerp.py` prints:

```
2.5
10.0
```

## What it does

`a + (b - a) * t`. The endpoints are exact: `t=0` returns `a`, `t=1` returns `b`. `t=1.2` raises `ValueError`.

## Run the tests

```
python -m unittest test_lerp.py
```

## Limits

Scalars only. No smoothstep, no vector lerp. Both are unchecked in `ROADMAP.md`. Standard library only.

MIT.
## Arguments

```
python lerp.py 0 10 0.25
```

```
2.5
```

No arguments still prints both examples above.

`smoothstep(a, b, t)` uses `t^2 * (3 - 2t)` inside the same `[0, 1]` check. The midpoint stays the midpoint: `smoothstep(0, 10, 0.5)` is `5.0`.
