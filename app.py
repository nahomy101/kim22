from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'clave_secreta'

# usuario y contraseña
USUARIO_CORRECTO = "kimberly"
CONTRASENA_CORRECTA = "123"
INTENTOS_MAXIMOS = 3

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    usuario = request.form['usuario'].strip().lower()
    password = request.form['password'].strip()

    # Obtener intentos previos
    intentos = session.get('intentos', 0)

    # Validar usuario y contraseña
    if usuario == USUARIO_CORRECTO.lower() and password == CONTRASENA_CORRECTA:
        session['usuario'] = usuario.capitalize()  # guarda el nombre con mayúscula inicial
        session['intentos'] = 0  # reinicia intentos
        return redirect(url_for('bienvenida'))  # redirige a la nueva página
    else:
        intentos += 1
        session['intentos'] = intentos

        if intentos >= INTENTOS_MAXIMOS:
            session.pop('intentos', None)
            return redirect(url_for('error'))

        error = f"❌ Usuario o contraseña incorrectos. Intento {intentos} de {INTENTOS_MAXIMOS}."
        return render_template('index.html', error=error)

@app.route('/bienvenida')
def bienvenida():
    if 'usuario' in session:
        return render_template('bienvenida.html', usuario=session['usuario'])
    return redirect(url_for('index'))

@app.route('/error')
def error():
    return render_template('error.html')

@app.route('/logout', methods=['POST'])
def logout():
    session.pop('usuario', None)
    session.pop('intentos', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
