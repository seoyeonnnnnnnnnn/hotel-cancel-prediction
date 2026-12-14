# 호텔 예약 취소 예측

호텔 예약 자료의 `is_canceled` 값을 예측하고 RandomForest, XGBoost, AdaBoost의 결과를 비교한 프로젝트입니다. 제공된 HTML의 코드 흐름과 저장 결과를 기준으로 정리했습니다.

## Google Colab에서 실행

1. Google Colab에서 **파일 → 노트북 열기 → GitHub**를 선택합니다.
2. `https://github.com/seoyeonnnnnnnnnn/hotel-cancel-prediction`을 입력하고 `hotel_cancel_practice.ipynb`를 엽니다.
3. 첫 셀 위에 코드 셀을 추가해 필요한 라이브러리를 설치합니다.

```python
!pip install pandas matplotlib seaborn scikit-learn xgboost
```

4. **런타임 → 모두 실행**을 선택합니다. 노트북이 아래 원본 URL에서 전체 데이터를 한 번 읽고, `is_canceled` 비율을 유지해 train 80%, test 20%로 나눕니다. `train.csv`와 `test.csv`를 Colab에 따로 올릴 필요는 없습니다.

```python
SOURCE_URL = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv"
data = pd.read_csv(SOURCE_URL)
train, test = train_test_split(
    data, test_size=0.2, random_state=42, stratify=data["is_canceled"]
)
```

5. 마지막 셀이 만든 `predictions.csv`는 Colab 왼쪽 **파일** 탭에서 내려받습니다. 저장소의 `submission.csv`는 현재 저장된 결과 사본입니다.

로컬에서는 프로젝트 폴더에서 `pip install -r requirements.txt` 후 Jupyter에서 노트북을 열 수 있습니다. 스크립트 실행은 `python hotel_cancel_practice.py`입니다.

## 저장소 파일

- `hotel_cancel_practice.ipynb` — 실행 가능한 노트북
- `hotel_cancel_practice.html` — 노트북과 저장된 실행 결과를 보는 파일
- `hotel_cancel_practice.py` — 코드 셀을 순서대로 정리한 스크립트
- `hotel_cancel_presentation_github.pptx` — 발표 자료
- `train.csv`, `test.csv` — 원본 자료를 같은 기준으로 나눈 CSV
- `prepare_data.py` — 원본 다운로드와 CSV 분할 스크립트
- `predictions.csv`, `submission.csv` — 실제 취소 여부와 세 모델의 예측
- `requirements.txt` — 사용 라이브러리 버전

## 데이터와 저장 결과

`train.csv`와 `test.csv`는 각각 약 13.5MB와 3.4MB이며, 모두 25MB 미만입니다. 두 파일을 합쳐도 약 16.9MB입니다.

[TidyTuesday 2020-02-11 hotels.csv](https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv)의 119,390행을 80:20으로 나눴습니다. `random_state=42`, `stratify=data['is_canceled']`를 사용해 train 95,512행, test 23,878행이 되도록 구성했습니다. 저장된 HTML 결과의 정확도는 다음과 같습니다.

| 모델 | 전처리 전 | 전처리 후 |
| --- | ---: | ---: |
| RandomForest | 86.61% | 89.56% |
| XGBoost | 83.90% | 89.76% |
| AdaBoost | 75.41% | 86.66% |

학습·테스트 자료를 합쳐 결측치 대체값, IQR 경계, 범주형 인코딩을 계산합니다. 이 방식은 테스트 자료도 전처리에 관여하므로, 정확도 상승을 전처리만의 효과로 해석하기 어렵습니다.
