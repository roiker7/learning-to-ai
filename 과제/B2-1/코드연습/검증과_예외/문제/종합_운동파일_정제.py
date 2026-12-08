# 종합: 개념 파일을 닫고 풀기. 규칙은 README의 종합 설명
import json


def check_workout(record):
    # TODO: 2-1과 같은 규칙. print 금지

    if "name" not in record or "minutes" not in record:
        raise ValueError ("이름 또는 시간 데이터가 비어있습니다")
    elif not isinstance(record["minutes"],int):
        raise ValueError("분이 숫자가 아닙니다")
    elif record["minutes"] < 1 or record["minutes"] > 300:
        raise ValueError("분이 범위시간을 벗어났습니다")

    r = record["name"]
    if isinstance(record["name"],str):
        r = r.strip()
    else:
        raise ValueError("이름이 글자가 아닙니다")

    if r == "":
        raise ValueError("이름이 비어있습니다")

    return {'name': r, 'minutes': record["minutes"]}

def load_workouts(path):
    # TODO: (통과한 기록 리스트, 오류 리스트)를 돌려주기
    t_case = []
    f_case = []
    with open(path, encoding="utf-8") as file:
        for n, line in enumerate(file,1):
        
            if line.strip() == "":
                continue
            
            try:
                data = json.loads(line)
                if not isinstance(data,dict):
                    raise ValueError("데이터 형식이 딕셔너리가 아닙니다")
                rep = check_workout(data)
                t_case.append(rep)                     
        
            except ValueError as error:
                f_case.append(f"{n}번째 줄: {error}") 
            
    return t_case, f_case

if __name__ == "__main__":
    from pathlib import Path
    data = Path(__file__).resolve().parent.parent / "예시자료"
    good, errors = load_workouts(data / "운동.jsonl")
    for workout in good:
        print(workout)
    print("\n".join(errors))
