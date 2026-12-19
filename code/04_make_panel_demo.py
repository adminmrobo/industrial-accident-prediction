"""04_make_panel_demo.py — 03번 코드 동작 확인용 가상 패널 만들기

실제 산재보험패널 연도별 파일이 없을 때, 같은 모양(이름 규칙)의 가상 파일
panel_term_{YY}_with_eco.csv 여섯 개를 만든다. 값은 모두 난수로 만든 설명용이며
연구 결과로 쓰면 안 된다.

실행:  python code/04_make_panel_demo.py data/panel_demo
"""
import os
import sys

import numpy as np
import pandas as pd

YEARS = ["13", "15", "17", "19", "21", "23"]


def make(yy, n=900, seed=0):
    rng = np.random.default_rng(seed + int(yy))
    k = 10
    X = rng.normal(size=(n, k))
    d = {"hid": np.arange(1, n + 1)}
    for j in range(k):
        d[f"h{yy}a{j + 1:03d}"] = X[:, j].round(3)
    # 경제 지표(가상): 해마다 사람 사이에 조금씩 다른 값
    d[f"eco{yy}_gdp"] = (2.5 + 0.3 * rng.normal(size=n)).round(3)
    d[f"eco{yy}_unemp"] = (3.5 + 0.2 * rng.normal(size=n)).round(3)
    noise = 0.6 + 0.05 * (int(yy) - 13) / 2  # 뒤 연도일수록 잡음이 조금 커지게
    d[f"h{yy}c001"] = 1.2 * X[:, 0] + 0.8 * X[:, 1] - 0.5 * X[:, 2] + noise * rng.normal(size=n)
    d[f"h{yy}c002"] = 0.7 * d[f"h{yy}c001"] + 0.6 * X[:, 3] ** 2 + noise * rng.normal(size=n)
    d[f"h{yy}e008"] = np.sin(X[:, 4]) + 0.4 * X[:, 5] * X[:, 6] + 0.9 * rng.normal(size=n)
    df = pd.DataFrame(d)
    for c in df.columns[1:]:  # 결측 3% 흩뿌리기
        df.loc[rng.random(n) < 0.03, c] = np.nan
    return df


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "data/panel_demo"
    os.makedirs(out, exist_ok=True)
    for yy in YEARS:
        make(yy).to_csv(os.path.join(out, f"panel_term_{yy}_with_eco.csv"), index=False)
    print(f"가상 패널 6개 → {out} (설명용, 실제 자료 아님)")
