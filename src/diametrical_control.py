import cv2
import numpy as np

class DiametricalControl:
    @staticmethod
    def capture_diameter(frame, pixels_per_mm):
        """
        Mede o diâmetro do filamento usando a escala fixa fornecida.
        """
        if frame is None or pixels_per_mm == 0:
            return 0.0

        # Se a imagem vier colorida, converte. Se já for cinza, mantém.
        if len(frame.shape) == 3:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        else:
            gray = frame

        # Reduz ruído
        gray = cv2.medianBlur(gray, 5)

        # Threshold (Inverso: Fundo claro -> Preto, Filamento Escuro -> Branco)
        # Se o seu filamento for claro e fundo escuro, REMOVA o cv2.THRESH_BINARY_INV
        _, binary = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY_INV)

        height, width = binary.shape
        diametros_pixels = []

        # Mede em 5 linhas diferentes da imagem
        step_y = height // 6
        for i in range(1, 6):
            y = i * step_y
            
            # Pega todos os pontos brancos nessa linha horizontal
            white_pixels = np.where(binary[y, :] == 255)[0]

            if len(white_pixels) > 0:
                # Largura = Último pixel branco - Primeiro pixel branco
                largura_px = white_pixels[-1] - white_pixels[0]
                
                # Ignora ruídos muito pequenos (menos de 5px)
                if largura_px > 5:
                    diametros_pixels.append(largura_px)

        if not diametros_pixels:
            return 0.0

        # Média das larguras em pixels
        media_px = sum(diametros_pixels) / len(diametros_pixels)

        # Conversão final usando a sua variável
        diametro_real_mm = media_px / pixels_per_mm
        
        return diametro_real_mm