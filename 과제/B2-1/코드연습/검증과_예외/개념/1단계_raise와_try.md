# 1단계: 예외, `try`/`except`, `raise`

## 예외란
**예외(exception)**는 "이대로는 더 진행할 수 없다"는 신호다. 예외가 생기면 파이썬은 그 자리에서 실행을 멈추고, 아무도 받아 주지 않으면 프로그램 전체가 오류 메시지를 내고 끝난다.

이미 본 예외들:
```python
int("abc")        # ValueError: invalid literal for int() with base 10: 'abc'
{"a": 1}["b"]     # KeyError: 'b'
[1, 2] + "!"      # TypeError (제너레이터 4-1에서 본 오류)
```

| 예외 | 언제 | 기억법 |
|---|---|---|
| `ValueError` | 종류(타입)는 맞는데 **값**이 이상함. `int("abc")`는 글자를 받긴 했지만 숫자로 읽을 수 없음 | Value = 값 |
| `KeyError` | 딕셔너리에 없는 **키**를 꺼냄 | Key = 키 |
| `TypeError` | **종류**가 맞지 않음. 리스트 + 글자 | Type = 종류 |

## `try`/`except`: 예외를 받아서 반응하기
```python
print(int("30"))
try:
    print(int("삼십"))
except ValueError as error:
    print("숫자가 아님:", error)
print("계속 실행됨")
```
결과
```
30
숫자가 아님: invalid literal for int() with base 10: '삼십'
계속 실행됨
```
- `try:` 안을 실행하다가 예외가 나면, 남은 줄을 건너뛰고 **바로** `except`로 간다. 그래서 `print(int("삼십"))`의 `print`는 실행되지 않는다.
- `except ValueError`는 "ValueError**만** 받겠다"는 뜻이다. KeyError가 나면 받지 않고 그대로 프로그램이 멈춘다. 받을 것만 적는 게 원칙이다. 아무거나 다 받으면 진짜 버그까지 숨긴다.
- `as error`는 예외를 `error`라는 변수에 담는다. `print`하거나 `str(error)`로 바꾸면 **메시지**가 나온다.
- 예외를 받았으므로 프로그램은 멈추지 않고 "계속 실행됨"까지 간다.

C++의 `try { } catch (const std::invalid_argument& e) { }`와 같은 구조다. `catch` → `except`, `throw` → `raise`.

## `raise`: 직접 예외 내기
파이썬이 알아서 내는 예외 말고도, **내 규칙**에 어긋날 때 직접 예외를 낼 수 있다.
```python
def parse_reps(text):
    reps = int(text)
    if reps < 1:
        raise ValueError(f"1 이상이어야 합니다: {reps}")
    return reps

for text in ["12", "0", "열두"]:
    try:
        print("통과:", parse_reps(text))
    except ValueError as error:
        print("거부:", error)
```
결과
```
통과: 12
거부: 1 이상이어야 합니다: 0
거부: invalid literal for int() with base 10: '열두'
```
한 줄씩:
- `reps = int(text)`: `"열두"`면 **여기서** 파이썬이 ValueError를 낸다. 직접 검사하지 않아도 된다.
- `raise ValueError("...")`: `"0"`은 숫자로는 읽히지만 내 규칙(1 이상)에 어긋나므로 직접 낸다. 괄호 안 글자가 메시지가 된다.
- `raise`도 `return`처럼 **함수를 그 자리에서 끝낸다**. 그래서 `return reps`까지 가지 않는다. 값을 돌려주는 대신 예외가 호출한 쪽으로 날아간다.
- 호출한 쪽의 `try`/`except`가 예외를 받는다. 예외 두 개가 다른 곳에서 났지만 둘 다 ValueError라서 `except` 하나로 받는다.

## 정리
| | 하는 일 | 함수를 끝내나 |
|---|---|---|
| `return 값` | 정상 결과를 돌려줌 | 예 |
| `raise 예외` | 문제가 있다고 알림 | 예 |
| `try`/`except` | 알림을 받아 반응함 | (받는 쪽) |

## 연습문제
### 1-1 (`문제/1_1_운동시간_검사.py`)
`parse_minutes(text)`: 글자로 들어온 운동 시간(분)을 정수로 **돌려준다**.
- 앞뒤 공백은 있어도 된다(`int(" 30 ")`은 30이 된다)
- 숫자로 읽을 수 없으면 ValueError (`int`가 알아서 낸다)
- 1 이상 300 이하가 아니면 직접 `raise ValueError(...)`. 메시지는 자유
- 검사 함수 안에서 `print`는 쓰지 않는다(이유는 2단계)

## 말로 설명하기
- `raise`와 `return`의 공통점과 차이점은?
- 아래 코드의 출력은? 그 이유는?
  ```python
  try:
      print("A")
      int("x")
      print("B")
  except ValueError:
      print("C")
  print("D")
  ```
