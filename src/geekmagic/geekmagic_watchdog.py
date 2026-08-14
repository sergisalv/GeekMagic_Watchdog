import time


class GeekMagicWatchdog:

    CONNECTED_INTERVAL = 120  # 2 minutos

    def __init__(
        self,
        client,
        wifi_manager,
        ssid,
        password
    ):
        self.client = client
        self.wifi_manager = wifi_manager
        self.ssid = ssid
        self.password = password

    def run(self):

        print("GeekMagic Watchdog iniciado")

        while True:

            # =====================================
            # GEEKMAGIC FUNCIONANDO
            # =====================================

            if self.client.is_alive():

                print("GeekMagic OK")

                time.sleep(self.CONNECTED_INTERVAL)

                continue

            # =====================================
            # GEEKMAGIC CAÍDA
            # =====================================

            print("GeekMagic no responde")

            print("Conectando a GIFTV...")

            if not self.wifi_manager.connect_to_giftv():

                print("No se pudo conectar a GIFTV")

                time.sleep(30)

                continue

            print("GIFTV conectada")

            # =====================================
            # RECONECTAR GEEKMAGIC
            # =====================================

            if self.client.reconnect(
                self.ssid,
                self.password,
                self.wifi_manager
            ):

                print("GeekMagic reconectada")

            else:

                print(
                    "No se pudo reconectar la GeekMagic"
                )

            # =====================================
            # DESCONECTAR GIFTV
            # =====================================

            print("Desconectando GIFTV...")

            self.wifi_manager.disconnect_from_giftv()

            print("GIFTV desconectada")

            # Volvemos inmediatamente al principio