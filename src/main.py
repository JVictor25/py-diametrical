import cv2
from camera_stream import CameraStream
from diametrical_control import DiametricalControl
from frame_processor import FrameProcessor

# ==========================================
#     ÁREA DE CONFIGURAÇÃO DO USUÁRIO
# ==========================================

# MUDAR ISTO AQUI! Coloque o valor que o calibrate.py te deu.
ESCALA_FIXA = 131 / 1  # Exemplo: 131 / 1 pixels valem 1mm

# ==========================================

def main():
    # Inicializa Webcam
    try:
        camera = CameraStream(0)
    except ValueError as e:
        print(e)
        return

    print(f"Iniciando medição com ESCALA FIXA: {ESCALA_FIXA}")
    print("Pressione 'q' para sair.")

    while True:
        # 1. Captura
        camera.capture_frame()
        if camera.frame is None:
            continue

        # 2. Processamento (Grayscale)
        gray_frame = FrameProcessor.apply_grayscale(camera.frame)

        # 3. Medição (Usa a sua variável ESCALA_FIXA)
        # Nota: Certifique-se que o diametrical_control.py aceita o segundo argumento
        diameter_mm = DiametricalControl.capture_diameter(gray_frame, ESCALA_FIXA)

        # 4. Mostrar Resultado
        display_frame = camera.frame.copy()
        
        # Cor (Verde se mediu algo, Vermelho se for 0)
        color = (0, 255, 0) if diameter_mm > 0 else (0, 0, 255)
        
        # Escreve na tela
        cv2.putText(display_frame, f"Diametro: {diameter_mm:.2f} mm", (10, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)
        
        cv2.putText(display_frame, f"Escala usada: {ESCALA_FIXA}", (10, display_frame.shape[0] - 10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)

        cv2.imshow("Sistema Principal", display_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()

if __name__ == "__main__":
    main()