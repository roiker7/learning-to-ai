# 설명은 개념/3단계_JSONL_읽으며_검증.md
import json


def read_workouts(path):
    # TODO: 한 줄씩 읽어 딕셔너리를 yield. 빈 줄 건너뛰기
    #       JSON이 아니거나 딕셔너리가 아니면 ValueError("N번째 줄: ...")
    pass


if __name__ == "__main__":
    from pathlib import Path
    data = Path(__file__).resolve().parent.parent / "예시자료"
    try:
        for workout in read_workouts(data / "운동.jsonl"):
            print(workout)
    except ValueError as error:
        print("멈춤:", error)
