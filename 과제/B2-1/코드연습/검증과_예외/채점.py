"""검증과 예외 채점기. 사용법: python3 채점.py 1  /  2_1  /  종합  (수정하지 않기)"""
import ast
import importlib.util
import inspect
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROBLEMS = {p.stem: p for p in sorted((HERE / "문제").glob("*.py"))}
FUNCTIONS = {"1_1": ["parse_minutes"], "2_1": ["check_workout"], "2_2": ["split_ages"],
             "3_1": ["read_workouts"], "종합": ["check_workout", "load_workouts"]}
NO_PRINT = {"parse_minutes", "check_workout", "split_ages", "read_workouts", "load_workouts"}
GENERATORS = {"read_workouts"}
BANNED = ("read", "readlines", "read_text", "splitlines")


def key_of(stem):
    return next(k for k in FUNCTIONS if stem.startswith(k))


def same(title, got, expected):
    if got != expected:
        raise AssertionError(f"{title}\n    기대: {expected!r}\n    실제: {got!r}")


def write(name, text):
    path = Path(tempfile.mkdtemp()) / name
    path.write_bytes(text.encode("utf-8"))
    return path


def must_fail(title, func, *args, has=""):
    """func(*args)가 ValueError를 내야 한다. has가 있으면 메시지에 들어 있어야 한다."""
    try:
        got = func(*args)
    except ValueError as error:
        if has and has not in str(error):
            raise AssertionError(f"{title}: ValueError 메시지에 '{has}'가 있어야 합니다\n    실제 메시지: {error}")
        return
    except Exception as error:
        raise AssertionError(f"{title}: ValueError가 나야 하는데 {type(error).__name__}가 났습니다 ({error})")
    raise AssertionError(f"{title}: ValueError가 나야 하는데 {got!r}을(를) 돌려주었습니다")


def t_1_1(m):
    same("'30'", m.parse_minutes("30"), 30)
    same("공백 ' 45 '", m.parse_minutes(" 45 "), 45)
    same("경계 '1'", m.parse_minutes("1"), 1)
    same("경계 '300'", m.parse_minutes("300"), 300)
    for text in ["삼십", "", "2.5", "0", "301", "-5"]:
        must_fail(f"{text!r}", m.parse_minutes, text)


def check_rules(check):
    same("기본", check({"name": "달리기", "minutes": 30}), {"name": "달리기", "minutes": 30})
    same("이름 공백 지우기, 다른 키 버리기", check({"name": "  스쿼트 ", "minutes": 15, "memo": "x"}),
         {"name": "스쿼트", "minutes": 15})
    same("경계 1, 300", [check({"name": "a", "minutes": 1})["minutes"], check({"name": "a", "minutes": 300})["minutes"]], [1, 300])
    original = {"name": " 요가 ", "minutes": 20}
    check(original)
    same("받은 딕셔너리는 바꾸지 않기(새로 만들기)", original, {"name": " 요가 ", "minutes": 20})
    cases = [({"minutes": 10}, "name 없음"), ({"name": "수영"}, "minutes 없음"),
             ({"name": "   ", "minutes": 10}, "공백뿐인 이름"), ({"name": 7, "minutes": 10}, "글자가 아닌 이름"),
             ({"name": "수영", "minutes": "45"}, "글자 '45'"), ({"name": "수영", "minutes": 4.5}, "실수 4.5"),
             ({"name": "수영", "minutes": 0}, "0분"), ({"name": "수영", "minutes": 301}, "301분")]
    for record, title in cases:
        must_fail(title, check, record)


def t_2_1(m):
    check_rules(m.check_workout)


def t_2_2(m):
    def message(text):
        try:
            m.check_age(text)
        except ValueError as error:
            return str(error)
    ages, errors = m.split_ages(["20", "abc", " 35 ", "200"])
    same("통과한 나이", ages, [20, 35])
    same("오류", errors, [f"2번째: {message('abc')}", f"4번째: {message('200')}"])
    same("빈 리스트", tuple(m.split_ages([])), ([], []))
    same("모두 통과", tuple(m.split_ages(["1", "2"])), ([1, 2], []))


def t_3_1(m):
    path = write("운동.jsonl", '{"name": "달리기", "minutes": 30}\n\n   \n{"name": "수영"}\n')
    same("읽기(빈 줄·공백 줄 건너뛰기)", list(m.read_workouts(path)), [{"name": "달리기", "minutes": 30}, {"name": "수영"}])
    path = write("운동.jsonl", '{"a": 1}\n\n{"b": 2}\n이 줄은 깨짐\n{"c": 3}\n')
    gen = m.read_workouts(path)
    same("깨진 줄 앞의 2개는 먼저 꺼낼 수 있어야 함(한 줄씩)", [next(gen), next(gen)], [{"a": 1}, {"b": 2}])
    must_fail("깨진 JSON (빈 줄도 세서 4번째 줄)", next, gen, has="4번째 줄")
    path = write("운동.jsonl", '{"a": 1}\n[1, 2]\n')
    must_fail("딕셔너리가 아닌 JSON", lambda: list(m.read_workouts(path)), has="2번째 줄")
    path = write("운동.jsonl", '"글자"\n')
    must_fail("글자 JSON", lambda: list(m.read_workouts(path)), has="1번째 줄")


def t_종합(m):
    check_rules(m.check_workout)
    good, errors = m.load_workouts(HERE / "예시자료" / "운동.jsonl")
    same("통과한 기록", good, [{"name": "달리기", "minutes": 30}, {"name": "스쿼트", "minutes": 15},
                             {"name": "자전거", "minutes": 60}])
    same("오류 개수", len(errors), 6)
    same("오류 줄 번호(빈 줄도 셈)", [e.split("번째 줄")[0] for e in errors], ["4", "5", "6", "7", "8", "9"])
    same("빈 파일", tuple(m.load_workouts(write("빈.jsonl", ""))), ([], []))


def grade_one(stem):
    key, path = key_of(stem), PROBLEMS[stem]
    tree = ast.parse(path.read_text(encoding="utf-8"))
    functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    for name in FUNCTIONS[key]:
        if name not in functions:
            raise AssertionError(f"함수 {name}이(가) 없습니다")
        for node in ast.walk(functions[name]):
            if isinstance(node, ast.Call):
                called = getattr(node.func, "attr", getattr(node.func, "id", ""))
                if called in BANNED:
                    raise AssertionError(f"{name}: {called}()은 쓰지 않습니다. 한 줄씩 읽으세요")
                if called == "print" and name in NO_PRINT:
                    raise AssertionError(f"{name}: print는 쓰지 않습니다. 틀리면 raise로 알리세요")
    spec = importlib.util.spec_from_file_location("answer", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for name in FUNCTIONS[key]:
        if name in GENERATORS and not inspect.isgeneratorfunction(getattr(module, name)):
            raise AssertionError(f"{name}: 아직 작성하지 않았거나 yield가 없습니다")
    globals()["t_" + key](module)


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--one":
        try:
            grade_one(sys.argv[2])
        except AssertionError as error:
            print("  " + str(error))
            sys.exit(1)
        except Exception as error:
            print(f"  오류: {type(error).__name__}: {error}")
            sys.exit(1)
        return
    want = sys.argv[1] if len(sys.argv) == 2 else ""
    chosen = [s for s in PROBLEMS if want and (key_of(s) == want or s.startswith(want + "_"))]
    if not chosen:
        print("사용법: python3 채점.py 1  /  2_1  /  종합")
        sys.exit(1)
    failed = 0
    for stem in chosen:
        print(f"[{stem}]")
        try:
            done = subprocess.run([sys.executable, "-B", __file__, "--one", stem], timeout=5)
            ok = done.returncode == 0
        except subprocess.TimeoutExpired:
            print("  5초 안에 끝나지 않았습니다. 끝없이 반복하는지 확인하세요")
            ok = False
        print("  통과" if ok else "  다시 해 보세요", flush=True)
        failed += not ok
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
