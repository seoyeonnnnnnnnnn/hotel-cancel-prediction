# 호텔 예약 취소 예측 실습

호텔 예약 자료에서 `is_canceled`(예약 취소 여부)를 예측하고, 전처리 전후 RandomForest·XGBoost·AdaBoost 결과를 비교한 프로젝트입니다. 노트북과 발표 자료에 저장된 결과를 함께 확인할 수 있습니다.

## 실행

1. Google Colab에서 `hotel_cancel_practice.ipynb`를 엽니다.
2. 라이브러리를 설치합니다.

```python
!pip install pandas matplotlib seaborn scikit-learn xgboost
```

3. **런타임 → 모두 실행**을 선택합니다. 노트북이 아래 공개 URL에서 데이터를 한 번 불러온 다음, 취소 비율을 유지해 학습용 80%와 테스트용 20%로 나눕니다.

```python
SOURCE_URL = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv"
data = pd.read_csv(SOURCE_URL)
train, test = train_test_split(
    data, test_size=0.2, random_state=42, stratify=data["is_canceled"]
)
```

마지막 셀은 세 모델의 정답과 예측을 `predictions.csv`에 저장합니다. 같은 내용을 `submission.csv`에도 제공합니다.

## 파일

- `hotel_cancel_practice.ipynb` — 실행 가능한 노트북
- `hotel_cancel_practice.html` — 노트북의 HTML 보기
- `hotel_cancel_practice.py` — 코드 셀을 순서대로 옮긴 파이썬 파일
- `hotel_cancel_presentation_github.pptx` — 발표 자료
- `prepare_data.py` — 원본을 내려받아 train/test CSV로 저장하는 스크립트
- `train.csv`, `test.csv` — 같은 80:20 분할 데이터
- `predictions.csv`, `submission.csv` — 실제 취소 여부와 모델 예측 결과
- `requirements.txt` — 파이썬 라이브러리 목록

## 데이터

원본은 TidyTuesday의 2020년 2월 11일 호텔 예약 데이터입니다. 전체 119,390행을 `random_state=42`, `stratify=data['is_canceled']` 설정으로 분할해 train 95,512행, test 23,878행을 사용했습니다. 노트북 실행 시 CSV 파일을 미리 올릴 필요는 없습니다.

저장된 HTML 결과의 정확도는 다음과 같습니다.

| 모델 | 전처리 전 | 전처리 후 |
| --- | ---: | ---: |
| RandomForest | 86.61% | 89.56% |
| XGBoost | 83.90% | 89.76% |
| AdaBoost | 75.41% | 86.66% |

전처리 과정에서는 학습·테스트 자료를 합쳐 결측치 대체값과 범주 인코딩 등을 계산합니다. 따라서 테스트 자료가 전처리 규칙에 관여하는 한계가 있고, 정확도 변화가 전처리 하나의 효과라고 단정하기 어렵습니다.
