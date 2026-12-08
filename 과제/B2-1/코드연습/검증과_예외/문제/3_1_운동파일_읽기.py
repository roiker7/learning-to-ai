# 설명은 개념/3단계_JSONL_읽으며_검증.md
import json


def read_workouts(path):
    # TODO: 한 줄씩 읽어 딕셔너리를 yield. 빈 줄 건너뛰기
    #       JSON이 아니거나 딕셔너리가 아니면 ValueError("N번째 줄: ...")
    with open (path, encoding="utf-8") as file:
        for n, line in enumerate(file, start=1):
            if line.strip()=="":
                continue
                
            try:
                data = json.loads(line)
                    
            except ValueError:
                raise ValueError(f"{n}번째 줄 json형식이 아닙니다[원문:{line}]")
            
            if isinstance(data,dict)== False:
                raise ValueError(f"{n}번째 줄 딕셔너리형식이 아닙니다[원문:{line}]")
            
            yield data

if __name__ == "__main__":
    from pathlib import Path
    data = Path(__file__).resolve().parent.parent / "예시자료"
    try:
        for workout in read_workouts(data / "운동.jsonl"):
            print(workout)
    except ValueError as error:
        print("멈춤:", error)
