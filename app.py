from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Olá, Flask no Ubuntu!'

@app.route('/loop')
def loop():
    saida = ''
    for i in range(100):
        saida += f'OI amor!! {i}<br>'
    return saida

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)

#####https://github.com/andreprisco/AulaFlask.git
#git@github.com:andreprisco/AulaFlask.git
'''
Um jeito de ver ip dentro da rede
ip addr show| grep inet
'''

#9e5mq5x74n5c95z