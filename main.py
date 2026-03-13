from flask import Flask
import random
import string
 
app = Flask(__name__)
 
dependencia_tecnologicas = ["La mayoría de las personas que sufren adicción tecnológica experimentan un fuerte estrés cuando se encuentran fuera del área de cobertura de la red o no pueden utilizar sus dispositivos",
                            "Según un estudio realizado en 2018, más del 50% de las personas de entre 18 y 34 años se consideran dependientes de sus smartphones.", "El estudio de la dependencia tecnológica es una de las áreas más relevantes de la investigación científica moderna",
                            "Según un estudio de 2019, más del 60% de las personas responden a mensajes de trabajo en sus smartphones en los 15 minutos siguientes a salir del trabajo",
                            "Una forma de combatir la dependencia tecnológica es buscar actividades que aporten placer y mejoren el estado de ánimo", "Elon Musk afirma que las redes sociales están diseñadas para mantenernos dentro de la plataforma, para que pasemos el mayor tiempo posible viendo contenidos",
                            "Elon Musk también aboga por la regulación de las redes sociales y la protección de los datos personales de los usuarios. Afirma que las redes sociales recopilan una enorme cantidad de información sobre nosotros, que luego puede utilizarse para manipular nuestros pensamientos y comportamientos",
                            "Las redes sociales tienen aspectos positivos y negativos, y debemos ser conscientes de ambos cuando utilicemos estas plataformas"]
 
@app.route("/")
def inicio():
    return f'<h1>dependencias tecnologicas</h1> <a href="/dato_random">Dato random</a> <a href="/moneda">moneda</a> <a href="/contrasena">contraseña</a> <a href="/adivinanza">Adivinanza</a>'
 
@app.route("/dato_random")
def dato_azar():
    return f"<h1>dependencias tecnologicas</h1> <p> {random.choice(dependencia_tecnologicas)} </p>"
 
@app.route("/moneda")
def lanzar_moneda():
    resultado = random.choice(["Cara", "Cruz"])
    return f"<h1>Lanzamiento de moneda</h1> <p>Resultado: {resultado}</p> <a href='/moneda'>Lanzar de nuevo</a>"
 
@app.route("/contrasena")
def generar_contrasena():
    caracteres = string.ascii_letters + string.digits + "!@#$%"
    nueva_contrasena = ""
    for i in range(12):
        nueva_contrasena += random.choice(caracteres)
    return f"<h1>Generador de contraseñas</h1> <p>Tu contraseña: {nueva_contrasena}</p> <a href='/contrasena'>Generar otra</a>"
 
@app.route("/adivinanza")
def adivinanza():
    return "<h1>Adivinanza</h1> <p>Tengo manos pero no puedo aplaudir. ¿Qué soy?</p> <a href='/respuesta'>Ver respuesta</a>"
 
@app.route("/respuesta")
def respuesta():
    return "<h1>Respuesta</h1> <p>¡Un reloj!</p> <a href='/adivinanza'>Volver a la adivinanza</a>"
 
app.run(debug=True)
