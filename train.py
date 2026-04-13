from ultralytics import YOLO
from roboflow import Roboflow
import os

def descargar_dataset():
    rf = Roboflow(api_key="0bokiu9aQ6N6rIogGyGo")

    project = rf.workspace("antonio-5l1hc").project("swimming-xcsjf-d2rsg")
    version = project.version(1)

    dataset = version.download("yolov8")

    print(" Dataset descargado en:", dataset.location)

    return dataset.location


def encontrar_yaml(ruta):
    """
    Busca automáticamente el data.yaml
    """
    for root, dirs, files in os.walk(ruta):
        if "data.yaml" in files:
            return os.path.join(root, "data.yaml")
    return None


def entrenar_modelo(data_path):

    yaml_path = encontrar_yaml(data_path)

    if yaml_path is None:
        print(" No se encontró data.yaml")
        return

    print(" Usando:", yaml_path)

    model = YOLO("yolov8n.pt")

    model.train(
        data=yaml_path,
        epochs=50,
        imgsz=640,
        batch=8,
        device="cuda"
    )

    print(" Entrenamiento terminado")


def main():
    print(" INICIANDO PROCESO...")

    ruta = descargar_dataset()

    entrenar_modelo(ruta)


if __name__ == "__main__":
    main()