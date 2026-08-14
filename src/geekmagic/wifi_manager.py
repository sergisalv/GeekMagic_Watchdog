import subprocess


class WifiManager:

    def __init__(self, interface: str, ssid: str):
        self.interface = interface
        self.ssid = ssid

    def connect_to_giftv(self) -> bool:
        try:
            result = subprocess.run(
                [
                    "nmcli",
                    "device",
                    "wifi",
                    "connect",
                    self.ssid,
                    "ifname",
                    self.interface
                ],
                capture_output=True,
                text=True,
                timeout=60
            )

            if result.returncode == 0:
                print(f"Conectado a {self.ssid}")
                return True

            print(
                f"No se pudo conectar a {self.ssid}: "
                f"{result.stderr.strip()}"
            )

            return False

        except subprocess.TimeoutExpired:
            print("Timeout conectando a GIFTV")
            return False

        except Exception as e:
            print(
                f"Error conectando a GIFTV: {e}"
            )
            return False

    def is_giftv_available(self) -> bool:
        try:
            result = subprocess.run(
                [
                    "nmcli",
                    "-t",
                    "-f",
                    "SSID",
                    "device",
                    "wifi",
                    "list",
                    "ifname",
                    self.interface
                ],
                capture_output=True,
                text=True,
                timeout=60
            )

            if result.returncode != 0:
                return False

            networks = result.stdout.splitlines()

            return self.ssid in networks

        except subprocess.TimeoutExpired:
            print("Timeout comprobando GIFTV")
            return False

        except Exception as e:
            print(
                f"Error comprobando disponibilidad de GIFTV: {e}"
            )
            return False

    def disconnect_from_giftv(self) -> bool:
        try:
            result = subprocess.run(
                [
                    "nmcli",
                    "device",
                    "disconnect",
                    self.interface
                ],
                capture_output=True,
                text=True,
                timeout=60
            )

            if result.returncode == 0:
                print("GIFTV desconectada")
                return True

            # Si ya estaba desconectada, no es un error real
            if "is not active" in result.stderr:
                print("wlan0 ya estaba desconectada")
                return True

            print(
                f"No se pudo desconectar wlan0: "
                f"{result.stderr.strip()}"
            )

            return False

        except subprocess.TimeoutExpired:
            print("Timeout desconectando wlan0")
            return False

        except Exception as e:
            print(
                f"Error desconectando wlan0: {e}"
            )
            return False