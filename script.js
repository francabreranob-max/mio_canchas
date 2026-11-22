let formulario= document.querySelector("form");

let gastos=[];
formulario.addEventListener("submit",function(event){
    event.preventDefault();
    const fecha= document.getElementById("fecha").value;
    const cancha= document.getElementById("cancha").value;
    const precio= document.getElementById("precio").value;
    const pago= document.querySelector("input[name='pagos']:checked");
    const quienPago= document.getElementById("quien-pago").value;

    const gasto={
        fecha: fecha,
        cancha: cancha,
        precio: precio,
        pague: pago.value === "Yo",
        quienPago: quienPago
    };

    gastos.push(gasto);
    console.log(gastos)
})