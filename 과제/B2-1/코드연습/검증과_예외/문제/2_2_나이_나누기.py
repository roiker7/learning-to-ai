# 설명은 개념/2단계_검사와_반응_나누기.md


def check_age(text):
    """이미 완성된 검사 함수(수정하지 않기). 맞으면 정수, 틀리면 ValueError."""
    age = int(text)  # 숫자가 아니면 여기서 ValueError
    if age < 0 or age > 150:
        raise ValueError(f"0~150이 아닙니다: {age}")
    return age


def split_ages(texts):
    # TODO: check_age로 하나씩 검사해 (통과한 나이 리스트, 오류 리스트)를 돌려주기
    #       오류 하나는 "번호번째: 메시지" (번호는 1부터)
    a = 0
    succeslist = []
    errolist = []
    for i in texts:
        a+=1
        try:
            succeslist.append(check_age(i))

        except ValueError as error:
            errolist.append(f'{a}번째: {error}')

    return succeslist, errolist

if __name__ == "__main__":
    ages, errors = split_ages(["20", "abc", " 35 ", "200"])
    print(ages)
    print(errors)
