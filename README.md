# 호텔 예약 취소 예측

https://github.com/seoyeonnnnnnnnnn/hotel-cancel-prediction

제공된 hotel_cancel_practice.ipynb의 코드를 수정 없이 보존한 실습 프로젝트입니다. RandomForest, XGBoost, AdaBoost의 전처리 전후 성능을 비교합니다.

## 파일

- hotel_cancel_practice.ipynb — 제공된 노트북 원본. 저장된 기존 출력 포함
- hotel_cancel_practice.py — 원본의 코드 셀을 순서대로 추출
- hotel_cancel_presentation_github.pptx — 원본 코드와 저장된 출력 기반 발표 자료
- requirements.txt — 설치할 라이브러리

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

3. 왼쪽 파일 탭에서 원본 수업 데이터 train.csv와 test.csv를 /content에 업로드합니다. 두 파일 모두 정답 is_canceled 열을 포함해야 합니다.
4. 런타임 → 모두 실행을 선택합니다.
5. 마지막 셀이 만든 predictions.csv를 파일 탭에서 내려받습니다.

노트북은 상대 경로로 데이터를 읽으므로 CSV 파일은 작업 폴더에 둡니다. 로컬에서는 pip install -r requirements.txt 후 Jupyter로 노트북을 열거나 python hotel_cancel_practice.py를 실행합니다. 노트북의 표 출력은 Jupyter/Colab에서 확인할 수 있습니다.

## 데이터와 검증 상태

원본 출력 기준 train 95,512행, test 23,878행, 각 32열입니다. 이 작업에 train.csv와 test.csv가 제공되지 않아 데이터 파일은 포함하지 않았으며 전체 학습을 재실행하지 않았습니다. 발표 자료의 성능은 원본 노트북에 저장된 기존 실행 결과입니다. 재실행 시 버전과 데이터에 따라 결과가 달라질 수 있습니다. 데이터 파일을 확보한 뒤 각 파일이 25MB 미만인지 확인하고 함께 업로드해야 데이터 제출 요건을 갖출 수 있습니다.

## 원본에 남아 있는 한계

- 학습·테스트 데이터를 합쳐 결측치 대체값, IQR 경계, 인코딩 규칙을 계산합니다. 따라서 테스트 데이터가 전처리에 관여합니다.
- 전처리 전후 모델 설정도 달라져 정확도 차이를 전처리만의 효과로 해석하기 어렵습니다.
- reservation_status와 reservation_status_date는 최종 모델에서 제외합니다.
- Malgun Gothic이 없는 환경에서는 한글 그래프 폰트 경고가 발생할 수 있습니다.

사용자 요청에 따라 원본 코드는 변경하지 않았습니다. 발표 영상은 별도 녹화·업로드가 필요합니다.
