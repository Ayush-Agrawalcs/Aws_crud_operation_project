import boto3
import pandas as pd
from Services.Utils.s3_utils import read_csv_from_s3
from Services.Utils.clean_data import clean_df
from Services.transform_data import transform_data
from Services.sql.aggregation_function import salesTransaction


def main():
    df=read_csv_from_s3()
    print("cleaned data: ")
    df1=clean_df(df)

    tr=transform_data()
    tr.summary_metrics(df1)
    tr.category_sales(df1)
    tr.city_sales(df1)
    tr.data_based_sales(df1)


    print("data insert successfully")
    # insert_data(df)

    sales=salesTransaction()
    sales.aggregrate_function()
    sales.group_by_having()
    sales.date_base_filtering()
    sales.sorting_and_ranking()
    sales.top_bottom_performers()
    sales.close_connection()



if __name__=="__main__":
    main()