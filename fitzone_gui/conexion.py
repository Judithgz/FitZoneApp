from mysql.connector import pooling
from mysql.connector import  Error

class Conexion:
    DATABASE = 'fitzone_db'
    USERNAME = 'root'
    PASSWORD = ''
    DB_PORT = '3306'
    HOST = 'localhost'
    POOL_SIZE = 5
    POOL_NAME = 'zonafit_pool'
    pool = None

    @classmethod
    def obtener_pool(cls):
        if cls.pool is None: # Se crea el objeto pool
            try:
                cls.pool = pooling.MySQLConnectionPool(
                    pool_name=cls.POOL_NAME,
                    pool_size=cls.POOL_SIZE,
                    host=cls.HOST,
                    port=cls.DB_PORT,
                    database=cls.DATABASE,
                    user=cls.USERNAME,
                    password=cls.PASSWORD
                )
                return cls.pool
            except Error as e:
                print(f'Ocurrio un error al obtener pool: {e}')
        else:
            return cls.pool


    @classmethod
    def obtener_conexion(cls):
        return cls.obtener_pool().get_connection()

    @classmethod
    def cerrar_conexion(cls, conexion):
        conexion.close()


#Pruebas
#if __name__ == '__main__':
 #   pool = Conexion.obtener_pool()
  #  print(pool)

   # conexion1 = Conexion.obtener_conexion()
    #print(conexion1)
    #Conexion.cerrar_conexion(conexion1)
    #print('Conexión finalizada')