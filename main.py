import os

from dotenv import load_dotenv

from src.geekmagic.geekmagic_client import GeekMagicClient
from src.geekmagic.geekmagic_watchdog import GeekMagicWatchdog
from src.geekmagic.wifi_manager import WifiManager


def main():

    load_dotenv()

    geekmagic_ip = os.getenv("GEEKMAGIC_IP")
    geekmagic_ap_ip = os.getenv("GEEKMAGIC_AP_IP")

    wifi_ssid = os.getenv("WIFI_SSID")
    wifi_password = os.getenv("WIFI_PASSWORD")

    wifi_interface = os.getenv("WIFI_INTERFACE")
    geekmagic_ap_ssid = os.getenv("GEEKMAGIC_AP_SSID")

    client = GeekMagicClient(
        ip=geekmagic_ip,
        ap_ip=geekmagic_ap_ip
    )

    wifi_manager = WifiManager(
        interface=wifi_interface,
        ssid=geekmagic_ap_ssid
    )

    watchdog = GeekMagicWatchdog(
        client=client,
        wifi_manager=wifi_manager,
        ssid=wifi_ssid,
        password=wifi_password
    )

    watchdog.run()


if __name__ == "__main__":
    main()