# Atividade Somativa 2
# Autor: Alice Fernanda Solid Nardelli

import dht
import machine
import time
import wifi_lib
import urequests

# Config Wi-Fi
SSID = "NOME_DA_SUA_REDE"
SENHA = "SENHA_DA_SUA_REDE"

# Chave do ThingSpeak
API_KEY = "SUA_CHAVE_DE_ESCRITA_THINGSPEAK"

# Pinos
PIN_SENSOR = 25
PIN_RELE = 27

# Objetos
sensor = dht.DHT11(machine.Pin(PIN_SENSOR))
rele = machine.Pin(PIN_RELE, machine.Pin.OUT)

# Conecta Wi-Fi
ok, ifcfg = wifi_lib.conecta(SSID, SENHA)
if ok:
    print("Conectado! IP:", ifcfg[0])
else:
    print("Falha na conexão Wi-Fi!")

# Envia para ThingSpeak
def envia_thingspeak(temp, umid):
    try:
        url = "http://api.thingspeak.com/update?api_key={}&field1={}&field2={}".format(API_KEY, temp, umid)
        resposta = urequests.get(url)
        print("ThingSpeak:", resposta.status_code, resposta.text)
        resposta.close()
    except Exception as e:
        print("Erro ao enviar para ThingSpeak:", e)

# Loop principal
while True:
    try:
        sensor.measure()
        temp = sensor.temperature()
        umid = sensor.humidity()
        print("Temp:", temp, "°C | Umid:", umid, "%")

        # Condições do relé
        if temp > 31 or umid > 70:
            rele.on()
            print("Relé: LIGADO")
        else:
            rele.off()
            print("Relé: DESLIGADO")

        # Envia para ThingSpeak
        envia_thingspeak(temp, umid)

    except Exception as e:
        print("Erro:", e)

    time.sleep(15)
