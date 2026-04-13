import cv2
from videostream import VideoStream
from detector import PersonDetector


def main():

    #  Cambia aquí si quieres usar otro video
    stream = VideoStream("test_video.mp4")

    detector = PersonDetector()

    paused = False
    frame = None  # Para evitar error al pausar antes del primer frame

    while True:

        # Leer frame solo si no está en pausa
        if not paused:
            frame = stream.read()

            if frame is None:
                print("✅ Fin del video")
                break

            detections = detector.detect(frame)

            count = 0

            for det in detections:
                x1, y1, x2, y2 = det["Coordenadas_R"]
                confidence = det["Nivel_de_seguridad"]

                count += 1

                # Dibujar bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

                # Texto de confianza
                cv2.putText(
                    frame,
                    f"Persona {confidence:.2f}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

            # Mostrar contador
            cv2.putText(
                frame,
                f"Personas: {count}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        # 🔥 Mostrar estado de pausa
        if frame is not None and paused:
            cv2.putText(
                frame,
                "PAUSADO",
                (250, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3
            )

        # Mostrar frame
        if frame is not None:
            cv2.imshow("Deteccion en Video", frame)

        key = cv2.waitKey(30) & 0xFF

        # 🎮 Controles
        if key == ord('p'):
            paused = not paused  # alternar pausa

        elif key == ord('q'):
            break

    stream.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()