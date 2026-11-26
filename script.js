let formulario= document.querySelector("form");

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