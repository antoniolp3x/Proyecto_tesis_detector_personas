#  Sistema de Detección de Personas en Tiempo Real (YOLOv8 + Flask)

Sistema de visión artificial orientado a la **detección de personas en escenarios de desastre**, utilizando **YOLOv8**, procesamiento en **GPU (CUDA)** y una interfaz web desarrollada con **Flask**.

Permite:
-  Procesar video en tiempo real (cámara o dron)
-  Detectar personas con IA (YOLOv8)
-  Dibujar bounding boxes con nivel de confianza
-  Guardar evidencia (imagen + datos)
-  Sistema de login
-  Alertas visuales en tiempo real
-  Funcionamiento offline (sin internet)

---

##  Requisitos del sistema

### Hardware
- GPU NVIDIA (recomendado) 
- RAM: mínimo 8 GB
- Cámara o stream de video

### Software
- Python 3.10 – 3.11
- CUDA (si se usa GPU)
- Git Hub


---

##  Instalación
Clonar repositorio:
git clone https://github.com/antoniolp3x/Proyecto_tesis_detector_personas.git

Crear un entorno virtual:
python -m venv venv

Activar entorno:
venv\Scripts\activate

Instalar dependencias:
pip install -r requirements.txt
en caso de falla:
pip install flask opencv-python ultralytics torch torchvision numpy

(IMPORTANTE) Configurar GPU
Solo si tienes tarjeta NVIDIA
Instalar PyTorch con CUDA:
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121

Ejecutar sistema:
python app.py

Abrir el navegador:
http://localhost:5000

Tarjeta de identificacion:
Usuario: admin
Password: Master123

Las evidencias se guardan automáticamente en la carpeta:
/results
