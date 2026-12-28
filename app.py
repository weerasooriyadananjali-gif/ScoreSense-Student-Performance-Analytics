import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import analytics as an
import database as db
from config import SUBJECTS, PASS_MARK, COLORS, TERMS

st.set_page_config(page_title="ScoreSense", page_icon="🎓", layout="wide")
st.markdown("""<style>
[data-testid="stMetric"]{background:#1B2A47;border-radius:16px;padding:16px;border-left:5px solid #2DD4A7}
</style>""", unsafe_allow_html=True)

def chart(fig):
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, width="stretch")

def table(frame):
    st.dataframe(frame, width="stretch", hide_index=True)

st.sidebar.title("🎓 ScoreSense")
st.sidebar.caption("Student performance analytics")
page = st.sidebar.radio("Go to", ["Overview", "Students", "Progress", "Student profile", "Class analytics", "Support planner"])
raw = db.load()
data = an.analyse(raw) if not raw.empty else raw
if not data.empty:
    st.sidebar.download_button("Download class report", data.to_csv(index=False), "class_report.csv")
st.image("assets/banner.svg", width="stretch")
st.title(page)

def load_demo():
    for _, r in pd.read_csv("data/sample_students.csv").iterrows():
        db.save(r["id"], r["name"], r, term=r["term"])

if page == "Students":
    add, remove, upload = st.tabs(["Add or edit", "Delete", "Import CSV"])
    with add:
        choice = st.selectbox("Record", ["New student", *raw["id"]])
        term = st.selectbox("Term", TERMS)
        past = db.history()
        old = None if choice == "New student" else raw[raw["id"] == choice].iloc[0]
        saved = past[(past["id"] == choice) & (past["term"] == term)]
        with st.form(f"form_{choice}_{term}"):
            sid = st.text_input("Student ID", "" if old is None else choice, disabled=old is not None)
            name = st.text_input("Name", "" if old is None else old["name"])
            marks = {s: st.number_input(s, 0.0, 100.0, 0.0 if saved.empty else float(saved.iloc[0][s])) for s in SUBJECTS}
            if st.form_submit_button("Save student"):
                if old is None and sid.strip().upper() in set(raw["id"]):
                    st.error("That ID already exists. Select it above to edit.")
                else:
                    try:
                        db.save(sid, name, marks, term=term)
                        st.success("Student saved.")
                        st.rerun()
                    except ValueError as error:
                        st.error(str(error))
    with remove:
        if not raw.empty:
            target = st.selectbox("Student to delete", raw["id"])
            sure = st.checkbox(f"Yes, delete {target}")
            if st.button("Delete student", disabled=not sure):
                db.delete(target)
                st.rerun()
    with upload:
        st.caption("Columns: id, name, term, " + ", ".join(SUBJECTS) + ". Matching IDs are updated.")
        file = st.file_uploader("CSV file", type="csv")
        if file and st.button("Import"):
            try:
                rows = pd.read_csv(file, dtype={"id": str}).dropna()
                for _, row in rows.iterrows():
                    db.save(row["id"], row["name"], row, term=row.get("term", "Term 1"))
                st.success(f"Imported {len(rows)} students.")
            except (KeyError, ValueError) as error:
                st.error(f"Import stopped. Check your columns and marks: {error}")
    query = st.text_input("Search by name or ID")
    if not data.empty:
        found = data["name"].str.contains(query, case=False, regex=False) | data["id"].str.contains(query, case=False, regex=False)
        table(data[found])

elif data.empty:
    st.subheader("Welcome! Let's get started 👋")
    for col, text in zip(st.columns(3), ["📝 **Add marks** in Students", "📊 **See results** in Overview", "📈 **Track growth** in Progress"]):
        col.info(text)
    st.button("✨ Load demo data", type="primary", on_click=load_demo)

elif page == "Overview":
    passed = int((data["result"] == "PASS").sum())
    cols = st.columns(5)
    values = [("Students", len(data)), ("Class average", f"{data['average'].mean():.1f}"),
              ("Pass rate", f"{passed / len(data):.0%}"), ("Passed", passed), ("Failed", len(data) - passed)]
    for col, (label, value) in zip(cols, values):
        col.metric(label, value)
    top = data.iloc[0]
    st.success(f"🏆 Top performer: {top['name']}, average {top['average']:.2f}, grade {top['grade']}")
    left, right = st.columns(2)
    with left:
        chart(px.pie(data, names="grade", color="grade", color_discrete_map=COLORS, hole=.55, title="Grades"))
    with right:
        stats = an.subject_stats(data)
        chart(px.bar(stats, y="Average", color=stats.index, range_y=[0, 100], title="Subject averages"))

elif page == "Progress":
    past = db.history()
    changes = an.progress(past)
    if changes.empty:
        st.info("Add marks for at least two terms to see progress.")
    else:
        a, b, c = st.columns(3)
        a.metric("🟢 Improved", int((changes["status"] == "Improved").sum()))
        b.metric("🔴 Dropped", int((changes["status"] == "Dropped").sum()))
        best = changes.loc[changes["change"].idxmax()]
        c.metric("🚀 Biggest change", best["name"], f"{best['change']:+.2f}")
        chart(px.bar(changes.sort_values("change"), x="change", y="name", color="status", orientation="h",
                     color_discrete_map={"Improved": "#2DD4A7", "Dropped": "#FF6B7A", "Same": "#9AA8C0"}))
        table(changes)
        sid = st.selectbox("Student journey", changes["id"], format_func=dict(zip(changes["id"], changes["name"])).get)
        chart(px.line(past[past["id"] == sid], x="term", y=SUBJECTS, markers=True, range_y=[0, 100]))

elif page == "Student profile":
    labels = dict(zip(data["id"], data["name"]))
    sid = st.selectbox("Student", data["id"], format_func=lambda i: f"{labels[i]} ({i})")
    other = st.selectbox("Compare with", [None, *[i for i in data["id"] if i != sid]],
                         format_func=lambda i: "Nobody" if i is None else f"{labels[i]} ({i})")
    fig = go.Figure()
    for chosen in filter(None, [sid, other]):
        row = data[data["id"] == chosen].iloc[0]
        st.subheader(f"{row['name']}: {row['average']:.2f}, grade {row['grade']}, {row['result']}, rank {row['rank']}")
        values = [row[s] for s in SUBJECTS]
        fig.add_trace(go.Scatterpolar(r=values + values[:1], theta=SUBJECTS + SUBJECTS[:1], fill="toself", name=row["name"]))
    fig.update_layout(polar={"radialaxis": {"range": [0, 100]}, "bgcolor": "#1B2A47"})
    chart(fig)
    row = data[data["id"] == sid].iloc[0]
    st.subheader("What if?")
    st.caption("Move the sliders to try new marks. Nothing is saved.")
    trial = {s: st.slider(s, 0.0, 100.0, float(row[s]), key=f"{sid}_{s}") for s in SUBJECTS}
    new = an.analyse(pd.DataFrame([trial])).iloc[0]
    a, b, c = st.columns(3)
    a.metric("Average", f"{new['average']:.2f}", f"{new['average'] - row['average']:+.2f}")
    b.metric("Grade", new["grade"])
    c.metric("Result", new["result"])
    report = data[data["id"] == sid].to_csv(index=False)
    st.download_button("Download student report", report, f"report_{sid.replace('/', '-')}.csv")

elif page == "Class analytics":
    st.subheader("Leaderboard")
    table(data[["rank", "id", "name", "average", "grade", "result"]])
    st.subheader("Subjects")
    stats = an.subject_stats(data)
    st.dataframe(stats, width="stretch")
    st.info(f"Strongest: {stats['Average'].idxmax()}. Weakest: {stats['Average'].idxmin()}.")
    chart(px.imshow(data.set_index(data["name"] + " (" + data["id"] + ")")[SUBJECTS], text_auto=True,
                    zmin=0, zmax=100, color_continuous_scale=["#FF6B7A", "#FFC857", "#2DD4A7"],
                    title="Mark heatmap", aspect="auto"))

else:
    st.subheader("Needs support")
    plan = [{"Student": r["name"], "Subject": s, "Mark": r[s], "Marks to pass": PASS_MARK - r[s]}
            for _, r in data.iterrows() for s in SUBJECTS if r[s] < PASS_MARK]
    table(pd.DataFrame(plan)) if plan else st.success("Nobody has failed a subject.")
    st.subheader("Close to the next grade (5 marks or less)")
    near = []
    for _, r in data[data["result"] == "PASS"].iterrows():
        letter, gap = an.next_target(r["average"])
        if letter and gap <= 5:
            near.append({"Student": r["name"], "Next grade": letter, "Average marks needed": gap})
    table(pd.DataFrame(near)) if near else st.write("No students are within 5 marks.")
    st.subheader("Learning groups (machine learning)")
    groups = an.learning_groups(data)
    if groups is None:
        st.info("Add at least 3 students with different marks.")
    else:
        chart(px.scatter_3d(groups, x=SUBJECTS[0], y=SUBJECTS[1], z=SUBJECTS[2], color="group", hover_name="name"))
        st.dataframe(groups.groupby("group")[SUBJECTS].mean().round(1), width="stretch")
        st.caption("K-Means groups similar mark patterns. It does not predict future results.")
