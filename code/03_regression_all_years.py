"""03_regression_all_years.py — 분석 방법론 재현 코드 (재활 서비스 예측 연구실, methodology.html)

산재보험패널 연도별 분석 파일 panel_term_{YY}_with_eco (YY = 13, 15, 17, 19, 21, 23)에서
타깃 세 개(hc001, hc002, he008 → 연도별 실제 이름 h{YY}c001 등)를 회귀 모델 여섯 개로 예측하고,
연도별 성능(MSE·RMSE·MAE·Adjusted R²)과 연도 간 추이를 한 번에 정리한다.
사용자 입력 없이 여섯 개 연도를 모두 돈다.

실행 예
  python code/03_regression_all_years.py --data-dir data/panel --out out/regression
  python code/03_regression_all_years.py --data-dir data/panel --strict-year --exclude-other-targets  (민감도 분석)

데이터 파일
  --data-dir 폴더 안의 panel_term_{YY}_with_eco.csv (.parquet, .pkl 도 읽음).
  주피터에서 데이터프레임을 이미 전역 변수로 올려 두었다면 run_all(frames=globals()) 로 부를 수 있다.
  원 자료: 근로복지공단 산재보험패널조사(https://www.pswci.or.kr). 공공 개방데이터 — 비상업적 이용, 출처 표시.
  변수 의미는 산재보험패널 코드북으로 확인한다 (이 저장소에는 연도별 패널 파일이 들어 있지 않다).

기본값은 원 분석 코드와 같은 규칙으로 돌아간다 (결과를 그대로 재현하기 위함).
  --strict-year           : 연도 변수 고르기를 "이름 안에 연도 숫자가 있으면" 대신 "h13… 처럼 접두 뒤에 연도"로 엄격하게
  --exclude-other-targets : 같은 연도의 다른 타깃 두 개를 입력 변수에서 뺀다
그림 제목·축·범례는 영어, 화면 출력과 주석은 한국어.
"""
import argparse
import os
import re
import warnings
from datetime import datetime

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import ElasticNet, Lasso, LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore")

YEARS = ["13", "15", "17", "19", "21", "23"]
BASE_TARGETS = ["hc001", "hc002", "he008"]
LINEAR = ["Linear Regression", "Ridge Regression", "Lasso Regression", "ElasticNet"]
METRICS = ["MSE", "RMSE", "MAE", "Adjusted R²"]
SEED = 42


def make_models():
    """원 코드와 같은 모델 여섯 개와 같은 하이퍼파라미터"""
    return {
        "Linear Regression": LinearRegression(),
        "Ridge Regression": Ridge(alpha=1.0),
        "Lasso Regression": Lasso(alpha=0.1),
        "ElasticNet": ElasticNet(alpha=0.1, l1_ratio=0.5),
        "Random Forest": RandomForestRegressor(n_estimators=100, random_state=SEED),
        "Gradient Boosting": GradientBoostingRegressor(n_estimators=100, random_state=SEED),
    }


def year_name(base, yy):
    """'hc001', '13' → 'h13c001' (첫 글자 뒤에 연도를 끼운다)"""
    return base if base == "hid" else f"{base[0]}{yy}{base[1:]}"


def pick_year_columns(df, target, yy, strict=False, drop=()):
    """그 해의 입력 변수 고르기. 기본은 원 코드 규칙(이름 안에 연도 숫자가 있으면)."""
    if strict:
        pat = re.compile(rf"^[A-Za-z]+{yy}[A-Za-z_]")
        cols = [c for c in df.columns if pat.match(str(c))]
    else:
        cols = [c for c in df.columns if yy in str(c)]
    return [c for c in cols if c != target and c != "hid" and c not in drop]


def preprocess(df, target, yy, strict=False, drop=()):
    """결측 행 제거 → X·y 분리 → 숫자형만 → 8:2 나누기 → 표준화(학습용 기준). 단계별 개수도 돌려준다."""
    cols = pick_year_columns(df, target, yy, strict, drop)
    sub = df[[target] + cols + (["hid"] if "hid" in df.columns else [])]
    log = {"rows_raw": len(df), "cols_selected": len(cols)}
    clean = sub.dropna()
    log["rows_after_dropna"] = len(clean)
    y = clean[target]
    X = clean.drop(columns=[target] + (["hid"] if "hid" in clean.columns else []))
    for c in X.columns:
        if X[c].dtype == "object":
            X[c] = pd.to_numeric(X[c], errors="coerce")
    X = X[X.select_dtypes(include=["float64", "int64"]).columns]
    log["features_numeric"] = X.shape[1]
    if len(X) < 10 or X.shape[1] == 0:
        raise ValueError(f"표본 {len(X)}행, 변수 {X.shape[1]}개 — 모델링 불가")
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=SEED)
    sc = StandardScaler().fit(X_tr)
    log.update(n_train=len(X_tr), n_test=len(X_te), y_mean=float(y.mean()), y_std=float(y.std()))
    return X_tr, X_te, sc.transform(X_tr), sc.transform(X_te), y_tr, y_te, list(X.columns), log


def evaluate(model, Xtr, Xte, ytr, yte):
    model.fit(Xtr, ytr)
    pred = model.predict(Xte)
    mse = mean_squared_error(yte, pred)
    r2 = r2_score(yte, pred)
    n, p = len(yte), Xte.shape[1]
    adj = 1 - (1 - r2) * (n - 1) / (n - p - 1) if n - p - 1 > 0 else np.nan  # 원 코드: 테스트 표본 기준
    return dict(MSE=mse, RMSE=np.sqrt(mse), MAE=mean_absolute_error(yte, pred), **{"R²": r2, "Adjusted R²": adj})


def run_target(df, target, yy, base, args, coef_rows, imp_rows):
    drop = [year_name(b, yy) for b in BASE_TARGETS if b != base] if args.exclude_other_targets else ()
    Xtr, Xte, Xtr_s, Xte_s, ytr, yte, feats, log = preprocess(df, target, yy, args.strict_year, drop)
    rows = []
    for name, m in make_models().items():
        try:
            lin = name in LINEAR
            res = evaluate(m, Xtr_s if lin else Xtr, Xte_s if lin else Xte, ytr, yte)
        except Exception as e:  # 한 모델이 실패해도 나머지는 계속
            print(f"    {name} 실패: {e}")
            continue
        rows.append(dict(Model=name, **res))
        # 추정식 기록: 선형 계열은 표준화 계수, 나무 계열은 중요도
        if lin:
            coef_rows.append(dict(Year=f"20{yy}", Target=base, Model=name, Term="(Intercept)", Value=float(m.intercept_)))
            for f, b in zip(feats, m.coef_):
                coef_rows.append(dict(Year=f"20{yy}", Target=base, Model=name, Term=f, Value=float(b)))
        else:
            for f, v in zip(feats, m.feature_importances_):
                imp_rows.append(dict(Year=f"20{yy}", Target=base, Model=name, Feature=f, Importance=float(v)))
    out = pd.DataFrame(rows)
    out["Target"], out["Year"] = base, f"20{yy}"
    log.update(Year=f"20{yy}", Target=base, target_var=target)
    return out, log


def save(fig, path):
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)


def plot_year(res, yy, out):
    fig, axes = plt.subplots(2, 2, figsize=(16, 11))
    for ax, m in zip(axes.ravel(), METRICS):
        sns.barplot(x="Model", y=m, hue="Target", data=res, ax=ax)
        ax.set_title(f"{m} Comparison Across Targets (20{yy})")
        ax.tick_params(axis="x", rotation=35)
    fig.suptitle(f"Generated on: {datetime.now():%Y-%m-%d %H:%M:%S}", fontsize=9, y=0.005)
    save(fig, os.path.join(out, f"combined_model_performance_20{yy}.png"))


def plot_trends(full, out):
    for t in full["Target"].unique():
        d = full[full["Target"] == t]
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        for ax, m in zip(axes.ravel(), METRICS):
            for name in d["Model"].unique():
                s = d[d["Model"] == name].sort_values("Year")
                ax.plot(s["Year"], s[m], marker="o", label=name)
            ax.set_title(f"{m} Over Time for {t}")
            ax.set_xlabel("Year"); ax.set_ylabel(m); ax.grid(True, ls="--", alpha=.6)
        axes[0, 0].legend(fontsize=8)
        fig.suptitle(f"Performance Trend for Target Variable: {t}", fontsize=13)
        save(fig, os.path.join(out, f"trend_analysis_{t}.png"))


def plot_summary(full, best, out):
    fig, axes = plt.subplots(2, 2, figsize=(18, 12))
    sns.barplot(x="Model", y="Adjusted R²", hue="Target",
                data=full.groupby(["Model", "Target"], as_index=False)["Adjusted R²"].mean(), ax=axes[0, 0])
    axes[0, 0].set_title("Average Adjusted R² by Model and Target"); axes[0, 0].tick_params(axis="x", rotation=35)
    sns.barplot(x="Year", y="Adjusted R²", hue="Target",
                data=full.groupby(["Year", "Target"], as_index=False)["Adjusted R²"].mean(), ax=axes[0, 1])
    axes[0, 1].set_title("Average Adjusted R² by Year and Target")
    sns.heatmap(full.pivot_table(values="Adjusted R²", index="Model", columns="Target", aggfunc="mean"),
                annot=True, fmt=".3f", cmap="viridis", ax=axes[1, 0])
    axes[1, 0].set_title("Model vs Target Performance (Avg Adjusted R²)")
    sns.heatmap(full.pivot_table(values="Adjusted R²", index="Year", columns="Target", aggfunc="mean"),
                annot=True, fmt=".3f", cmap="viridis", ax=axes[1, 1])
    axes[1, 1].set_title("Year vs Target Performance (Avg Adjusted R²)")
    save(fig, os.path.join(out, "comprehensive_analysis_summary.png"))


def plot_target_year(res, base, yy, out):
    """원 코드: 타깃 하나 · 연도 하나의 모델 비교 그림"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    for ax, m in zip(axes.ravel(), METRICS):
        sns.barplot(x="Model", y=m, data=res, ax=ax)
        ax.set_title(f"{m} Comparison for {base} (20{yy})")
        ax.tick_params(axis="x", rotation=35)
    fig.suptitle(f"Generated on: {datetime.now():%Y-%m-%d %H:%M:%S}", fontsize=9, y=0.005)
    save(fig, os.path.join(out, f"model_performance_{base}_20{yy}.png"))


def plot_model_trends(full, out):
    """원 코드: 모델 하나의 타깃별 연도 추이"""
    for name in full["Model"].unique():
        d = full[full["Model"] == name]
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        for ax, m in zip(axes.ravel(), METRICS):
            for t in d["Target"].unique():
                s = d[d["Target"] == t].sort_values("Year")
                ax.plot(s["Year"], s[m], marker="o", label=t)
            ax.set_title(f"{m} Over Time for {name}")
            ax.set_xlabel("Year"); ax.set_ylabel(m); ax.grid(True, ls="--", alpha=.6)
        axes[0, 0].legend(fontsize=8)
        fig.suptitle(f"Performance Trend for Model: {name}", fontsize=13)
        save(fig, os.path.join(out, f"trend_analysis_{name.replace(' ', '_')}.png"))


def plot_best_heatmap(best, out):
    """원 코드: 연도 · 타깃별 최고 모델과 그 Adjusted R²"""
    piv = best.pivot(index="Year", columns="Target", values="Adjusted R²")
    lab = best.pivot(index="Year", columns="Target", values="Model").reindex_like(piv)
    codes = {m: i for i, m in enumerate(sorted(best["Model"].unique()))}
    fig, axes = plt.subplots(1, 2, figsize=(14, 7))
    sns.heatmap(lab.replace(codes).astype(float), annot=lab.values, fmt="", cmap="tab10", cbar=False,
                ax=axes[0], annot_kws={"fontsize": 8})
    axes[0].set_title("Best Models by Year and Target")
    sns.heatmap(piv, annot=True, fmt=".3f", cmap="viridis", ax=axes[1])
    axes[1].set_title("Adjusted R² Values by Year and Target")
    save(fig, os.path.join(out, "Year-Target_Best_Models.png"))


def load_frames(data_dir):
    frames = {}
    for yy in YEARS:
        stem = os.path.join(data_dir, f"panel_term_{yy}_with_eco")
        for ext, reader in ((".csv", pd.read_csv), (".parquet", pd.read_parquet), (".pkl", pd.read_pickle)):
            if os.path.exists(stem + ext):
                frames[f"panel_term_{yy}_with_eco"] = reader(stem + ext)
                break
    return frames


def run_all(frames, args):
    os.makedirs(args.out, exist_ok=True)
    print("모든 연도(2013, 2015, 2017, 2019, 2021, 2023) 분석을 시작합니다.")
    results, logs, coef_rows, imp_rows = [], [], [], []
    for yy in YEARS:
        key = f"panel_term_{yy}_with_eco"
        print(f"\n{'#' * 60}\n# 20{yy}")
        if key not in frames:
            print(f"  {key} 없음 — 건너뜀")
            continue
        df = frames[key]
        year_res = []
        for base in BASE_TARGETS:
            target = year_name(base, yy)
            if target not in df.columns:
                print(f"  {target} 없음 — 건너뜀")
                continue
            try:
                r, log = run_target(df, target, yy, base, args, coef_rows, imp_rows)
            except Exception as e:
                print(f"  {target} 전처리 실패: {e}")
                continue
            logs.append(log)
            year_res.append(r)
            plot_target_year(r, base, yy, args.out)
            top = r.sort_values("Adjusted R²", ascending=False).iloc[0]
            print(f"  {base}({target}) 표본 {log['rows_after_dropna']:,}행·변수 {log['features_numeric']}개"
                  f" → 최고 {top.Model} (Adj R² {top['Adjusted R²']:.4f})")
        if year_res:
            yr = pd.concat(year_res, ignore_index=True)
            plot_year(yr, yy, args.out)
            results.append(yr)
    if not results:
        print("\n분석할 데이터가 없습니다. --data-dir 를 확인하세요.")
        return None
    full = pd.concat(results, ignore_index=True)
    best = full.loc[full.groupby(["Year", "Target"])["Adjusted R²"].idxmax()].reset_index(drop=True)

    # 일관성: 연도별 Adjusted R²의 변동계수(CV = 표준편차 ÷ 평균), 3개 연도 이상일 때
    cons = (full.groupby(["Target", "Model"])["Adjusted R²"]
            .agg(n="count", mean="mean", std=lambda s: s.std(ddof=0)).reset_index())
    cons["CV"] = np.where(cons["mean"] > 0, cons["std"] / cons["mean"], np.inf)
    cons["consistent(CV<0.2, n>=3)"] = (cons["CV"] < 0.2) & (cons["n"] >= 3)

    # 첫해 → 마지막 해 Adjusted R² 변화 (원 코드의 '시간에 따른 성능 추이')
    tr = []
    for (t, name), g in full.groupby(["Target", "Model"]):
        g = g.sort_values("Year")
        if len(g) >= 2:
            a, b = g["Adjusted R²"].iloc[0], g["Adjusted R²"].iloc[-1]
            tr.append(dict(Target=t, Model=name, first_year=g["Year"].iloc[0], last_year=g["Year"].iloc[-1],
                           first_adj_r2=a, last_adj_r2=b, change=b - a,
                           change_pct=(b - a) / a * 100 if a != 0 else np.inf))
    trend = pd.DataFrame(tr)
    trend.to_csv(os.path.join(args.out, "trend_change.csv"), index=False, encoding="utf-8-sig")

    full.to_csv(os.path.join(args.out, "all_years_model_performance.csv"), index=False, encoding="utf-8-sig")
    best.to_csv(os.path.join(args.out, "best_model_by_year_target.csv"), index=False, encoding="utf-8-sig")
    cons.to_csv(os.path.join(args.out, "model_consistency.csv"), index=False, encoding="utf-8-sig")
    pd.DataFrame(logs).to_csv(os.path.join(args.out, "preprocessing_log.csv"), index=False, encoding="utf-8-sig")
    pd.DataFrame(coef_rows).to_csv(os.path.join(args.out, "linear_coefficients.csv"), index=False, encoding="utf-8-sig")
    pd.DataFrame(imp_rows).to_csv(os.path.join(args.out, "tree_importances.csv"), index=False, encoding="utf-8-sig")
    plot_trends(full, args.out)
    plot_model_trends(full, args.out)
    plot_best_heatmap(best, args.out)
    plot_summary(full, best, args.out)

    print("\n" + "=" * 60 + "\n연도·타깃별 최고 모델")
    print(best[["Year", "Target", "Model", "Adjusted R²", "RMSE"]].to_string(index=False))
    print("\n최종 권장사항")
    for t in BASE_TARGETS:
        rb = best[(best["Target"] == t)].sort_values("Year")
        if rb.empty:
            continue
        r = rb.iloc[-1]
        print(f"  {t} → 추천: {r.Model} ({r.Year} 데이터 기준, Adjusted R²: {r['Adjusted R²']:.4f})")
        g = cons[(cons["Target"] == t) & cons["consistent(CV<0.2, n>=3)"]]
        if not g.empty:
            c = g.sort_values("mean", ascending=False).iloc[0]
            print(f"     Most consistent model: {c.Model} (Avg Adjusted R²: {c['mean']:.4f}, CV: {c.CV:.2f})")
    print(f"\n결과 폴더: {os.path.abspath(args.out)}")
    return full


def parse(argv=None):
    p = argparse.ArgumentParser(description="산재보험패널 연도별 회귀 모델 비교 (2013~2023)")
    p.add_argument("--data-dir", default="data/panel")
    p.add_argument("--out", default="out/regression")
    p.add_argument("--strict-year", action="store_true", help="연도 변수 고르기를 엄격하게 (민감도 분석)")
    p.add_argument("--exclude-other-targets", action="store_true", help="같은 해 다른 타깃을 입력에서 뺀다")
    return p.parse_args(argv)


if __name__ == "__main__":
    a = parse()
    run_all(load_frames(a.data_dir), a)
