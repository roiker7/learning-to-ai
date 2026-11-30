# 3단계: JSONL을 읽으며 검증하기

JSONL/CSV 1-2에서 쓴 읽기 함수에 "깨진 줄을 만나면 **몇 번째 줄인지** 알리기"를 더한다. 가계부의 저장 파일 읽기([repository.py](../../../budget_app/repository.py)의 `read`)가 하는 일이고, 다음에 `# TODO`로 직접 다시 쓸 부분이다.

## 깨진 JSON은 ValueError의 한 종류
```python
import json
try:
    json.loads("이건 JSON 아님")
except ValueError as error:
    print(type(error).__name__, "|", error)
print(json.loads("[1, 2]"), isinstance(json.loads("[1, 2]"), dict))
```
결과
```
JSONDecodeError | Expecting value: line 1 column 1 (char 0)
[1, 2] False
```
- `json.loads`는 깨진 글자에 `JSONDecodeError`를 낸다. 이것은 ValueError의 한 종류라서 `except ValueError`로 받을 수 있다.
- `[1, 2]`는 올바른 JSON이지만 딕셔너리가 아니다. 한 줄에 기록 하나(딕셔너리)를 기대한다면 이것도 걸러야 한다. 파이썬이 알아서 예외를 내 주지 않으므로 `isinstance(data, dict)`로 검사하고 직접 `raise`한다.
- 메시지 `line 1 column 1`은 **그 글자 안**의 위치다. 파일의 몇 번째 줄인지는 모른다. 그래서 줄 번호는 우리가 세서 붙여야 한다.

## 줄 번호 세기: `enumerate`
세는 변수를 직접 써도 되지만(`number += 1`), 파이썬에는 번호를 함께 꺼내 주는 `enumerate`가 있다.
```python
for n, line in enumerate(["가\n", "나\n"], start=1):
    print(n, repr(line))
```
결과
```
1 '가\n'
2 '나\n'
```
- `enumerate(꺼낼 것, start=1)`은 `(번호, 값)`을 하나씩 내준다. `start=1`이 없으면 0부터 센다.
- `for n, line in ...`처럼 두 이름으로 나눠 받는다.
- 빈 줄을 건너뛰어도 번호는 **파일의 실제 줄 번호**를 유지한다. 사용자가 편집기에서 그 줄을 찾을 수 있어야 하기 때문이다. 직접 셀 때도 `continue` **전에** 세야 같은 결과가 된다.

## 예외를 받아서 더 알기 쉬운 예외로 다시 내기
```python
import json

def read_lines(path):
    with open(path, encoding="utf-8") as file:
        for n, line in enumerate(file, start=1):
            if line.strip() == "":
                continue
            try:
                data = json.loads(line)
            except ValueError:
                raise ValueError(f"{n}번째 줄: JSON 형식이 아닙니다")
            yield data
```
- `except` 안에서 다시 `raise`하면, 원래 예외 대신 **새 메시지의 예외**가 호출한 쪽으로 간다. "Expecting value: line 1 column 1"보다 "3번째 줄: JSON 형식이 아닙니다"가 훨씬 고치기 쉽다.
- 제너레이터 안에서 `raise`하면, 그 줄을 꺼내려는 순간 예외가 난다. 앞의 올바른 줄들은 이미 꺼내 쓸 수 있다.
- 이 함수는 깨진 줄을 **조용히 버리지 않는다**. 저장 파일처럼 한 줄이라도 잃으면 안 되는 경우다(반응 ①). 빼고 계속할지(③)는 이 함수를 쓰는 쪽이 정할 일이다.

## 연습문제
### 3-1 (`문제/3_1_운동파일_읽기.py`)
`read_workouts(path)` (제너레이터): JSONL 파일을 한 줄씩 읽어 딕셔너리를 내보낸다.
- 빈 줄(공백만 있는 줄 포함)은 건너뛴다
- JSON이 아니면 `ValueError("N번째 줄: ...")`
- JSON이지만 딕셔너리가 아니면 `ValueError("N번째 줄: ...")`
- N은 파일의 실제 줄 번호(빈 줄도 센다). 메시지의 나머지는 자유

## 말로 설명하기
- 빈 줄을 건너뛴 뒤에도 실제 줄 번호를 알려 줘야 하는 이유는?
- `[1, 2]`라는 줄은 `json.loads`가 예외를 내지 않는데 왜 따로 검사하나?
