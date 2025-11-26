import cv2

class FrameProcessor:
    @staticmethod
    def apply_grayscale(frame):
        """Apply grayscale to a frame."""
        return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) if frame is not None else None
    
    @staticmethod
    def rotate(frame, angle):
        """Rotate a frame."""
        if frame is None:
            raise ValueError("Invalid frame")
        if angle not in [90, 180, 270]:
            raise ValueError("Invalid angle. Must be 90, 180 or 270")
        
        rows, cols, _ = frame.shape
        rotation_matrix = cv2.getRotationMatrix2D((cols / 2, rows / 2), angle, 1)
        return cv2.warpAffine(frame, rotation_matrix, (cols, rows))
        
        

