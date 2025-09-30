# Fundamentos de Internet das Coisas

Disciplina do curso de Análise e Desenvolvimento de Sistemas da PUCPR (2025/2). Projetos com ESP32 e MicroPython.

## Atividade Somativa 1: primeiros passos com o ESP32

Instalação da IDE Thonny, uso do console MicroPython no ESP32 e leitura de temperatura e umidade com o sensor DHT11. Registro com capturas de tela de cada etapa:

- [somativa-1-configuracao-esp32/configuracao-esp32.pdf](somativa-1-configuracao-esp32/configuracao-esp32.pdf)

## Atividade Somativa 2: monitoramento e controle inteligente de ambiente

O ESP32 lê temperatura e umidade (DHT11) a cada 15 segundos, aciona um relé quando a temperatura passa de 31 °C ou a umidade passa de 70% e envia as leituras para o ThingSpeak.

- Código: [somativa-2-monitoramento](somativa-2-monitoramento) (`s2.py` é o programa principal; `wifi_lib.py` faz a conexão Wi-Fi)
- Antes de rodar, preencha em `s2.py` o nome e a senha da sua rede Wi-Fi e a sua chave de escrita do ThingSpeak.
- Ligações: DHT11 no pino 25 e relé no pino 27.
- Vídeo da entrega: https://youtu.be/7366ehSpneo
