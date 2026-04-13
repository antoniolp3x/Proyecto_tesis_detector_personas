import cv2
from detector import PersonDetector

def main():

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("❌ No se pudo abrir la cámara")
        return

    print("✅ Cámara activada")

    detector = PersonDetector()

    while True:
        ret, frame = cap.read()

        if not ret:
            print("❌ No se pudo leer frame")
            break

        #  IMPORTANTE: si tu detector solo recibe ruta, hay que adaptarlo
        detections = detector.detect(frame)  # <-- ideal (ver nota abajo)

        count = 0

        for det in detections:
            x1, y1, x2, y2 = det["Coordenadas_R"]
            confidence = det["Nivel_de_seguridad"]

            count += 1

            # Dibujar bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # Texto
            cv2.putText(
                frame,
                f"Persona {confidence:.2f}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        # Mostrar contador en pantalla
        cv2.putText(
            frame,
            f"Personas: {count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow("Deteccion en Tiempo Real", frame)

        # Presiona 'q' para salir
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()