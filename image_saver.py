import os
import cv2
import config

class ImageSaver:
    def __init__(self):
        self.save_count = 0
        self.saving_active = False

        # Cria diretório se não existir
        self.dataset_path = os.path.join(config.DATASET_BASE_PATH, config.LETRA_ATUAL)
        os.makedirs(self.dataset_path, exist_ok=True)

    def toggle_saving(self):
        """Alterna o estado de gravação"""
        self.saving_active = not self.saving_active
        if self.saving_active:
            self.save_count = 0  # Reinicia contador
            print(
                "========== MODO GRAVAÇÃO ATIVADO - Pressione 's' novamente para parar =========="
            )
        else:
            print(
                f"========== MODO GRAVAÇÃO DESATIVADO - {self.save_count} imagens salvas =========="
            )

        return self.saving_active

    def save_image(self, image):
        """Salva a imagem se o modo de gravação estiver ativo"""
        if not self.saving_active or image is None:
            return False

        filename = os.path.join(
            self.dataset_path, f"{config.LETRA_ATUAL}_{self.save_count}.png"
        )
        cv2.imwrite(filename, image)
        self.save_count += 1
        print(f"Salvando: {filename}")
        return True
