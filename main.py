import base64
import hashlib
import hmac
import importlib
import json
import sys
from pathlib import Path
import re

from tests.spec import EXERCISES, CHECKINS, ASSIGNMENT_ID
from tests.secret_salt import SECRET_SALT

ROOT = Path(__file__).parent.resolve()
STUDENT_JSON = ROOT / "student.json"  # Optional (not used in this pack, but supported)


def load_student():
    try:
        raw = STUDENT_JSON.read_text(encoding="utf-8")
        data = json.loads(raw)
        name = (data.get("name") or "").strip()
        email = (data.get("email") or "").strip()
        sid = (data.get("id") or "").strip()
        return {"name": name, "email": email, "id": sid}
    except Exception:
        return {"name": "", "email": "", "id": ""}


def compute_token(assignment_id: str, name: str, email: str, sid: str) -> str:
    msg = f"{assignment_id}|{name}|{email}|{sid}".encode("utf-8")
    key = SECRET_SALT.encode("utf-8")
    digest = hmac.new(key, msg, hashlib.sha256).digest()
    return base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")


def import_module(modname: str):
    return importlib.import_module(modname)


def run_function(mod, func_name, args):
    fn = getattr(mod, func_name)
    return fn(*args)


def check_js_file(path: Path, min_chars: int) -> bool:
    """
    Parse a CommonJS-style export like:
      module.exports = { answer: "..." };
    and verify length >= min_chars.
    """
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return False
    # crude parse for answer: "..."
    m = re.search(r'answer\s*:\s*"(.*?)"', text, flags=re.DOTALL)
    if not m:
        m = re.search(r"answer\s*:\s*'(.*?)'", text, flags=re.DOTALL)
    if not m:
        return False
    ans = m.group(1).strip()
    return len(ans) >= min_chars


def main():
    print("\n🧪 Running string kata checks...\n")
    total = len(EXERCISES)
    passed = 0

    # Run Python exercise tests
    for spec in EXERCISES:
        label = spec.get("module", "")
        fn_name = spec.get("function")
        hint = spec.get("hint", "")

        status = "passed"
        details = ""
        try:
            mod = import_module(label)
        except Exception as e:
            status = "failed"
            details = f"Import error: {e.__class__.__name__}: {e}"
            print(f"❌ {label} — Import failed")
            print(f"   Hint: {hint}")
            continue

        try:
            for case in spec["cases"]:
                args = case["args"]
                expect = case.get("expect")
                out = run_function(mod, fn_name, args)
                if out != expect:
                    status = "failed"
                    details = f"Expected {expect!r}, got {out!r}"
                    break
        except Exception as e:
            status = "failed"
            details = f"Exception during call: {e.__class__.__name__}: {e}"

        if status == "passed":
            passed += 1
            print(f"✅ {label}.{fn_name}")
        else:
            print(f"❌ {label}.{fn_name} — {details}")
            print(f"   Hint: {hint}")

    # Run check-ins
    check_total = len(CHECKINS)
    check_passed = 0
    for chk in CHECKINS:
        rel = chk["file"]
        min_chars = chk.get("min_chars", 1)
        ok = check_js_file(ROOT / rel, min_chars)
        if ok:
            check_passed += 1
            print(f"✅ checkin: {rel}")
        else:
            print(f"❌ checkin: {rel} — Please write a ≥ {min_chars}-character answer.")

    print("\n" + "—" * 28)
    print(f"Python tasks: {passed}/{total}  |  Check-ins: {check_passed}/{check_total}")
    print("—" * 28 + "\n")

    # If you want to require student identity, fill student.json before running.
    student = load_student()
    if passed == total and check_passed == check_total:
        token = compute_token(ASSIGNMENT_ID, student["name"], student["email"], student["id"])
        who = student["name"] or "(no-name)"
        print("🎉 All required checks passed!")
        print(f"👤 {who}  |  {student['email']}  |  {student['id']}")
        print(f"🔐 Submission token:\n{token}\n")
        print("👉 Submit this token on Canvas. Your instructor can verify it.")
    else:
        print("Keep going! Finish the failing items and run again.")


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    main()
