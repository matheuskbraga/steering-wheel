import cv2
import mediapipe as mp
import math
import keyboard

mp_hands = mp.solutions.hands

def distancia(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def calcular_angulo(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    return math.degrees(math.atan2(dy, dx))

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

angulo_neutro = None
dist_neutra = None
calibrado = False

with mp_hands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
) as hands:

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        small = cv2.resize(rgb, (320, 240))
        results = hands.process(small)

        pontos_maos = []
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                x = int(hand_landmarks.landmark[9].x * frame.shape[1])
                y = int(hand_landmarks.landmark[9].y * frame.shape[0])
                pontos_maos.append((x, y))

        comando = "Aguardando mãos..."
        if len(pontos_maos) == 2:
            p1, p2 = pontos_maos
            angulo = calcular_angulo(p1, p2)
            dist = distancia(p1, p2)

            if not calibrado:
                angulo_neutro = angulo
                dist_neutra = dist
                calibrado = True
                comando = "Calibrado! Mantenha mãos na posição neutra."
                print(comando)
            else:
                angulo_relativo = angulo - angulo_neutro
                dist_relativa = dist - dist_neutra

                if dist_relativa > 50:
                    comando = "Acelerar"
                    keyboard.press("w"); keyboard.release("s")
                elif dist_relativa < -50:
                    comando = "Ré"
                    keyboard.press("s"); keyboard.release("w")
                else:
                    comando = "Neutro"
                    keyboard.release("w"); keyboard.release("s")

                if angulo_relativo > 20:
                    comando += " | Direita"
                    keyboard.press("d"); keyboard.release("a")
                elif angulo_relativo < -20:
                    comando += " | Esquerda"
                    keyboard.press("a"); keyboard.release("d")
                else:
                    comando += " | Reto"
                    keyboard.release("a"); keyboard.release("d")

                # Mostra no terminal também
                print(comando)

        cv2.putText(frame, comando, (30, 50), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 255, 255), 2)
        cv2.imshow("Controle com as mãos - Volante invisivel", frame)

        if cv2.waitKey(5) & 0xFF == 27:
            break

cap.release()
cv2.destroyAllWindows()
