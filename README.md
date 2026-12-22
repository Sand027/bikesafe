<img src="demo/bikesafe.png" width="76" height="76" alt="">

# BikeSafe

Alarma para bicicletas con dos placas ESP32. Si alguien mueve la bici, el sistema distingue un toque aislado de varios movimientos seguidos. Puede activar la sirena y enviar una fotografía por Telegram.

[![Bicicleta con la alarma instalada, aviso en el teléfono y desarmado con tarjeta RFID](media/bikesafe.webp)](https://youtu.be/apiuT5FEq6o)

**[Abrir la demo interactiva](https://sand027.github.io/bikesafe/)** · [Ver el video completo](https://youtu.be/apiuT5FEq6o) · [Consultar el circuito](docs/TECNICA.md#hardware) · [Descargar la carcasa 3D](hardware/carcasa-3d/)

## Ejecuta el panel en tu equipo

Desde la raíz del repositorio, con Python 3 instalado, inicia un servidor local.

~~~sh
python -m http.server 8000 --bind 127.0.0.1 --directory interfaz
~~~

Abre [el panel de demostración](http://127.0.0.1:8000/?demo=1) y pulsa **Simular movimiento repetido**. El estado cambia de *Vigilando* a *Alarma*. Prueba las dos respuestas.

- **Silenciar** detiene la sirena y mantiene la vigilancia.
- **Desarmar** pide confirmación y cierra el obturador de la cámara. Pulsa **Armar** para repetir la prueba.

La simulación usa datos de ejemplo. Puedes probarla sin configurar Firebase, Telegram ni un broker MQTT.

## Qué funciona sin conexión

La ESP32 principal lee los sensores, reconoce tarjetas RFID y controla la sirena. La segunda placa toma las fotos y gestiona Telegram. La bicicleta sigue vigilada aunque se apague la computadora.

| Si falta… | Qué cambia |
| --- | --- |
| Internet | La alarma local sigue activa. La cámara reintenta los avisos pendientes al reconectar. La cola se guarda en la cámara y se recupera al reiniciar. Su capacidad es limitada. |
| Servidor Python | Se detienen la detección de personas con YOLOv5, la sincronización con Firestore y los comandos desde el panel. |
| Energía | El dispositivo deja de vigilar. La caja se monta en el cuadro y la bicicleta necesita su propio candado. |

**Estado del prototipo.** El montaje usa protoboard. Para uso prolongado queda pendiente validar una placa soldada frente a la vibración. [Plan de montaje](docs/SOLDADURA.md)

## Para construirlo o modificarlo

| Componente | Código y documentación |
| --- | --- |
| Sensores, RFID y sirena | [Firmware ESP32](firmware/esp32/) · [Máquina de estados](docs/TECNICA.md#máquina-de-estados) |
| Cámara y avisos | [Firmware Freenove](firmware/camara/) · [Bot de Telegram](interfaz/bot-telegram.md) |
| Detección y registro | [Servidor Python](servidor/) · [Panel web](interfaz/) |
| Instalación | [Guía técnica](docs/TECNICA.md#cómo-ejecutar-el-sistema-completo) · [Pruebas sin placas](pruebas_pc/LEEME.md) |

El panel muestra cuándo MQTT acepta la orden y cuándo la ESP32 confirma que la procesó. Para una foto, la confirmación indica que la ESP32 hizo la solicitud a la cámara. La entrega se consulta en Telegram.

## Equipo

Proyecto de Sistemas Programables, TecNM campus León, agosto–diciembre de 2026. Equipo 13, con la Mtra. Tapia.

- [Oscar Sandoval Cabrera](https://github.com/Sand027) desarrolló el firmware, el servidor Python, la integración con Firebase y el panel web.
- [Diego Josué Talamantes Santiago](https://github.com/josuegoku2203-creator) trabajó en la electrónica, la carcasa, el montaje y la documentación.

[Reporte final](docs/BikeSafe_Reporte_final.pdf) · [Memoria técnica](docs/TECNICA.md) · [Revisiones del curso](docs/REVISION.md) · [Contribuir](CONTRIBUTING.md) · [Seguridad](SECURITY.md) · [Licencia](LICENSE)
