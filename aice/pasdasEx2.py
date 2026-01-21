import numpy as np
import pandas as pd

# pd.concat axis=0 행
d1 = [['홍길동',23,'남'],
      ['이순신',55,'남']
]

d2 = [['신사임당',48,'여'],
      ['장보고',22,'남']
]

df1 = pd.DataFrame(d1, columns=['이름','나이','성별']) 
df2 = pd.DataFrame(d2, columns=['이름','나이','성별'])
df1

pd.concat([df1, df2], axis=0)
pd.concat([df1, df2], axis=0, ignore_index=True)

# pd.concat, axix=1 열

d3 = [[23,'남'],
       [55,'남'],
       [48,'여']
       ]

columns = ['나이', '성별']
index = ['홍길동', '이순신', '신사임당']
d4 = [['서울',3],
      ['경기',1]]
df3 = pd.DataFrame(d3, columns=['나이','성별'], index=['홍길동','이순신','신사임당'])
df4 = pd.DataFrame(d4, columns=['주소','학년'], index=['홍길동','신사임당'])

df3
df4

pd.concat([df3, df4], axis=1)

# pd.merge, inner
d5 = [
    ['홍길동',23,'남'],
    ['이순신',55,'남'],
    ['신사임당',48,'여']
]

d6 = [
    ['홍길동','터미네이터',5],
     ['홍길동','비긴어게인',2],
      ['홍길동','살인의추억',4],
       ['신사임당','비긴어게인',5],
         ['장보고','살인의추억',5]
]

df5 = pd.DataFrame(d5, columns=['이름','나이','성별'])
df6 = pd.DataFrame(d6, columns=['이름','영화','평점'])

df5
df6

pd.merge(df5, df6, on='이름',how='inner')
df5.merge(df6, on='이름',how='left')
df5.merge(df6, on='이름',how='right')
df5.merge(df6, on='이름',how='outer')

df9 = pd.merge(df5, df6, on='이름',how='inner')
pd.pivot_table(data=df9, index='이름', columns='영화', values='평점', aggfunc='sum')

