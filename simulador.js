"use strict";

const porId = id => document.getElementById(id);
const eventos = porId("eventos");
let estado;
let movimientos;

function registrar(texto) {
    const fila = document.createElement("li");
    fila.textContent = texto;
    eventos.prepend(fila);
    if (eventos.children.length > 6) eventos.lastElementChild.remove();
}

function actualizar() {
    const nombres = { vigilando: "Vigilando", alarma: "Alarma", desarmado: "Desarmado" };
    porId("estado").textContent = nombres[estado];
    porId("estado").dataset.estado = estado;
    porId("sirena").textContent = estado === "alarma" ? "Encendida" : "Apagada";
    porId("camara").textContent = estado === "desarmado" ? "Cerrada" : "Abierta";
    porId("silenciar").disabled = estado !== "alarma";
    porId("movimiento").disabled = estado !== "vigilando";
    porId("guia").textContent = {
        vigilando: "Simula movimiento varias veces para activar la alarma.",
        alarma: "Silencia la sirena o acerca la tarjeta para desarmar.",
        desarmado: "Acerca la tarjeta otra vez para volver a vigilar."
    }[estado];
}

function reiniciar() {
    estado = "vigilando";
    movimientos = 0;
    eventos.replaceChildren();
    registrar("Vigilancia activa.");
    actualizar();
}

porId("movimiento").onclick = () => {
    movimientos++;
    registrar("Movimiento detectado (" + movimientos + " de 4).");
    if (movimientos === 4) {
        estado = "alarma";
        registrar("Alarma activa. Aviso con foto simulado.");
    }
    actualizar();
};
porId("silenciar").onclick = () => {
    estado = "vigilando";
    movimientos = 0;
    registrar("Sirena silenciada. La bici sigue vigilada.");
    actualizar();
};
porId("tarjeta").onclick = () => {
    estado = estado === "desarmado" ? "vigilando" : "desarmado";
    movimientos = 0;
    registrar(estado === "desarmado" ? "Tarjeta reconocida. Cámara cerrada." : "Tarjeta reconocida. Vigilancia activa.");
    actualizar();
};
porId("reiniciar").onclick = reiniciar;
reiniciar();
