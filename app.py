from flask import Flask, render_template
import logging

app = Flask(__name__, template_folder='template')
logging.basicConfig(level=logging.ERROR)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/productos.html')
def productos():
    return render_template('productos.html')

@app.route('/beneficios.html')
def beneficios():
    return render_template('beneficios.html')

@app.route('/nosotros.html')
def nosotros():
    return render_template('nosotros.html')

@app.route('/galeria.html')
def galeria():
    return render_template('galeria.html')

@app.route('/contacto.html')
def contacto():
    return render_template('contacto.html')

@app.errorhandler(404)
def not_found(e):
    return render_template('index.html'), 404

# @app.errorhandler(500)
# def server_error(e):
#     logging.error(f"Error 500: {e}")
#     return render_template('index.html'), 500

if __name__ == '__main__':
    app.run(debug=True)
