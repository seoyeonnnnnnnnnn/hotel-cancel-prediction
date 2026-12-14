"""공개 원본을 원본 노트북과 일치하는 기준으로 분할한다."""
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

SOURCE_URL = 'https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv'

def main():
    # 핵심 1. 원본 데이터 전체를 한 번만 불러온다.
    data = pd.read_csv(SOURCE_URL)
    # 핵심 2. 취소 비율을 보존하고 고정된 난수로 행을 분할한다.
    train, test = train_test_split(
        data, test_size=0.2, random_state=42, stratify=data['is_canceled']
    )
    # 핵심 3. 분할된 원본 행 인덱스는 서로 겹치지 않는다.
    assert not set(train.index).intersection(test.index)
    folder = Path(__file__).resolve().parent
    train.to_csv(folder / 'train.csv', index=False)
    test.to_csv(folder / 'test.csv', index=False)
    print('train', train.shape, 'test', test.shape)

if __name__ == '__main__':
    main()
