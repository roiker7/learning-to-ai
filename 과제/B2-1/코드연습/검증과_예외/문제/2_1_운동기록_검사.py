# 설명은 개념/2단계_검사와_반응_나누기.md
def check_workout(record):
    # TODO: 규칙은 개념 파일의 2-1. 통과하면 {"name": ..., "minutes": ...}를 새로 만들어 돌려주기. print 금지
    
    if "name" not in record or "minutes" not in record:
        raise ValueError("name, minutes가 없습니다")
    
    text = record["name"]
    if isinstance(text, str):
        if text.strip() == "":
            raise ValueError("name이 없습니다")
        else:
            text = text.strip()
    else:
        raise ValueError("name이 글자가 아닙니다")

    num = record["minutes"]
    if not isinstance(num, int):
        raise ValueError("minutes이 숫자가 아닙니다")
    if 1 > num or num > 300:
        raise ValueError("1 ~ 300 안의 숫자가 아닙니다")

    return {"name": text.strip(), "minutes": num}
    
if __name__ == "__main__":
    samples = [
        {"name": "  달리기 ", "minutes": 30, "memo": "공원"},
        {"name": "수영", "minutes": "45"},
        {"name": "   ", "minutes": 20},
        {"minutes": 10},
        {"name": "요가", "minutes": 500},
    ]
    for record in samples:
        try:
            print("통과:", check_workout(record))
        except ValueError as error:
            print("거부:", error)
