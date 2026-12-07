# Cómo contribuir a BikeSafe

¡Gracias por tu interés! Toda ayuda es bienvenida: reportes de errores, ideas, mejoras al firmware, a la carcasa 3D o a la documentación.

## Antes de empezar
1. Revisa los [issues abiertos](../../issues) para no duplicar trabajo.
2. Para cambios grandes, abre primero un issue y platiquemos la idea.

## Flujo de trabajo
1. Haz un *fork* del repositorio y crea una rama: `git checkout -b mejora/descripcion-corta`.
2. Copia las configuraciones de ejemplo y pon **tus** datos (nunca los subas):
   ```bash
   cp firmware/esp32/config.example.py  firmware/esp32/config.py
   cp firmware/camara/config.example.py firmware/camara/config.py
   ```
3. Corre las pruebas en tu computadora (no necesitas las placas):
   ```bash
   pip install -r pruebas_pc/requirements.txt
   cd pruebas_pc
   python test_esp32.py && python test_cam.py && python test_telegram.py
   ```
4. Haz commits pequeños con mensajes claros (`fix: ...`, `feat: ...`, `docs: ...`).
5. Abre un *Pull Request* explicando qué cambiaste y cómo lo probaste.

## Reglas importantes
- **Nunca subas** contraseñas de WiFi, tokens de Telegram, `serviceAccountKey.json` ni `clave_mqtt.txt`. El `.gitignore` ya los excluye; no lo quites.
- Mantén la capa HAL (`firmware/esp32/hal/`) como único punto que toca los pines.
- Si agregas un sensor o actuador, agrega también su prueba en `pruebas_pc/`.

Al participar aceptas el [Código de Conducta](CODE_OF_CONDUCT.md).
