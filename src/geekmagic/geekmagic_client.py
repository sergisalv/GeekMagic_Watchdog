import time

import requests


class GeekMagicClient:

    MAX_RETRIES = 10
    RETRY_INTERVAL = 60
    REBOOT_DELAY = 60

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

    def reconnect(
        self,
        ssid: str,
        password: str,
        wifi_manager
    ) -> bool:

        for attempt in range(1, self.MAX_RETRIES + 1):

            # =====================================
            # ENVIAR CONFIGURACIÓN WIFI
            # =====================================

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

                if response.status_code != 200:
                    print(
                        f"Error: HTTP {response.status_code}"
                    )
                    continue

                print(
                    "Configuración enviada correctamente"
                )

            except requests.RequestException:
                print(
                    "Error enviando configuración WiFi"
                )
                continue

            # =====================================
            # ESPERAR ANTES DEL REINICIO
            # =====================================

            print(
                f"Esperando {self.REBOOT_DELAY} segundos "
                "antes de reiniciar GeekMagic..."
            )

            time.sleep(self.REBOOT_DELAY)

            # =====================================
            # REINICIAR GEEKMAGIC
            # =====================================

            print("Reiniciando GeekMagic...")

            try:
                requests.get(
                    f"http://{self.ap_ip}/set?reboot=1",
                    timeout=5
                )

            except requests.RequestException:
                # Es normal que la GeekMagic cierre
                # la conexión al comenzar el reinicio.
                print("GeekMagic reiniciándose...")

            # =====================================
            # ESPERAR A QUE TERMINE EL REINICIO
            # =====================================

            print(
                f"Esperando {self.RETRY_INTERVAL} segundos "
                "para comprobar la conexión..."
            )

            time.sleep(self.RETRY_INTERVAL)

            # =====================================
            # COMPROBAR GEEKMAGIC
            # =====================================

            if self.is_alive():

                print(
                    "GeekMagic reconectada correctamente"
                )

                return True

            print(
                "GeekMagic todavía no está conectada"
            )

            # =====================================
            # COMPROBAR GIFTV
            # =====================================

            if wifi_manager.is_giftv_available():

                print(
                    "GIFTV sigue disponible. "
                    "Se volverán a enviar las credenciales."
                )

            else:

                print(
                    "GIFTV ya no está disponible. "
                    "Esperando a que GeekMagic se conecte..."
                )

        print(
            "No se pudo reconectar la GeekMagic"
        )

        return False