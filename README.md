# Monitoramento Climático — Temperatura e Umidade IoT

## Sobre o projeto

Este projeto consiste no desenvolvimento de um sistema IoT para monitoramento de temperatura e umidade do ambiente, utilizando um Raspberry Pi Pico WH e um sensor DHT22.

O dispositivo realiza leituras dos dados do ambiente, conecta-se à internet por Wi-Fi e envia as informações para a plataforma ThingSpeak, onde podem ser visualizadas em gráficos.

O projeto foi desenvolvido utilizando MicroPython e testado inicialmente em ambiente de simulação antes da montagem física.

## Componentes utilizados

- Raspberry Pi Pico WH (RP2040 com Wi-Fi)
- Sensor de temperatura e umidade DHT22 (AM2302)
- Protoboard
- Jumpers
- Cabo USB para alimentação e programação

## Conexões do circuito

| Sensor DHT22 | Raspberry Pi Pico WH |
|---|---|
| VCC (+) | 3V3(OUT) |
| DATA (OUT) | GP4 |
| GND (-) | GND |

## Tecnologias e ferramentas

- **MicroPython:** linguagem utilizada para programar o microcontrolador.
- **Thonny IDE:** ambiente utilizado para desenvolver, executar e testar o código.
- **ThingSpeak:** plataforma IoT utilizada para receber e visualizar os dados.
- **Wi-Fi:** comunicação entre o dispositivo e a internet.
- **Wokwi:** ambiente utilizado para simulação do circuito.

## Funcionamento

1. O Raspberry Pi Pico WH inicia o programa MicroPython.
2. O dispositivo estabelece conexão com uma rede Wi-Fi.
3. O sensor DHT22 realiza a leitura da temperatura e da umidade.
4. Os valores são enviados à plataforma ThingSpeak por meio de uma requisição HTTP.
5. A plataforma armazena os dados e atualiza os gráficos.
6. O processo se repete a cada 20 segundos.

## Resultados

O protótipo físico foi montado e testado com sucesso.

Foram realizados testes de leitura do sensor, conexão Wi-Fi e envio de informações para o ThingSpeak. Os gráficos da plataforma demonstraram a atualização dos valores recebidos.

O programa também foi configurado como `main.py` no Raspberry Pi Pico WH, permitindo sua execução automática ao ligar o dispositivo.

## Segurança

As credenciais de Wi-Fi e a chave de escrita (Write API Key) do ThingSpeak são informações privadas e não devem ser compartilhadas publicamente.

Os arquivos disponibilizados neste repositório devem utilizar valores fictícios ou espaços reservados para essas informações.

## Fotos
### Montagem
![Montagem física do projeto IoT](monitoramento-climatico-experimento-fisico.jpg)
---
### Thingspeak
![Montagem física do projeto IoT](chart-do-thingspeak.jpg)

## Autor

Israel Coelho Lichotti

Projeto acadêmico — Análise e Desenvolvimento de Sistemas.
