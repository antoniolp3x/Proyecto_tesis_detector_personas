import cv2
import time

class VideoStream:
    def __init__(self, source):
        self.cap = cv2.VideoCapture(source)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 2)

        if not self.cap.isOpened():
            raise RuntimeError("No se pudo abrir la fuente de video")

    def read(self):
        ret, frame = self.cap.read()
        if not ret:
            time.sleep(0.01)
            return None
        return frame

    def release(self):
        self.cap.release()