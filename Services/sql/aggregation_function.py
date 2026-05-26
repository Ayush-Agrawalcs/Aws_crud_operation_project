from .connection import connection


class salesTransaction:
    def __init__(self):
        self.connection = connection()

    def aggregrate_function(self):
        print("use a aggregrate functions====================only==============")
        curr= self.connection.cursor()

        querry="""select sum(TotalAmount) as total_sales from sales_transaction"""

        curr.execute(querry)
        row=curr.fetchone()[0]
        print("sum of total amount:",row)

        querry1="""select avg(TotalAmount) as avg_sales from sales_transaction"""
        curr.execute(querry1)
        row1=curr.fetchone()[0]
        print(f"Avg of total amount:{row1:.2f}")


        querry2="""select count(*) from sales_transaction"""
        curr.execute(querry2)
        row2=curr.fetchone()[0]
        print(f"count of rows:{row2}")


        curr.close()



    def group_by_having(self):
        print("===========use groupby and having clause=========")
        curr=self.connection.cursor()

        querry="""select city,sum(TotalAmount) as total_sales from sales_transaction group BY City having sum(TotalAmount)>5000"""

        curr.execute(querry)
        rows=curr.fetchall()
        print("sum based on the city:")
        for row in rows:
            print(row)

        curr.close()


    def date_base_filtering(self):
        print("===========date_base_filtering=========")
        curr=self.connection.cursor()

        querry="""select * from sales_transaction where OrderDate Between '2024-02-27' AND '2024-05-27' """

        curr.execute(querry)
        rows=curr.fetchall()
        print("Filtered by date")
        for row in rows:
            print(row)

        
        curr.close()
        

    def sorting_and_ranking(self):
        print("===========sorting and ranking=========")
        curr=self.connection.cursor()
        

        querry=""" select * from sales_transaction order by TotalAmount desc limit 5"""

        curr.execute(querry)
        rows=curr.fetchall()
        print("sorting and ranking")
        for row in rows:
            print(row)

        curr.close()

    def top_bottom_performers(self):
        print("===== TOP PERFORMING CITY =====")
        cursor=self.connection.cursor()
        cursor.execute("""
        SELECT City,
            SUM(TotalAmount) AS Total_Sales
        FROM sales_transaction
        GROUP BY City
        ORDER BY Total_Sales DESC
        LIMIT 1
        """)

        top_city = cursor.fetchone()
        print(top_city)

        print("\n===== LOWEST PERFORMING CITY =====")

        cursor.execute("""
        SELECT City,
            SUM(TotalAmount) AS Total_Sales
        FROM sales_transaction
        GROUP BY City
        ORDER BY Total_Sales ASC
        LIMIT 1
        """)

        low_city = cursor.fetchone()
        print(low_city)

        cursor.close()

    def close_connection(self):
        self.connection.close()
        print("Connection closed")


