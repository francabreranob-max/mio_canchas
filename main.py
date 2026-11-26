from bd import (obtener_canchas,obtener_pagadores,conexion_bd,buscar_si_existe_cancha,buscar_si_existe_pagador,crear_pago,crear_partido)
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/canchas")
def mostrar_canchas():
    conexion=conexion_bd()
    datos=obtener_canchas(conexion)
    conexion.close()
    return datos

@app.get("/pagadores")
def mostrar_pagadores():
    conexion=conexion_bd()
    datos=obtener_pagadores(conexion)
    conexion.close()
    return datos

@app.post("/partidos")
def subir_partidos(datos: dict):
    fecha=datos["fecha"]
    cancha=datos["cancha"]
    precio=datos["precio"]
    pague=datos["pague"]
    quienPago=datos["quienPago"]

    conexion=conexion_bd()
    id_cancha=buscar_si_existe_cancha(conexion,cancha)
    if pague is True:
        id_pagador=None
        id_pago=crear_pago(conexion,pague,precio)
    else:
        id_pagador=buscar_si_existe_pagador(conexion,quienPago)
        id_pago=crear_pago(conexion,pague,None)

    partido=crear_partido(conexion,fecha,id_cancha,id_pago,id_pagador)
    
    conexion.close()
    return {
        "mensaje":"partido guardado correctamente",
        "id_partido":partido
    }