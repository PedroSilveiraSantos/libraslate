import cv2
import config
from hand_landmarks import HandLandmarksProcessor
from image_saver import ImageSaver

# Inicializa componentes
camera = cv2.VideoCapture(config.CAMERA_INDEX)
landmarks_processor = HandLandmarksProcessor()
image_saver = ImageSaver()

print("Controles:")
print("  's' - Iniciar/Parar gravação")
print("  'q' - Sair")

while camera.isOpened():
    # Captura frame
    success, frame = camera.read()
    if not success:
        print("Frame vazio detectado")
        continue

    # Processa landmarks
    results = landmarks_processor.process_frame(frame)
    landmarks_img = landmarks_processor.create_landmarks_image(results)

    # Exibe imagens
    if landmarks_img is not None:
        cv2.imshow("Landmarks", landmarks_img)

    cv2.imshow("Camera", frame)

    # Processa teclas
    key = cv2.waitKey(1) & 0xFF

    if key == ord("s"):
        image_saver.toggle_saving()
    elif key == ord("q"):
        break

    # Salva imagem se necessário
    if landmarks_img is not None:
        image_saver.save_image(landmarks_img)

# Libera os recursos
camera.release()
landmarks_processor.cleanup()
cv2.destroyAllWindows()
