import numpy as np
import pandas as pd

# 컬럼이 같은 2개의 데이터 프레임 합치기
df1 = pd.DataFrame({'key1': [0,1,2,3,4], 'value1':['a', 'b', 'c', 'd', 'e']}, index=[0,1,2,3,4])
df2 = pd.DataFrame({'key1': [3,6,7,8,9], 'value1':['c', 'd', 'e', 'f', 'g']}, index=[3,4,5,6,7])
print(df1)
print(df2)
# CONCAT: 2개의 데이터 프레임 합치기
df_col_concat = pd.concat([df1, df2], axis=1) # 열 방향으로 합치기
print(df_col_concat)
# ignore_index=True 옵션 사용 시 인덱스 재설정
df_row_concat = pd.concat([df1, df2], axis=0, ignore_index=True) # 행 방향으로 합치기
print(df_row_concat)

# 컬럼이 다른 2개의 데이터 프레임 합치기
df3 = pd.DataFrame({'a': ['a0','a1','a2','a3'], 'b':['b0', 'b1', 'b2', 'b3'], 'c':['c0', 'c1', 'c2', 'c3']}, index=[0,1,2,3])
df4 = pd.DataFrame({'a': ['a4','a5','a6','a7'], 'c':['c2', 'c3', 'c4', 'c5'], 'd':['d1','d2', 'd3', 'd4']}, index=[2,3,4,5])
print(f"{df3=}")
print(f"{df4=}")
df_col_concat2 = pd.concat([df3, df4], axis=0)
print(df_col_concat2    )
df_row_concat2 = pd.concat([df3, df4], axis=1)
print(df_row_concat2)

# MERGE: 공통된 컬럼을 기준으로 2개의 데이터 프레임 합치기
customer = pd.DataFrame({'고객id':np.arange(5), 
                          '이름':['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
                          '나이':[23, 30, 25, 40, 35]})
orders = pd.DataFrame({'고객id':[1,1,2,2,2,3,3,1,4,9], 
                          '상품명':['치약', '칫솔', '비누', '샴푸', '린스', '로션', '크림', '치약', '바디워시', '향수'],
                          '수량':[1,2,1,1,2,1,1,1,1,1]})
print(f"{customer=}")
print(f"{orders=}")

# 고객id 기준으로 내부 조인
merge_inner = pd.merge(customer, orders, on='고객id', how='inner')
print(f"{merge_inner=}")