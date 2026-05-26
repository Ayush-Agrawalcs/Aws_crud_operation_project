import pandas as pd

def clean_df(df):
    df.isnull()

    df=df.dropna()


    df['OrderDate']=pd.to_datetime(df['OrderDate'])
    df['Quantity']=df['Quantity'].astype(int)
    df['UnitPrice']=df['UnitPrice'].astype(float)
    df['TotalAmount']=df['TotalAmount'].astype(float)

    print("data clean succefully")
    return df





