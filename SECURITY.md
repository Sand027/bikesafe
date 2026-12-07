# Política de seguridad

BikeSafe maneja datos sensibles (fotos, ubicación del dueño y control remoto de la alarma), así que la seguridad nos importa.

## Reportar una vulnerabilidad
**No abras un issue público.** Usa la opción privada de GitHub:
**Security → Report a vulnerability** en este repositorio.

Incluye qué encontraste, cómo reproducirlo y su posible impacto. Respondemos en cuanto podamos.

## Buenas prácticas para quien use el proyecto
- Cambia **todas** las claves de los archivos `config.example.py` antes de usarlo.
- Genera tu propia `MQTT_CLAVE` larga y aleatoria; las órdenes van firmadas con HMAC-SHA256.
- Publica las reglas de [`interfaz/firestore.rules`](interfaz/firestore.rules) en tu proyecto de Firebase.
- Si una clave se filtra, **rótala** de inmediato (Telegram: `/revoke` con @BotFather; Firebase: genera una nueva llave de servicio).
