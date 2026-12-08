from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_stazioni():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM stazione")
        result = [Stazione(**row) for row in cursor]
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_tratte(anno):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id_stazione1, id_stazione2
                   FROM tratta
                   WHERE anno <= %s"""
        cursor.execute(query, (anno,))
        result = [(row["id_stazione1"], row["id_stazione2"]) for row in cursor]
        cursor.close()
        conn.close()
        return result
