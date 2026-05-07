import tempfile
import webbrowser

contenido = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Feliz Cumpleaños</title>

    <style>
        body {
            margin: 0;
            padding: 0;
            background: linear-gradient(to right, #ff9a9e, #fad0c4);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            flex-direction: column;
            font-family: serif;
            text-align: center;
            overflow: hidden;
        }

        h1 {
            color: Black;
            font-size: 45px;
            text-shadow: 2px 2px 5px black;
            margin: 10px;
        }

        .emoji {
            font-size: 60px;
            cursor: pointer;
            display: inline-block;
            transition: transform 0.3s ease;
            margin: 10px;
        }

        .emoji:hover {
            transform: scale(1.2);
        }

        @keyframes flotar {
            from { transform: translateY(0px); }
            to { transform: translateY(-20px); }
        }

        .flotando {
            animation: flotar 2s infinite alternate;
        }

        button {
            padding: 15px 25px;
            font-size: 18px;
            border: none;
            border-radius: 10px;
            background-color: #ff4b5c;
            color: Black;
            cursor: pointer;
            margin-top: 20px;
        }

        button:hover {
            background-color: #ff1e3c;
        }

        #mensaje {
            display: none;
            margin-top: 20px;
            font-size: 20px;
            color: Black;
            max-width: 700px;
            padding: 10px;
        }

        #corazones {
            margin-top: 20px;
            font-size: 35px;
            color: Black;
        }

        .saltar {
            animation: salto 0.5s;
        }

        @keyframes salto {
            0% { transform: translateY(0); }
            50% { transform: translateY(-25px); }
            100% { transform: translateY(0); }
        }
    </style>

    <script>
        function mostrarSorpresa() {
            document.getElementById("mensaje").style.display = "block";}

        function cambiarEmoji() {
            document.getElementById("regalo").innerHTML = "🍔";}

        function lanzarCorazones() {
            document.getElementById("corazones").innerHTML = "🙏🏆🥇💤✍️🍔🧉";}

        function saltarEmoji() {
            let emoji = document.getElementById("pelota");
            emoji.classList.add("saltar");

            setTimeout(() => {
                emoji.classList.remove("saltar");
            }, 500);
        }

        function mostrarCarta() {
            alert("💌 Eres una persona demasiado especial para mí, Gracias por todo 💖");
        }
    </script>
</head>

<body>

    <div class="emoji flotando">🎈🎈🎈</div>

    <h1>🎂 Feliz Cumpleaños Juanis 🎂</h1>

    <div>
        <span id="regalo" class="emoji" onclick="cambiarEmoji()">🎁</span>
        <span class="emoji" onclick="lanzarCorazones()">💭</span>
        <span id="pelota" class="emoji" onclick="saltarEmoji()">🌝</span>
        <span class="emoji" onclick="mostrarCarta()">💌</span>
    </div>

    <button onclick="mostrarSorpresa()">Haz clic para aqui </button>

    <div id="mensaje">
        💖 Feliz cumpleaños Juanis 🎉✨ <br><br>
        Hoy celebro no solo tu día, sino también la suerte de conocerte. 
        Eres una persona muy especial para mí, de esas que iluminan todo con su forma de ser 💛<br><br>
        Espero que la vida te regale momentos hermosos, sonrisas sinceras y sueños cumplidos,
        porque mereces cosas muy lindas. Y con ayuda de Dios sé que lograrás todo lo que sueñas ✨<br><br>
        Ojalá poder estar ahí para seguir celebrando cada uno de tus logros 💖
    </div>

    <div id="corazones"></div>

</body>
</html>
"""

codigo = input("Ingresa el código secreto: ")

if codigo == "1305":
    archivo = tempfile.NamedTemporaryFile(delete=False, suffix=".html")
    archivo.write(contenido.encode("utf-8"))
    archivo.close()

    webbrowser.open("file://" + archivo.name)
else:
    print("Código incorrecto ❌")
