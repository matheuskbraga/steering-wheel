import cv2
import mediapipe as mp
from pynput.keyboard import Key, Controller
import time

# Inicializa MediaPipe e OpenCV
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

# Inicializa controle de teclado
keyboard = Controller()

# Função para contar dedos levantados
def contar_dedos(hand_landmarks):
    dedos = []

    # Dedo polegar (comparando a direção)
    if hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP].x < hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_IP].x:
        dedos.append(1)
    else:
        dedos.append(0)

    # Outros dedos (vertical)
    for id in [mp_hands.HandLandmark.INDEX_FINGER_TIP,
               mp_hands.HandLandmark.MIDDLE_FINGER_TIP,
               mp_hands.HandLandmark.RING_FINGER_TIP,
               mp_hands.HandLandmark.PINKY_TIP]:
        if hand_landmarks.landmark[id].y < hand_landmarks.landmark[id - 2].y:
            dedos.append(1)
        else:
            dedos.append(0)

    return dedos

# Função para detectar inclinação da mão
def detectar_direcao(hand_landmarks):
    wrist = hand_landmarks.landmark[mp_hands.HandLandmark.WRIST]
    index_mcp = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_MCP]

    deslocamento = index_mcp.x - wrist.x

    if deslocamento > 0.1:
        return "direita"
    elif deslocamento < -0.1:
        return "esquerda"
    else:
        return "centro"

# Função para soltar todas as teclas
def soltar_teclas():
    for tecla in ['w', 's', 'a', 'd']:
        keyboard.release(tecla)

# Inicializa webcam
cap = cv2.VideoCapture(0)
ultima_acao = ""
tempo_ultimo_comando = time.time()

print("[INFO] Sistema iniciado. Mostre sua mão à câmera.")

while True:
    sucesso, frame = cap.read()
    frame = cv2.flip(frame, 1)
    img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    resultado = hands.process(img_rgb)

    if resultado.multi_hand_landmarks:
        for handLms in resultado.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

            dedos = contar_dedos(handLms)
            total_dedos = sum(dedos)
            direcao = detectar_direcao(handLms)

            soltar_teclas()

            if total_dedos == 5:
                keyboard.press('w')
                ultima_acao = "acelerando"
            elif total_dedos == 0:
                keyboard.press('s')
                ultima_acao = "freando"
            else:
                ultima_acao = "neutro"

            if direcao == "esquerda":
                keyboard.press('a')
                ultima_acao += " + virando esquerda"
            elif direcao == "direita":
                keyboard.press('d')
                ultima_acao += " + virando direita"

            tempo_ultimo_comando = time.time()

    elif time.time() - tempo_ultimo_comando > 1:
        soltar_teclas()
        ultima_acao = "sem comando"

    cv2.putText(frame, f"Ação: {ultima_acao}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX,
                1, (255, 255, 0), 2)
    cv2.imshow("Controle por Gestos - GTA", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Libera recursos
cap.release()
cv2.destroyAllWindows()
soltar_teclas()