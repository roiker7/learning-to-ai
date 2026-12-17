"""가계부 JsonlFile.read 채점기. 사용법(과제/B2-1에서): python3 코드연습/검증과_예외/채점_가계부_read.py  (수정하지 않기)"""
import inspect
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from budget_app.errors import StorageError  # noqa: E402
from budget_app.repository import JsonlFile  # noqa: E402


def make(content):
    path = Path(tempfile.mkdtemp()) / "test.jsonl"
    path.write_bytes(content)
    return JsonlFile(path)


def same(title, got, expected):
    if got != expected:
        raise AssertionError(f"{title}\n    기대: {expected!r}\n    실제: {got!r}")


def must_fail(title, rows, line):
    try:
        got = next(rows)
    except StorageError as error:
        if f"{line}번째 줄" not in error.message:
            raise AssertionError(f"{title}: 메시지에 '{line}번째 줄'이 있어야 합니다\n    실제: {error.message}")
        return
    except Exception as error:
        raise AssertionError(f"{title}: StorageError가 나야 하는데 {type(error).__name__}가 났습니다 ({error})")
    raise AssertionError(f"{title}: StorageError가 나야 하는데 {got!r}을(를) 내보냈습니다")


def grade():
    if not inspect.isgeneratorfunction(JsonlFile.read):
        raise AssertionError("아직 작성하지 않았거나 yield가 없습니다")
    rows = list(make('{"name": "식비"}\n\n   \n{"name": "교통"}\n'.encode()).read())
    same("(줄 번호, 딕셔너리)를 내보내고 빈 줄은 건너뛰기", rows, [(1, {"name": "식비"}), (4, {"name": "교통"})])
    same("빈 파일", list(make(b"").read()), [])
    rows = make('{"a": 1}\n\n깨진 줄\n'.encode()).read()
    same("깨진 줄 앞은 먼저 꺼낼 수 있어야 함", next(rows), (1, {"a": 1}))
    must_fail("깨진 JSON", rows, 3)
    must_fail("딕셔너리가 아닌 JSON", make(b"[1, 2]\n").read(), 1)
    must_fail("UTF-8이 아닌 줄", make(b'{"a": "\xff"}\n').read(), 1)


try:
    grade()
except Exception as error:
    print(error if isinstance(error, AssertionError) else f"오류: {type(error).__name__}: {error}")
    print("다시 해 보세요")
    sys.exit(1)
print("통과")
