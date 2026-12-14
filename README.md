# 호텔 예약 취소 예측

https://github.com/seoyeonnnnnnnnnn/hotel-cancel-prediction

제공된 hotel_cancel_practice.ipynb의 코드를 수정 없이 보존한 실습 프로젝트입니다. RandomForest, XGBoost, AdaBoost의 전처리 전후 성능을 비교합니다.

## 파일

- hotel_cancel_practice.ipynb — 제공된 노트북 원본. 저장된 기존 출력 포함
- hotel_cancel_practice.py — 원본의 코드 셀을 순서대로 추출
- hotel_cancel_presentation_github.pptx — 원본 코드와 저장된 출력 기반 발표 자료
- requirements.txt — 설치할 라이브러리
- train.csv, test.csv — 공개 원본에서 재구성한 학습·테스트 데이터
- prepare_data.py — 원본 다운로드와 데이터 분할 재현 스크립트
- predictions.csv, submission.csv — 원본 코드가 만든 예측 결과와 동일 내용의 제출용 이름

## Google Colab 실행

1. Colab에서 파일 → 노트북 열기 → GitHub로 이 저장소의 노트북을 엽니다.
2. 첫 코드 셀 실행 전에 새 셀에 아래 설치 명령을 입력합니다.

~~~python
!pip install -r requirements.txt
~~~

requirements.txt를 Colab에 올리지 않은 경우 아래 명령을 사용합니다.

~~~python
!pip install pandas matplotlib seaborn scikit-learn xgboost
~~~

3. 이 저장소의 train.csv와 test.csv를 내려받아 Colab 왼쪽 파일 탭에서 /content에 업로드합니다. 두 파일 모두 정답 is_canceled 열을 포함합니다. 또는 아래 다운로드 셀을 실행합니다.

~~~python
from urllib.request import urlretrieve
base_url = "https://raw.githubusercontent.com/seoyeonnnnnnnnnn/hotel-cancel-prediction/main/"
for filename in ["train.csv", "test.csv"]:
    urlretrieve(base_url + filename, filename)
~~~
4. 런타임 → 모두 실행을 선택합니다.
5. 마지막 셀이 만든 predictions.csv를 파일 탭에서 내려받습니다.

노트북은 상대 경로로 데이터를 읽으므로 CSV 파일은 작업 폴더에 둡니다. 로컬에서는 pip install -r requirements.txt 후 Jupyter로 노트북을 열거나 python hotel_cancel_practice.py를 실행합니다. 노트북의 표 출력은 Jupyter/Colab에서 확인할 수 있습니다.

## 데이터와 검증 상태

train 95,512행, test 23,878행, 각 32열입니다. [TidyTuesday 공개 원본](https://github.com/rfordatascience/tidytuesday/tree/main/data/2020/2020-02-11)의 hotels.csv 119,390행을 train_test_split(test_size=0.2, random_state=42, stratify=data['is_canceled'])로 나누었습니다. 원본 학습 출력의 첫 5행, 결측치 수, 취소·유지 건수가 이 분할과 일치합니다. 원본 행 인덱스가 양쪽 분할에 중복되지 않는 것을 확인했습니다. 각 CSV는 25MB 미만입니다.

원본 출처는 Antonio, Almeida and Nunes (2019), Hotel booking demand datasets이며, 제공 URL의 TidyTuesday 문서에서 데이터 설명과 원출처를 확인할 수 있습니다. 원본 코드는 변경하지 않았습니다. 학습·테스트를 같은 전체 데이터로 지정하지 않고 위 분할 파일을 사용합니다.

predictions.csv는 원본 마지막 코드 셀이 생성하는 파일입니다. submission.csv는 같은 내용을 요청한 파일 이름으로 복사한 것으로, 실제값과 세 모델의 예측값을 담습니다. 별도의 대회 제출 형식은 지정되지 않았습니다.

발표 자료의 정확도는 제공된 노트북에 저장된 기존 결과입니다. 새 실행 결과와 라이브러리 버전은 아래에 별도로 기록합니다.

## 원본에 남아 있는 한계

- 학습·테스트 데이터를 합쳐 결측치 대체값, IQR 경계, 인코딩 규칙을 계산합니다. 따라서 테스트 데이터가 전처리에 관여합니다.
- 전처리 전후 모델 설정도 달라져 정확도 차이를 전처리만의 효과로 해석하기 어렵습니다.
- reservation_status와 reservation_status_date는 최종 모델에서 제외합니다.
- Malgun Gothic이 없는 환경에서는 한글 그래프 폰트 경고가 발생할 수 있습니다.

사용자 요청에 따라 원본 코드는 변경하지 않았습니다. 발표 영상은 별도 녹화·업로드가 필요합니다.

## 2026-12-14 재실행 결과

원본 코드 셀을 순서와 내용 그대로 실행해 predictions.csv를 생성했습니다.

| 모델 | 전처리 전 정확도 | 전처리 후 정확도 |
| --- | --- | --- |
| RandomForest | 86.54409917% | 89.55942709% |
| XGBoost | 83.90149929% | 89.68925371% |
| AdaBoost | 75.41251361% | 86.69905352% |

테스트 정답과 결과 파일의 actual 열이 행 순서대로 일치하고, 예측 23,878행에 결측치가 없으며 값이 모두 0 또는 1인 것을 확인했습니다. 라이브러리 버전 차이로 PPT의 기존 저장 결과와 소폭 차이가 있습니다. 원본 노트북과 PPT의 기존 결과는 보존했습니다. 재실행 환경의 버전은 requirements.txt에 고정했습니다.

실행 버전은 pandas 2.2.3, numpy 2.3.5, sklearn 1.10.0, xgboost 3.4.1, matplotlib 3.11.2, seaborn 0.13.2입니다.
