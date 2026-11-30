# 종합: 개념 파일을 닫고 풀기. 규칙은 README의 종합 설명
import json


def check_workout(record):
    # TODO: 2-1과 같은 규칙. print 금지
    pass


def load_workouts(path):
    # TODO: (통과한 기록 리스트, 오류 리스트)를 돌려주기
    pass


if __name__ == "__main__":
    from pathlib import Path
    data = Path(__file__).resolve().parent.parent / "예시자료"
    good, errors = load_workouts(data / "운동.jsonl")
    for workout in good:
        print(workout)
    print("\n".join(errors))
