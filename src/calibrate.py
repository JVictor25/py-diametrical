import cv2
import numpy as np

# --- CONFIGURAÇÃO ---
# Qual o tamanho real do objeto que você vai mostrar para a câmera?
TAMANHO_REAL_OBJETO_MM = 10.0  # Ex: 10mm

def main():
    # Abre a webcam (índice 0)
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Erro: Webcam não encontrada.")
        return

    print("--- MODO DE CALIBRAÇÃO ---")
    print(f"Coloque um objeto de {TAMANHO_REAL_OBJETO_MM}mm na frente da câmera.")
    print("O valor da escala aparecerá em VERMELHO na tela.")
    print("Anote esse valor para usar no main.py.")
    print("Pressione 'q' para sair.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Erro ao ler frame.")
            break

        # 1. Processamento (Escala de Cinza + Threshold)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Ajuste o 128 se necessário. 
        # BINARY_INV = Objeto escuro em fundo claro vira BRANCO.
        # Se for objeto claro em fundo escuro, use apenas cv2.THRESH_BINARY
        _, binary = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY_INV)

        # 2. Encontrar Contornos
        contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        escala_detectada = 0.0

        if contours:
            # Pega o maior contorno (assumimos que é o seu objeto de calibração)
            maior_contorno = max(contours, key=cv2.contourArea)
            
            # Pega o retângulo em volta dele
            x, y, w, h = cv2.boundingRect(maior_contorno)

            # Só considera se for grande o suficiente (filtra ruídos)
            if w > 20 and h > 20:
                # Desenha o retângulo para você saber o que ele está medindo
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                
                # --- O CÁLCULO DA ESCALA ---
                # Escala = Quantos pixels correspondem a 1 mm
                # Usamos a largura (w) como referência
                escala_detectada = w / TAMANHO_REAL_OBJETO_MM

                # Mostra o valor na tela bem grande
                texto = f"ESCALA = {escala_detectada:.2f}"
                cv2.putText(frame, texto, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 
                            1.5, (0, 0, 255), 3)
                
                # Mostra também a largura em pixels
                cv2.putText(frame, f"Largura: {w}px", (x, y - 10), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        # Mostra a imagem
        cv2.imshow("Calibrador", frame)
        # cv2.imshow("Visao do Robo", binary) # Descomente se quiser ver o preto e branco

        # Sai com 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()