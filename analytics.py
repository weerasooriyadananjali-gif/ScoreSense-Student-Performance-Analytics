"""All calculations. No screen code here, so it is easy to test."""
import pandas as pd
from sklearn.cluster import KMeans
from config import SUBJECTS, GRADES, PASS_MARK

def grade(mark):
    for letter, minimum in GRADES:
        if mark >= minimum:
            return letter
    return "F"

def analyse(df):
    """Add total, average, grade, result and rank."""
    out = df.copy()
    out["total"] = out[SUBJECTS].sum(axis=1)
    out["average"] = (out["total"] / len(SUBJECTS)).astype(float)
    passed = (out[SUBJECTS] >= PASS_MARK).all(axis=1)
    out["result"] = passed.map({True: "PASS", False: "FAIL"})
    # Failing any subject gives an overall F
    out["grade"] = [grade(a) if p else "F" for a, p in zip(out["average"], passed)]
    out["rank"] = out["average"].rank(ascending=False, method="min").astype(int)
    return out.sort_values("rank").reset_index(drop=True)

def subject_stats(df):
    marks = df[SUBJECTS]
    return pd.DataFrame({"Average": marks.mean().round(2), "Highest": marks.max(),
                         "Lowest": marks.min(), "Pass rate %": ((marks >= PASS_MARK).mean() * 100).round(1)})

def next_target(mark):
    """Return the next grade up and the marks still needed."""
    for letter, minimum in reversed(GRADES):
        if minimum > mark:
            return letter, round(minimum - mark, 2)
    return None, 0

def learning_groups(df, k=3):
    """K-Means groups students with similar mark patterns."""
    if len(df) < k or len(df[SUBJECTS].drop_duplicates()) < k:
        return None
    labels = KMeans(n_clusters=k, n_init=10, random_state=42).fit_predict(df[SUBJECTS])
    out = df.assign(group=labels)
    order = out.groupby("group")["average"].mean().sort_values(ascending=False).index
    names = {g: f"Group {i + 1}" for i, g in enumerate(order)}
    return out.assign(group=out["group"].map(names))

def progress(history):
    """Compare each student's last two terms."""
    rows = []
    for sid, group in history.groupby("id"):
        if len(group) < 2:
            continue
        old, new = group.iloc[-2], group.iloc[-1]
        before, now = old[SUBJECTS].mean(), new[SUBJECTS].mean()
        change = round(float(now - before), 2)
        status = "Improved" if change > 0 else "Dropped" if change < 0 else "Same"
        rows.append({"id": sid, "name": new["name"], "from": old["term"], "to": new["term"],
                     "previous": round(float(before), 2), "current": round(float(now), 2),
                     "change": change, "status": status})
    return pd.DataFrame(rows)
