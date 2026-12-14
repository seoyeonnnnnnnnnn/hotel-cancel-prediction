import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, ConfusionMatrixDisplay

# 그래프에서 한글이 깨지지 않게 설정 (윈도우: 맑은 고딕)
plt.rc('font', family='Malgun Gothic')
plt.rc('axes', unicode_minus=False)

# 공개 원본을 불러와 학습용과 테스트용으로 나눈다.
data = pd.read_csv('https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv')
train, test = train_test_split(
    data, test_size=0.2, random_state=42, stratify=data['is_canceled']
)
del data

print('train 크기:', train.shape)
print('test 크기:', test.shape)
train.head()

# 핵심 3. 열의 자료형과 결측치 수를 확인해 전처리 계획을 세운다.
train.info()

# 예약 유지 / 취소 개수
counts = train['is_canceled'].value_counts()

plt.figure(figsize=(5, 4))
bars = plt.bar(['유지(0)', '취소(1)'], counts, color=['#257de0', '#f47230'])
plt.bar_label(bars)
plt.title('예약 유지 vs 취소')
plt.ylabel('예약 수')
plt.show()

# 보증금 유형별 취소율
deposit_rate = train.groupby('deposit_type')['is_canceled'].mean() * 100

plt.figure(figsize=(6, 4))
bars = plt.bar(deposit_rate.index, deposit_rate, color='#f47230')
plt.bar_label(bars, fmt='%.1f%%')
plt.title('보증금 유형별 취소율')
plt.ylabel('취소율 (%)')
plt.show()

# 리드타임(예약한 날 ~ 도착일까지 일수) 분포
keep = train[train['is_canceled'] == 0]
cancel = train[train['is_canceled'] == 1]

plt.figure(figsize=(7, 4))
plt.hist(keep['lead_time'], bins=50, histtype='step', linewidth=2, color='#257de0', label='유지')
plt.hist(cancel['lead_time'], bins=50, histtype='step', linewidth=2, color='#f47230', label='취소')
plt.title('리드타임 분포')
plt.xlabel('리드타임 (일)')
plt.ylabel('예약 수')
plt.legend()
plt.show()

# 고객 유형(market_segment)별 취소율
segment_rate = train.groupby('market_segment')['is_canceled'].mean() * 100
segment_rate = segment_rate.sort_values()

plt.figure(figsize=(7, 4))
bars = plt.barh(segment_rate.index, segment_rate, color='#f47230')
plt.bar_label(bars, fmt='%.1f%%')
plt.title('고객 유형별 취소율')
plt.xlabel('취소율 (%)')
plt.show()

# 핵심 4. 전처리 전 기준선은 숫자형 열만 사용하고 결측치는 0으로 채운다.
X_train_raw = train.select_dtypes(include='number').drop(columns=['is_canceled']).fillna(0)
X_test_raw = test.select_dtypes(include='number').drop(columns=['is_canceled']).fillna(0)
# 핵심 5. is_canceled를 모델이 맞혀야 하는 정답으로 분리한다.
y_train = train['is_canceled']
y_test = test['is_canceled']

print('사용한 컬럼 수:', X_train_raw.shape[1])

rf = RandomForestClassifier(random_state=42)
rf.fit(X_train_raw, y_train)
rf_before = accuracy_score(y_test, rf.predict(X_test_raw))
print('랜덤포레스트 정확도 (전처리 전):', rf_before)

xgb = XGBClassifier(random_state=42)
xgb.fit(X_train_raw, y_train)
xgb_before = accuracy_score(y_test, xgb.predict(X_test_raw))
print('XGBoost 정확도 (전처리 전):', xgb_before)

ada = AdaBoostClassifier(random_state=42)
ada.fit(X_train_raw, y_train)
ada_before = accuracy_score(y_test, ada.predict(X_test_raw))
print('AdaBoost 정확도 (전처리 전):', ada_before)

# 핵심 6. 실습 흐름대로 양쪽 자료를 합쳐 같은 전처리 규칙을 적용한다.
df = pd.concat([train, test], ignore_index=True)
print('합친 데이터 크기:', df.shape)

# 컬럼별 결측치 개수와 비율(%)
missing = pd.DataFrame({
    '결측치 개수': df.isnull().sum(),
    '결측치 비율(%)': df.isnull().mean() * 100,
})
missing[missing['결측치 개수'] > 0].round(2)

# 핵심 7. 결측 비율이 매우 높은 company 열을 제거한다.
df = df.drop(columns=['company'])

df['agent'] = df['agent'].fillna(0)
df['country'] = df['country'].fillna(df['country'].mode()[0])
df['children'] = df['children'].fillna(df['children'].median())

print('남은 결측치 개수:', df.isnull().sum().sum())

# 핵심 8. ADR 사분위 범위로 이상치 경계를 계산한다.
Q1 = df['adr'].quantile(0.25)
Q3 = df['adr'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

print('하한:', lower, '/ 상한:', upper)
print('이상치 개수:', ((df['adr'] < lower) | (df['adr'] > upper)).sum())

fig, axes = plt.subplots(1, 2, figsize=(10, 3.5))

axes[0].boxplot(df['adr'])
axes[0].set_title('처리 전 adr')

df['adr'] = df['adr'].clip(lower, upper)   # 하한보다 작으면 하한, 상한보다 크면 상한으로

axes[1].boxplot(df['adr'])
axes[1].set_title('처리 후 adr')

plt.show()

text_cols = ['hotel', 'arrival_date_month', 'meal', 'country', 'market_segment',
             'distribution_channel', 'reserved_room_type', 'assigned_room_type',
             'deposit_type', 'customer_type', 'reservation_status', 'reservation_status_date']

# 핵심 9. 문자형 범주를 LabelEncoder로 모델 입력 숫자로 변환한다.
for col in text_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])

df[text_cols].head()

# 핵심 10. 취소 정답과 각 열의 상관관계를 정렬해 확인한다.
corr = df.corr()['is_canceled'].drop('is_canceled').sort_values()

plt.figure(figsize=(8, 8))
colors = ['#f47230' if v > 0 else '#257de0' for v in corr]
plt.barh(corr.index, corr, color=colors)
plt.axvline(0, color='black', linewidth=0.8)
plt.title('is_canceled와의 상관계수')
plt.xlabel('상관계수')
plt.show()

corr.round(3)

pd.crosstab(train['reservation_status'], train['is_canceled'])

# 핵심 11. 예약 결과를 미리 드러내는 두 열을 누수 방지를 위해 제거한다.
df = df.drop(columns=['reservation_status', 'reservation_status_date'])

plt.figure(figsize=(14, 11))
sns.heatmap(df.corr(), cmap='coolwarm', vmin=-1, vmax=1, annot=True, fmt='.1f',
            annot_kws={'size': 7})
plt.title('컬럼 간 상관관계')
plt.show()

train_df = df[:len(train)]
test_df = df[len(train):]

X_train = train_df.drop(columns=['is_canceled'])
y_train = train_df['is_canceled']
X_test = test_df.drop(columns=['is_canceled'])
y_test = test_df['is_canceled']

print('X_train:', X_train.shape)
print('X_test:', X_test.shape)

# 핵심 12. 전처리한 특성으로 RandomForest를 학습한 뒤 테스트 자료를 예측한다.
rf = RandomForestClassifier(n_estimators=300, max_features=0.4, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)

rf_pred = rf.predict(X_test)
rf_after = accuracy_score(y_test, rf_pred)
print('랜덤포레스트 정확도 (전처리 후):', rf_after)

# 핵심 13. XGBoost 설정을 고정해 비교 가능한 예측 결과를 만든다.
xgb = XGBClassifier(n_estimators=700, learning_rate=0.05, max_depth=10,
                    subsample=0.8, colsample_bytree=0.6, random_state=42)
xgb.fit(X_train, y_train)

xgb_pred = xgb.predict(X_test)
xgb_after = accuracy_score(y_test, xgb_pred)
print('XGBoost 정확도 (전처리 후):', xgb_after)

# 핵심 14. 깊이 제한 결정트리를 약한 학습기로 AdaBoost를 학습한다.
ada = AdaBoostClassifier(estimator=DecisionTreeClassifier(max_depth=10),
                         n_estimators=100, learning_rate=0.1, random_state=42)
ada.fit(X_train, y_train)

ada_pred = ada.predict(X_test)
ada_after = accuracy_score(y_test, ada_pred)
print('AdaBoost 정확도 (전처리 후):', ada_after)

# 전처리 전 / 후 정확도를 표로 정리
result = pd.DataFrame({
    '모델': ['RandomForest', 'XGBoost', 'AdaBoost'],
    '전처리 전': [rf_before, xgb_before, ada_before],
    '전처리 후': [rf_after, xgb_after, ada_after],
})
result

# 전처리 전후 정확도 비교
ax = result.plot(x='모델', kind='bar', figsize=(8, 4.5), color=['#84b9f3', '#1b64be'], width=0.7, rot=0)
ax.bar_label(ax.containers[0], fmt='%.3f')   # 전처리 전 막대 위에 숫자 표시
ax.bar_label(ax.containers[1], fmt='%.3f')   # 전처리 후 막대 위에 숫자 표시
plt.title('전처리 전후 정확도 비교')
plt.xlabel('')
plt.ylabel('정확도')
plt.ylim(0.7, 0.95)
plt.legend(loc='upper right')
plt.show()

# 혼동행렬: 실제 값과 예측 값 비교
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

ConfusionMatrixDisplay.from_predictions(y_test, rf_pred, ax=axes[0], cmap='Blues', colorbar=False)
axes[0].set_title('RandomForest')

ConfusionMatrixDisplay.from_predictions(y_test, xgb_pred, ax=axes[1], cmap='Blues', colorbar=False)
axes[1].set_title('XGBoost')

ConfusionMatrixDisplay.from_predictions(y_test, ada_pred, ax=axes[2], cmap='Blues', colorbar=False)
axes[2].set_title('AdaBoost')

plt.show()

# 랜덤포레스트가 중요하게 본 컬럼 Top 15
importance = pd.Series(rf.feature_importances_, index=X_train.columns)
top15 = importance.sort_values().tail(15)

plt.figure(figsize=(8, 6))
plt.barh(top15.index, top15, color='#257de0')
plt.title('랜덤포레스트 중요 컬럼 Top 15')
plt.xlabel('중요도')
plt.show()

# 핵심 15. 실제 정답과 모델별 예측을 한 표에 모아 저장한다.
submission = pd.DataFrame({
    'actual': y_test,
    'RandomForest': rf_pred,
    'XGBoost': xgb_pred,
    'AdaBoost': ada_pred,
})
submission.to_csv('predictions.csv', index=False)
print('predictions.csv 저장 완료')
