"""Tests for the JSON Cleanup Sprint entry.

main.py writes the Node.js program text to /output/entry.txt; these tests
extract that text, run it under Node, and check exact stdout bytes.
"""
import importlib.util
import json
import pathlib
import subprocess
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_entry_text():
    spec = importlib.util.spec_from_file_location("entry_main", ROOT / "main.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.ENTRY_TEXT


def run_js(stdin_text):
    with tempfile.TemporaryDirectory() as tmp:
        prog = pathlib.Path(tmp) / "solution.js"
        prog.write_text(load_entry_text(), encoding="utf-8")
        proc = subprocess.run(
            ["node", str(prog)],
            input=stdin_text.encode("utf-8"),
            capture_output=True,
            timeout=30,
        )
    assert proc.returncode == 0, proc.stderr.decode("utf-8", "replace")
    assert proc.stderr == b"", proc.stderr
    return proc.stdout


def check(stdin_text, expected_stdout):
    got = run_js(stdin_text)
    assert got == expected_stdout.encode("utf-8"), (got, expected_stdout)


def test_gate_shape():
    text = load_entry_text()
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    text.encode("utf-8")  # UTF-8 encodable


def test_empty_array():
    check("[]", "[]")
    check("  [ ]\n", "[]")


def test_first_record_wins_duplicates_dropped():
    check(
        '[{"id":2,"v":"first"},{"id":1,"v":"a"},{"id":2,"v":"later"}]',
        '[{"id":1,"v":"a"},{"id":2,"v":"first"}]',
    )


def test_negative_ids_sort_numerically():
    check(
        '[{"id":10},{"id":-2},{"id":0},{"id":-10},{"id":2}]',
        '[{"id":-10},{"id":-2},{"id":0},{"id":2},{"id":10}]',
    )


def test_large_safe_integer_ids():
    big = 9007199254740991
    check(
        json.dumps([{"id": big}, {"id": -big}, {"id": big - 1}, {"id": 0}]),
        json.dumps([{"id": -big}, {"id": 0}, {"id": big - 1}, {"id": big}],
                   separators=(",", ":")),
    )


def test_every_field_preserved():
    check(
        '[{"id":1,"name":"héllo 🌍","nested":{"a":[1,2.5,null,true]},"n":-0.5}]',
        '[{"id":1,"name":"héllo 🌍","nested":{"a":[1,2.5,null,true]},"n":-0.5}]',
    )


def test_already_sorted_and_single():
    check('[{"id":7,"x":1}]', '[{"id":7,"x":1}]')
    check('[{"id":-1},{"id":3},{"id":3,"x":"dup"}]', '[{"id":-1},{"id":3}]')


def test_large_input_performance():
    records = [{"id": i % 50000, "v": i} for i in range(200000, 0, -1)]
    start = time.time()
    out = run_js(json.dumps(records))
    elapsed = time.time() - start
    parsed = json.loads(out)
    assert [r["id"] for r in parsed] == list(range(50000))
    # first occurrence in input order wins: id k first seen at i = k + 150000
    # (or k itself when k > 0 handled by the modulo walk); verify one:
    assert parsed[1]["v"] == 150001
    assert elapsed < 10, elapsed


if __name__ == "__main__":
    for name, fn in sorted(list(globals().items())):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
    print("all tests passed")
