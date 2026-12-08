
import happybase

try:
    connection = happybase.Connection(
        host='127.0.0.1',
        port=9090,
        timeout=5000
    )

    connection.open()

    print("Connexion HBase réussie !")
    print("Tables disponibles :", connection.tables())

    connection.close()

except Exception as e:
    print("Erreur de connexion :", e)
