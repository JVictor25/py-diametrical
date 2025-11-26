import cv2

class CameraStream:
    def __init__(self, source=0):
        """
        Inicializa a captura de vídeo.
        :param source: Índice da câmera (0 para webcam interna, 1 para USB).
        """
        self.cap = cv2.VideoCapture(source)
        self.frame = None
        if not self.cap.isOpened():
            raise ValueError("Não foi possível abrir a webcam.")

    def capture_frame(self):
        """Lê um frame da webcam."""
        ret, frame = self.cap.read()
        if ret:
            self.frame = frame
        else:
            print("Erro ao ler frame.")
            self.frame = None

    def show_frame(self, window_name="Webcam"):
        """Mostra o frame atual."""
        if self.frame is not None:
            cv2.imshow(window_name, self.frame)

    def release(self):
        """Libera a câmera."""
        self.cap.release()
        cv2.destroyAllWindows()