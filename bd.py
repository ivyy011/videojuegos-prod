
import os
import pymysql
from urllib.parse import urlparse, unquote

def obtener_conexion():
    database_url = os.environ.get("DATABASE_URL")

    if database_url:
        url = urlparse(database_url)

        return pymysql.connect(
            host=url.hostname,
            port=url.port or 3306,
            user=unquote(url.username),
            password=unquote(url.password),
            db=url.path.lstrip("/")
        )

    return pymysql.connect(
        host="localhost",
        user="root",
        password=os.environ["MYSQL_PASSWORD"],
        db="juegos_test" if os.environ.get("FLASK_TESTING") == "1" else "juegos"
    )
