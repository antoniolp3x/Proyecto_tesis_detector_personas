from ultralytics import YOLO
import torch

class PersonDetector:
    def __init__(self, model_path="runs/detect/train3/weights/best.pt"):
        # Detectar GPU
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Usando dispositivo: {self.device}")

        # Cargar modelo
        self.model = YOLO(model_path)

    def detect(self, frame):
        # Ejecutar en GPU
        results = self.model(
            frame,
            verbose=False,
            device=self.device,
            imgsz=630
            # size optimizado para velocidad
        )[0]

        detections = []

        for box in results.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])

            if cls == 0 and conf > 0.7:
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                detections.append({
                    "Coordenadas_R": (x1, y1, x2, y2),
                    "Nivel_de_seguridad": conf
                })

        return detections