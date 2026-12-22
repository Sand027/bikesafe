"""Pruebas sin broker, placas ni credenciales. Ejecutar desde pruebas_pc."""
import sys
import threading
import unittest
from datetime import datetime, timezone, timedelta
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "servidor"))
import mqtt_bridge as bridge
import nube


class Comandos(unittest.TestCase):
    def setUp(self):
        self.s = bridge.Servidor.__new__(bridge.Servidor)
        self.s.cliente = Mock()
        self.s.nube = Mock()
        self.s.lectura = {"estado": "VIGILANDO"}
        self.s._vistos = set()
        self.s._turno = threading.Lock()
        self.s._turno_ack = threading.Lock()
        self.s._esperando_ack = {}
        self.s._contador = 0
        self.cmd = dict(cmd="foto", estado="pendiente", creado=datetime.now(timezone.utc))

    def test_sin_conexion(self):
        self.s.cliente.publish.return_value.rc = bridge.mqtt.MQTT_ERR_NO_CONN
        self.s.al_llegar_comando("a", self.cmd)
        self.assertEqual(self.s.nube.marcar_comando.call_args.args[1], "fallido")
        self.s.nube.guardar_evento.assert_not_called()

    def test_error_de_transporte(self):
        self.s.cliente.publish.side_effect = OSError()
        self.s.al_llegar_comando("a", self.cmd)
        self.assertEqual(self.s.nube.marcar_comando.call_args.args[1], "fallido")

    def test_no_repite(self):
        self.s.cliente.publish.return_value.rc = bridge.mqtt.MQTT_ERR_SUCCESS
        for _ in range(2):
            self.s.al_llegar_comando("a", self.cmd)
        self.s.cliente.publish.assert_called_once()
        self.assertEqual(self.s.nube.marcar_comando.call_args.args[1], "enviado")

    def test_confirmacion_vinculada_a_la_solicitud(self):
        with patch.object(bridge.cfg, "MQTT_CLAVE", "clave-ficticia-local"):
            self.s.cliente.publish.return_value.rc = bridge.mqtt.MQTT_ERR_SUCCESS
            self.s.al_llegar_comando("doc", self.cmd)
            token = next(iter(self.s._esperando_ack))
            msg = bridge.firma.firmar(bridge.cfg.MQTT_CLAVE, token + "|solicitado", 1)
            self.s.procesar_confirmacion(msg)
            self.assertEqual(self.s.nube.marcar_comando.call_args.args[:2], ("doc", "solicitado"))
            self.s.procesar_confirmacion(msg)
            self.assertEqual(self.s.nube.marcar_comando.call_count, 2)

    def test_confirmacion_caducada_mantiene_envio_sin_confirmar(self):
        with patch.object(bridge.cfg, "MQTT_CLAVE", "clave-ficticia-local"):
            self.s.cliente.publish.return_value.rc = bridge.mqtt.MQTT_ERR_SUCCESS
            self.s.al_llegar_comando("doc", self.cmd)
            token = next(iter(self.s._esperando_ack))
            msg = bridge.firma.firmar(bridge.cfg.MQTT_CLAVE, token + "|ejecutado", 1)
            with patch.object(bridge.time, "monotonic", return_value=self.s._esperando_ack[token][1] + 1):
                self.s.procesar_confirmacion(msg)
            self.assertEqual(self.s.nube.marcar_comando.call_count, 1)

    def test_caducado(self):
        self.cmd["creado"] -= timedelta(seconds=bridge.cfg.COMANDO_CADUCA_S + 1)
        self.s.al_llegar_comando("a", self.cmd)
        self.s.cliente.publish.assert_not_called()
        self.assertEqual(self.s.nube.marcar_comando.call_args.args[1], "caducado")

    def test_cambio_de_estado_sin_esperar_al_historial(self):
        self.s._ultima_lectura = 0
        self.s._ultimo_estado_panel = None
        with patch.object(bridge.time, "time", return_value=1000):
            self.s._guardar_lectura_si_toca()
            self.s.lectura.update(estado="DESARMADO", obturador="TAPADA")
            self.s._guardar_lectura_si_toca()
            self.s._guardar_lectura_si_toca()
        self.s.nube.guardar_lectura.assert_called_once()
        self.assertEqual(self.s.nube.actualizar_estado.call_count, 2)
        self.assertEqual(self.s.nube.actualizar_estado.call_args.args[0]["obturador"], "TAPADA")

    def test_registros_simultaneos(self):
        n = nube.Nube.__new__(nube.Nube)
        n.db = True
        n.raiz = Mock()
        doc = n.raiz.collection.return_value.document
        docs = [Mock(), Mock()]
        doc.side_effect = docs
        with patch.object(nube, "_ahora", return_value=self.cmd["creado"]):
            for texto in ("primera", "segunda"):
                n._agregar("alertas", {"texto": texto})
        self.assertEqual([c.args for c in doc.call_args_list], [(), ()])
        self.assertEqual([d.set.call_args.args[0]["texto"] for d in docs], ["primera", "segunda"])


if __name__ == "__main__":
    unittest.main()
