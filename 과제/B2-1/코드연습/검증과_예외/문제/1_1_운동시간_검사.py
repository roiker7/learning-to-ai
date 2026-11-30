# 설명은 개념/1단계_raise와_try.md
def parse_minutes(text):
    # TODO: 정수로 바꿔 돌려주기. 숫자가 아니거나 1~300이 아니면 ValueError. print 금지
    num = int(text)
    if 1 > num or num > 300:
        raise ValueError(num)
    return num

if __name__ == "__main__":
    for text in ["30", " 45 ", "삼십", "0", "301", "2.5"]:
        try:
            print(repr(text), "→", parse_minutes(text))
        except ValueError as error:
            print(repr(text), "→ ValueError:", error)
