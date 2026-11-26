let formulario= document.querySelector("form");

async function cargar_opciones(endpoint, listaId) {
    const respuesta = await fetch(`http://127.0.0.1:8000/${endpoint}`);
    const datos = await respuesta.json();
    console.log(datos);

    const lista = document.getElementById(listaId);
    console.log(lista);

    datos.forEach(function(dato) {
        const opcion = document.createElement("option");
        opcion.value = dato[1];
        lista.appendChild(opcion);
    });
}
cargar_opciones("canchas", "lista_canchas");
cargar_opciones("pagadores", "lista_pagadores");

formulario.addEventListener("submit",async function(event){
    event.preventDefault();
    const fecha= document.getElementById("fecha").value;
    const cancha= document.getElementById("cancha").value;
    const precio= document.getElementById("precio").value;
    const pago= document.querySelector("input[name='pagos']:checked");
    const quienPago= document.getElementById("quien-pago").value;

    const gasto={
        fecha: fecha,
        cancha: cancha,
        precio: pago.value==="Yo" ? precio:null,
        pague: pago.value === "Yo",
        quienPago: pago.value==="Me pagaron"? quienPago:null
    };

    const respuesta = await fetch('http://127.0.0.1:8000/partidos',{
        method:'POST',
        headers:{'Content-type':'application/json'},
        body:JSON.stringify(gasto)
    })
    if (respuesta.ok){
        alert("Listo, partido guardado")
        formulario.reset()
    } else{
        alert("Hubo un error al guardar el partido")
    }
})