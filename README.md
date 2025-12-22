# 🏎️ Controle de Volante Invisível com OpenCV + MediaPipe

Este projeto implementa um sistema de **controle por gestos das mãos** para pilotar veículos no jogo **GTA San Andreas** (ou qualquer outro jogo que utilize as teclas `W`, `S`, `A`, `D`).  
A ideia é simular um **volante invisível**: os movimentos das mãos são capturados pela webcam, processados com **MediaPipe** e **OpenCV**, e convertidos em comandos de teclado.

---

## 🚀 Funcionalidades

- Detecta **duas mãos** usando MediaPipe.
- Calcula:
  - **Ângulo** entre as mãos → virar esquerda/direita.
  - **Distância** entre as mãos → acelerar ou dar ré.
- **Calibração inicial**: define posição neutra das mãos para maior precisão.
- Exibe **feedback visual** no vídeo e imprime os comandos no terminal.
- Envia comandos de teclado (`W`, `S`, `A`, `D`) para controlar o carro no jogo.

---

## 🛠️ Tecnologias utilizadas

- [Python 3.9+](https://www.python.org/)
- [OpenCV](https://opencv.org/) → captura e exibição de vídeo.
- [MediaPipe](https://developers.google.com/mediapipe) → detecção das mãos.
- [keyboard](https://pypi.org/project/keyboard/) → simulação de teclas no sistema.

---

## 📦 Instalação

Clone o repositório e instale as dependências:

```bash
git clone https://github.com/matheuskbraga/steering-wheel.git
cd seu-repo

pip install -r requirements.txt
```

---

## ▶️ Como usar

- Conecte uma **webcam** ao computador.  
- Execute o script principal:

```bash
python game_controller.py
```

- Pressione ESC para encerrar o programa.



