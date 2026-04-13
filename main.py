import cv2
import os
from detector import PersonDetector
from datetime import datetime


def main():

    image_path = "images/a.jpg"

    # Verificamos que la imagen exista
    if not os.path.exists(image_path):
        print("❌ Error: La imagen no existe.")
        return

    # Cargar imagen
    image = cv2.imread(image_path)

    if image is None:
        print("❌ Error: No se pudo cargar la imagen.")
        return

    # Inicializar detector
    detector = PersonDetector()
    detections = detector.detect(image_path)

    count = 0

    # Dibujar detecciones
    for det in detections:

        x1, y1, x2, y2 = det["Coordenadas_R"]
        confidence = det["Nivel_de_seguridad"]

        count += 1

        # Bounding box
        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

        # Texto con precisión
        label = f"Persona {confidence:.2f}"
        cv2.putText(
            image,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    print(f"👤 Personas detectadas: {count}")

    # Crear carpeta results si no existe
    os.makedirs("results", exist_ok=True)

    # Nombre con timestamp (MEJOR que sobrescribir)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = f"results/resultado_{timestamp}.jpg"

    # Guardar imagen procesada
    cv2.imwrite(output_path, image)
    print(f"💾 Imagen guardada en: {output_path}")

    # Mostrar resultado
    cv2.imshow("Deteccion de Personas", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()