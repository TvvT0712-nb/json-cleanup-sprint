import json, subprocess, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from main import PROGRAM

def run_js(payload):
    r = subprocess.run(["node", "-e", PROGRAM], input=json.dumps(payload),
                       capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    assert r.stderr == ""
    return json.loads(r.stdout)

def test_gate():
    assert 1 <= len(PROGRAM) <= 1000, len(PROGRAM)
    assert PROGRAM.strip()

def test_empty():
    assert run_js([]) == []

def test_first_wins_fields_preserved():
    data = [{"id": 2, "v": "first", "nested": {"a": [1, None, True]}},
            {"id": 2, "v": "later-different"},
            {"id": 1, "v": "one", "extra": 3.5}]
    assert run_js(data) == [data[2], data[0]]

def test_negative_and_extreme_safe_ids_numeric():
    M = 9007199254740991
    data = [{"id": M}, {"id": -M}, {"id": 0}, {"id": -1}, {"id": 10}, {"id": 2},
            {"id": M - 1}, {"id": -M + 1}]
    out = run_js(data)
    assert [r["id"] for r in out] == [-M, -M + 1, -1, 0, 2, 10, M - 1, M]

def test_large_no_quadratic_blowup():
    data = [{"id": i % 5000, "v": i} for i in range(60000)]
    out = run_js(data)
    assert len(out) == 5000
    assert out[0] == {"id": 0, "v": 0} and out[-1] == {"id": 4999, "v": 4999}

def test_main_writes_entry():
    import os, tempfile
    with tempfile.TemporaryDirectory() as d:
        out = pathlib.Path(d) / "entry.txt"
        env = {**os.environ, "ENTRY_OUT": str(out)}
        r = subprocess.run([sys.executable, str(ROOT / "main.py")], env=env,
                           capture_output=True, text=True, timeout=30, cwd=ROOT)
        assert r.returncode == 0, r.stderr
        assert out.read_text() == PROGRAM
