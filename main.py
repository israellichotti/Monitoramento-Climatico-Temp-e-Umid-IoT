
import network
import time
import socket
import dht
from machine import Pin

# CONFIGURACOES DO WIFI
SSID = "SEU_WIFI"
SENHA = "SUA_SENHA"

# CONFIGURACAO DO THINGSPEAK
API_KEY = "SUA_WRITE_API_KEY"
HOST = "api.thingspeak.com"

# SENSOR DHT22 NO PINO GP4
sensor = dht.DHT22(Pin(4))

# CONECTAR AO WIFI
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(SSID, SENHA)

print("Conectando ao Wi-Fi...")

while not wifi.isconnected():
    time.sleep(1)
    print("Aguardando conexao...")

print("Wi-Fi conectado!")
print("Endereco IP:", wifi.ifconfig()[0])

# ENVIO DOS DADOS AO THINGSPEAK
while True:
    try:
        sensor.measure()

        temperatura = sensor.temperature()
        umidade = sensor.humidity()

        print("Temperatura:", temperatura, "C")
        print("Umidade:", umidade, "%")

        caminho = "/update?api_key=" + API_KEY
        caminho += "&field1=" + str(temperatura)
        caminho += "&field2=" + str(umidade)

        endereco = socket.getaddrinfo(HOST, 80)[0][-1]
        conexao = socket.socket()
        conexao.connect(endereco)

        requisicao = (
            "GET " + caminho + " HTTP/1.0\r\n"
            "Host: " + HOST + "\r\n"
            "Connection: close\r\n\r\n"
        )

        conexao.send(requisicao.encode())

        resposta = conexao.recv(512)
        conexao.close()

        print("Resposta do ThingSpeak:")
        print(resposta.decode())

    except Exception as erro:
        print("Erro:", erro)

    print("Aguardando 20 segundos...")
    time.sleep(20)
