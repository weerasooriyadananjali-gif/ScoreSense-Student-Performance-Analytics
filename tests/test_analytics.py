import pandas as pd
import analytics as an
import database as db

def test_grade_boundaries():
    assert [an.grade(m) for m in (75, 74.9, 65, 50, 35, 34.9)] == ["A", "B", "B", "C", "S", "F"]

def test_one_failed_subject_fails():
    row = an.analyse(pd.DataFrame([{"Mathematics": 80, "Statistics": 30, "Programming": 75}])).iloc[0]
    assert (row["result"], row["grade"], round(row["average"], 2)) == ("FAIL", "F", 61.67)

def test_save_update_delete(tmp_path):
    path = tmp_path / "t.db"
    marks = {"Mathematics": 50, "Statistics": 60, "Programming": 70}
    db.save("s1", "Asha", marks, path)
    db.save("S1", "Asha P", marks, path)
    assert list(db.load(path)["name"]) == ["Asha P"]
    db.delete("S1", path)
    assert db.load(path).empty

def test_progress(tmp_path):
    path = tmp_path / "p.db"
    for term, maths in (("Term 1", 65), ("Term 2", 80)):
        db.save("S1", "Asha", {"Mathematics": maths, "Statistics": 60, "Programming": 60}, path, term)
    row = an.progress(db.history(path)).iloc[0]
    assert (row["change"], row["status"]) == (5.0, "Improved")
