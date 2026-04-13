from flask import Flask, Response, request, redirect, session, jsonify
import cv2
from detector import PersonDetector
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = "clave_secreta"

detector = PersonDetector()
cap = cv2.VideoCapture(0)

# ALERTAS
personas_detectadas = 0
ultima_deteccion = "Sin detecciones"

# Estados
grabando = False
pausado = False

# Coordenadas simuladas
latitud = 19.4326
longitud = -99.1332

# Usuarios
usuarios = {
    "admin": "Master123",
    "rescate": "r123"
}

# Carpeta resultados
if not os.path.exists("results"):
    os.makedirs("results")


def generar_frames():
    global grabando, pausado
    global personas_detectadas, ultima_deteccion

    while True:
        success, frame = cap.read()
        if not success:
            break

        if grabando and not pausado:

            detections = detector.detect(frame)

            detecciones_validas = [
                det for det in detections
                if det["Nivel_de_seguridad"] > 0.7
            ]

            # 🚨 ACTUALIZAR ALERTA
            if len(detecciones_validas) > 0:
                personas_detectadas = len(detecciones_validas)
                ultima_deteccion = f"{latitud}, {longitud}"
            else:
                personas_detectadas = 0

            # Dibujar bounding box
            for det in detecciones_validas:
                x1, y1, x2, y2 = det["Coordenadas_R"]
                conf = det["Nivel_de_seguridad"]

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(
                    frame,
                    f"Persona {conf:.2f}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2
                )

            # Guardar evidencia
            if len(detecciones_validas) > 0:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

                cv2.imwrite(f"results/img_{timestamp}.jpg", frame)

                with open(f"results/data_{timestamp}.txt", "w") as f:
                    f.write(f"Hora: {timestamp}\n")
                    f.write(f"Personas: {len(detecciones_validas)}\n")
                    f.write(f"Coordenadas: {latitud}, {longitud}\n")

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


# 🚨 API ALERTA
@app.route('/estado_alerta')
def estado_alerta():
    return jsonify({
        "personas": personas_detectadas,
        "coordenadas": ultima_deteccion
    })


# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = ""

    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']

        if usuario in usuarios and usuarios[usuario] == password:
            session['usuario'] = usuario
            return redirect('/')
        else:
            error = "❌ Credenciales incorrectas"

    return f'''
    <html>
    <head>
        <style>
            body {{
                background: linear-gradient(135deg, #1f4037, #99f2c8);
                display:flex; justify-content:center; align-items:center;
                height:100vh; font-family:Arial;
            }}
            .card {{
                background:#000a; padding:40px; border-radius:15px;
                color:white; text-align:center;
            }}
            input {{ padding:10px; margin:10px; width:90%; }}
            button {{ padding:10px; width:100%; background:#00c853; color:white; border:none; }}
            .error {{ color:red; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h2>🚁 Sistema de Rescate</h2>
            <form method="POST">
                <input name="usuario" placeholder="Usuario"><br>
                <input type="password" name="password" placeholder="Contraseña"><br>
                <button>Ingresar</button>
            </form>
            <div class="error">{error}</div>
        </div>
    </body>
    </html>
    '''


# LOGOUT
@app.route('/logout')
def logout():
    session.pop('usuario', None)
    return redirect('/login')


# CONTROL
@app.route('/iniciar')
def iniciar():
    global grabando, pausado
    grabando = True
    pausado = False
    return redirect('/')


@app.route('/pausar')
def pausar():
    global pausado
    pausado = True
    return redirect('/')


@app.route('/detener')
def detener():
    global grabando, pausado
    grabando = False
    pausado = False
    return redirect('/')


@app.route('/video')
def video():
    return Response(generar_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


# HOME + ALERTA
@app.route('/')
def index():
    if 'usuario' not in session:
        return redirect('/login')

    if not grabando:
        estado = "DETENIDO"
        color = "gray"
    elif pausado:
        estado = "PAUSADO"
        color = "orange"
    else:
        estado = "GRABANDO"
        color = "green"

    return f'''
    <html>
    <head>
        <title>Sistema de Rescate</title>

        <style>
            body {{
                font-family: Arial;
                background-color: #111;
                color: white;
                text-align: center;
            }}

            .header {{
                background-color: #222;
                padding: 15px;
                font-size: 24px;
            }}

            .estado {{
                color: {color};
                font-weight: bold;
                font-size: 20px;
            }}

            .container {{
                display: flex;
                justify-content: center;
                margin-top: 20px;
            }}

            .video {{
                border: 3px solid white;
            }}

            .panel {{
                margin-left: 20px;
            }}

            button {{
                width: 150px;
                height: 50px;
                margin: 10px;
                font-size: 16px;
                border-radius: 10px;
                border: none;
                cursor: pointer;
                transition: 0.3s;
            }}

            button:hover {{
                transform: scale(1.05);
            }}

            .btn-iniciar {{ background-color: green; color: white; }}
            .btn-pausar {{ background-color: orange; color: white; }}
            .btn-detener {{ background-color: red; color: white; }}
            .btn-logout {{ background-color: gray; color: white; }}

            /* 🚨 ALERTA */
            .alerta {{
                position: fixed;
                top: 20px;
                right: 20px;
                background-color: red;
                padding: 20px;
                border-radius: 10px;
                font-size: 18px;
                color: white;
                box-shadow: 0px 0px 20px rgba(255,0,0,0.7);
                display: none;
                animation: parpadeo 1s infinite;
            }}

            .btn-cerrar {{
                margin-top: 10px;
                padding: 8px 15px;
                border: none;
                border-radius: 8px;
                background-color: black;
                color: white;
                cursor: pointer;
            }}

            .btn-cerrar:hover {{
                background-color: #333;
            }}

            @keyframes parpadeo {{
                0% {{opacity: 1;}}
                50% {{opacity: 0.5;}}
                100% {{opacity: 1;}}
            }}
        </style>
    </head>

    <body>

        <div class="header">
            🚁 Sistema de Detección de Personas en Inundaciones
        </div>

        <p><b>Usuario:</b> {session['usuario']}</p>
        <p class="estado">Estado: {estado}</p>

        <div class="container">

            <div>
                <img src="/video" width="640" class="video">
            </div>

            <div class="panel">
                <a href="/iniciar"><button class="btn-iniciar">▶ Iniciar</button></a><br>
                <a href="/pausar"><button class="btn-pausar">⏸ Pausar</button></a><br>
                <a href="/detener"><button class="btn-detener">⛔ Detener</button></a><br>
                <a href="/logout"><button class="btn-logout">🔓 Salir</button></a>
            </div>

        </div>

        <!-- 🚨 ALERTA CON BOTÓN -->
        <div id="alerta" class="alerta">
            🚨 PERSONAS DETECTADAS 🚨<br><br>
            <div id="info"></div><br>

            <button onclick="cerrarAlerta()" class="btn-cerrar">
                Cerrar
            </button>
        </div>

        <script>
        let timeoutAlerta = null;

        function cerrarAlerta() {{
            let alerta = document.getElementById("alerta");
            alerta.style.display = "none";

            if (timeoutAlerta) {{
                clearTimeout(timeoutAlerta);
            }}
        }}

        function actualizarAlerta(){{
            fetch('/estado_alerta')
            .then(r=>r.json())
            .then(data=>{{
                let alerta = document.getElementById("alerta");
                let info = document.getElementById("info");

                if(data.personas > 0){{
                    alerta.style.display="block";

                    info.innerHTML =
                        "Personas: "+data.personas+"<br>"+
                        "Coordenadas: "+data.coordenadas;

                    // 🔥 reinicia temporizador
                    if (timeoutAlerta) {{
                        clearTimeout(timeoutAlerta);
                    }}

                    timeoutAlerta = setTimeout(() => {{
                        alerta.style.display = "none";
                    }}, 5000);

                }} else {{
                    alerta.style.display="none";
                }}
            }});
        }}

        setInterval(actualizarAlerta,1000);
        </script>

    </body>
    </html>
    '''


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)