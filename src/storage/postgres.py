import psycopg2


class PostgresDB:
    def __init__(
        self,
        dbname="data_pipeline",
        user="shubodeepkumardas",
        password="postgres",
        host="localhost",
        port="5432",
    ):
        self.conn = psycopg2.connect(
            dbname=dbname,
            user=user,
            password=password,
            host=host,
            port=port,
        )

        self.cursor = self.conn.cursor()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS papers(
            id SERIAL PRIMARY KEY,
            title TEXT,
            company TEXT,
            category TEXT,
            summary TEXT
        );
        """)
        self.conn.commit()

    def insert_record(self, data):
        self.cursor.execute("""
        INSERT INTO papers(title, company, category, summary)
        VALUES (%s,%s,%s,%s)
        """, (
            data.get("title"),
            data.get("company"),
            data.get("category"),
            data.get("summary"),
        ))
        self.conn.commit()

    def close(self):
        self.cursor.close()
        self.conn.close()