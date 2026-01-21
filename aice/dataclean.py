import numpy as np
import pandas as pd

import warnings
warnings.filterwarings('ignore')

pd.set_option('display.float_format', '{:.2f}'.format)
pd.set_option('display.max_columns', 999)

df = pd.read_csv('./algo/SeSAC_251209_housing_price_seoul.csv')
df.info()
df.describe()
df.info()

hou = df[['ID', 'district', 'dealKey', 'kaptdaCnt', 'price_per_m2']]
hou.head()

hou = hou.rename( columns= {"ID":'id', "district":'dis', "dealKey":'deal', 'kaptdaCnt':'kapt', "price_per_m2":'price'})
hou.info()
hou.loc[0]
hou.loc[[1,3,5], 'id']

df_fix = df.copy()
df_fix.head()
df_fix.info()
hou.isnull().sum()

hou['price'].median()
hou.shape