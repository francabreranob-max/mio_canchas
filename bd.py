import mysql.connector

def conexion_bd():
    host='localhost'
    usuario='root'
    contraseña=''
    database='futbol'
    conexion=mysql.connector.connect(host=host,user=usuario,password=contraseña,database=database)
    return conexion

def obtener_canchas(conexion):
    cursor= conexion.cursor()
    consulta="SELECT * FROM cancha"
    cursor.execute(consulta)
    datos=cursor.fetchall()
    cursor.close()
    return datos

def obtener_pagadores(conexion):
    cursor=conexion.cursor()
    consulta="SELECT * FROM pagador"
    cursor.execute(consulta)
    datos=cursor.fetchall()
    cursor.close()
    return datos

def obtener_id_cancha(conexion,nombre):
    cursor=conexion.cursor()
    consulta="SELECT id FROM cancha WHERE nombre=%s"
    cursor.execute(consulta,(nombre,))
    dato=cursor.fetchone()
    cursor.close()
    if dato:
        return dato[0]
    return None

def crear_cancha(conexion,nombre):
    cursor=conexion.cursor()
    consulta="INSERT INTO cancha (nombre) VALUES(%s)"
    cursor.execute(consulta,(nombre,))
    conexion.commit()
    nuevo_id=cursor.lastrowid
    cursor.close()
    return nuevo_id

def buscar_si_existe_cancha(conexion,nombre):
    cancha_id=obtener_id_cancha(conexion,nombre)
    if cancha_id:
        return cancha_id
    nuevo_id=crear_cancha(conexion,nombre)
    return nuevo_id

def obtener_id_pagador(conexion,nombre):
    cursor=conexion.cursor()
    consulta="SELECT id FROM pagador WHERE nombre=%s"
    cursor.execute(consulta,(nombre,))
    dato=cursor.fetchone()
    cursor.close()
    if dato:
        return dato[0]
    return None

def crear_pagador(conexion,nombre):
    cursor=conexion.cursor()
    consulta="INSERT INTO pagador(nombre) VALUES(%s)"
    cursor.execute(consulta,(nombre,))
    conexion.commit()
    nuevo_id=cursor.lastrowid
    cursor.close()
    return nuevo_id

def buscar_si_existe_pagador(conexion,nombre):
    pagador_id=obtener_id_pagador(conexion,nombre)
    if pagador_id is not None:
        return pagador_id
    nuevo_id=crear_pagador(conexion,nombre)
    return nuevo_id

def crear_pago(conexion,pague_yo,gasto):
    cursor=conexion.cursor()
    consulta="INSERT INTO pago(pague_yo,gasto) VALUES(%s,%s)"
    cursor.execute(consulta,(pague_yo,gasto))
    conexion.commit()
    nuevo_id=cursor.lastrowid
    cursor.close()
    return nuevo_id

def crear_partido(conexion,fecha,idCancha,idPago,idPagador):
    cursor=conexion.cursor()
    consulta="INSERT INTO partido(fecha,id_cancha,id_pago,id_pagador) VALUES (%s,%s,%s,%s)"
    cursor.execute(consulta,(fecha,idCancha,idPago,idPagador))
    conexion.commit()
    nuevo_id=cursor.lastrowid
    cursor.close()
    return nuevo_id