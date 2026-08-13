import time
import requests


class GeekMagicClient:

    RETRY_INTERVAL = 60  # 1 minuto
    MAX_RETRIES = 10

    def __init__(self, ip: str, ap_ip: str):
        self.ip = ip
        self.ap_ip = ap_ip

    def is_alive(self) -> bool:
        try:
            response = requests.get(
                f"http://{self.ip}",
                timeout=5
            )

            return response.status_code == 200

        except requests.RequestException:
            return False

    def reconnect(self, ssid: str, password: str) -> bool:

        for attempt in range(1, self.MAX_RETRIES + 1):

            print(
                f"Enviando configuración WiFi "
                f"(intento {attempt}/{self.MAX_RETRIES})..."
            )

            try:
                url = (
                    f"http://{self.ap_ip}/wifisave"
                    f"?s={requests.utils.quote(ssid)}"
                    f"&p={requests.utils.quote(password)}"
                )

                response = requests.get(
                    url,
                    timeout=5
                )

                if response.status_code == 200:
                    print("Configuración enviada correctamente")
                else:
                    print(
                        f"Error: HTTP {response.status_code}"
                    )

            except requests.RequestException:
                print("Error enviando configuración WiFi")

            print(
                f"Esperando {self.RETRY_INTERVAL} segundos "
                "para comprobar la conexión..."
            )

            time.sleep(self.RETRY_INTERVAL)

            if self.is_alive():
                print("GeekMagic reconectada correctamente")
                return True

            print("GeekMagic todavía no está conectada")

        print("No se pudo reconectar la GeekMagic")

        return False