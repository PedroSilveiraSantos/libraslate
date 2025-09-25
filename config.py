# Configurações e constantes do projeto

# Letras disponíveis para coleta
LETRAS = ["a", "b", "c"]
LETRA_ATUAL = LETRAS[2]  # Letra que terá amostras coletadas

# Configurações da câmera
CAMERA_INDEX = 0

# Configurações do MediaPipe
MEDIAPIPE_CONFIG = {
    "model_complexity": 0,
    "min_detection_confidence": 0.5,
    "min_tracking_confidence": 0.5,
    "max_num_hands": 1,
}

# Configurações da imagem de saída
IMAGE_SIZE = 96
TARGET_SIZE_RATIO = 0.8  # 80% da imagem

# Configurações de salvamento
DATASET_BASE_PATH = "dataset"
