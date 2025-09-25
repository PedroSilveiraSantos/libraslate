import cv2
import mediapipe as mp
import numpy as np
import config

class HandLandmarksProcessor:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(**config.MEDIAPIPE_CONFIG)

    def process_frame(self, frame):
        """Processa um frame e retorna os landmarks detectados"""
        frame.flags.writeable = False
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        return results

    def create_landmarks_image(self, results):
        """Cria uma imagem 96x96 com landmarks centralizados"""
        if not results.multi_hand_landmarks:
            return None

        hand_landmarks = results.multi_hand_landmarks[0]

        # Verifica se é mão direita (para espelhar se necessário)
        is_right_hand = self._is_right_hand(results)

        # Extrai coordenadas
        xs = [landmark.x for landmark in hand_landmarks.landmark]
        ys = [landmark.y for landmark in hand_landmarks.landmark]

        # Calcula bounding box e centro
        x_min, x_max = min(xs), max(xs)
        y_min, y_max = min(ys), max(ys)
        center_x, center_y = (x_min + x_max) / 2, (y_min + y_max) / 2
        hand_width, hand_height = x_max - x_min, y_max - y_min

        # Calcula escala
        target_size = config.TARGET_SIZE_RATIO * config.IMAGE_SIZE
        scale_x = target_size / hand_width if hand_width > 0 else 1
        scale_y = target_size / hand_height if hand_height > 0 else 1
        scale = min(scale_x, scale_y)

        # Cria imagem
        landmarks_img = np.zeros((config.IMAGE_SIZE, config.IMAGE_SIZE), dtype=np.uint8)

        # Desenha landmarks
        for landmark in hand_landmarks.landmark:
            x = int((landmark.x - center_x) * scale + config.IMAGE_SIZE // 2)
            y = int((landmark.y - center_y) * scale + config.IMAGE_SIZE // 2)

            x = max(0, min(config.IMAGE_SIZE - 1, x))
            y = max(0, min(config.IMAGE_SIZE - 1, y))

            cv2.circle(landmarks_img, (x, y), 1, 255, -1)

        # Espelha se for mão direita
        if is_right_hand:
            landmarks_img = cv2.flip(landmarks_img, 1)

        return landmarks_img

    def _is_right_hand(self, results):
        """Verifica se a mão detectada é a direita"""
        if results.multi_handedness:
            handedness = results.multi_handedness[0]
            return handedness.classification[0].label == "Right"
        return False

    def cleanup(self):
        """Libera recursos do MediaPipe"""
        self.hands.close()
