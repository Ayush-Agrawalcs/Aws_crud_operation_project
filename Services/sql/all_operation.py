from connection import connection


class CrudOperations:
    def __init__(self):
        self.connection = connection()

    def create_table(self):
        cursor = self.connection.cursor()

        create_query = """
        CREATE TABLE IF NOT EXISTS sales_transaction(
            OrderID VARCHAR(50) PRIMARY KEY,
            CustomerID VARCHAR(50),
            OrderDate DATE,
            ProductCategory VARCHAR(100),
            Quantity INT,
            UnitPrice DECIMAL(10,2),
            TotalAmount DECIMAL(10,2),
            PaymentMethod VARCHAR(50),
            City VARCHAR(100)
        )
        """

        cursor.execute(create_query)
        self.connection.commit()

        print("Table created successfully")

        cursor.close()

    def insert_data(self, df):
        cursor = self.connection.cursor()

        insert_query = """
        INSERT INTO sales_transaction(
            OrderID,
            CustomerID,
            OrderDate,
            ProductCategory,
            Quantity,
            UnitPrice,
            TotalAmount,
            PaymentMethod,
            City
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        data = [
            (
                row["OrderID"],
                row["CustomerID"],
                row["OrderDate"],
                row["ProductCategory"],
                int(row["Quantity"]),
                float(row["UnitPrice"]),
                float(row["TotalAmount"]),
                row["PaymentMethod"],
                row["City"]
            )
            for _, row in df.iterrows()
        ]

        cursor.executemany(insert_query, data)
        self.connection.commit()

        print(f"{len(data)} records inserted successfully")

        cursor.close()

    def read_data(self):
        cursor = self.connection.cursor()

        query = "SELECT * FROM sales_transaction"

        cursor.execute(query)

        rows = cursor.fetchall()

        for row in rows:
            print(row)

        cursor.close()

    def filter_data(self, city):
        cursor = self.connection.cursor()

        query = """
        SELECT * 
        FROM sales_transaction 
        WHERE City = %s
        """

        cursor.execute(query, (city,))
        rows = cursor.fetchall()

        for row in rows:
            print(row)

        cursor.close()

    def delete_data(self, city):
        cursor = self.connection.cursor()

        query = """
        DELETE FROM sales_transaction
        WHERE City = %s
        """

        cursor.execute(query, (city,))
        self.connection.commit()

        print("Deleted successfully")

        cursor.close()

    def update_data(self, quantity, total_amount, order_id):
        cursor = self.connection.cursor()

        query = """
        UPDATE sales_transaction
        SET Quantity = %s,
            TotalAmount = %s
        WHERE OrderID = %s
        """

        cursor.execute(
            query,
            (quantity, total_amount, order_id)
        )

        self.connection.commit()

        print("Updated successfully")

        cursor.close()

    def close_connection(self):
        self.connection.close()
        print("Connection closed")