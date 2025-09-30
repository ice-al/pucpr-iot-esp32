import network
import time

def conecta(SSID, PASSWORD):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        wlan.connect(SSID, PASSWORD)
        tentativas = 0
        while not wlan.isconnected() and tentativas < 10:
            print("Tentando conectar...")
            time.sleep(1)
            tentativas += 1
    return wlan.isconnected(), wlan.ifconfig()
