import datetime
from flask import Flask

app = Flask(__name__)


@app.route('/verificar-data/<data_entrada>')
def verificar_data(data_entrada):
    data_convertida = datetime.datetime.strptime(data_entrada, "%d-%m-%Y")
    agora_now = (datetime.datetime.now()).datetime()
    agora_today = (datetime.datetime.today()).datetime()
    if data_convertida.date() > agora_today:
        var_situacao =  f'Futuro {data_convertida}'
    elif data_convertida.date() < agora_now:
        var_situacao = f'Passado {data_convertida}'
    else:
        var_situacao =  f'Presente {data_convertida}'


    tentar_difereca_dia = (data_convertida - agora_now)
    tentar_difereca_mes = (data_convertida.month - agora_now.month)

    print( f'{tentar_difereca_dia}')

    return f'{var_situacao}, falta quantos dias, mes e ano'

    if data_atual > data_entrada:
        return f'A Data: {data_atual} é maior que a Data: {data_entrada} Por (tantos dias) Entao a data digitada é Passado'

    if data_atual < data_entrada:
        return f'A Data: {data_atual} é Menor que a Data: {data_entrada} Entao a data digitada é Futuro'

    if data_atual == data_entrada:
        return f'A Data: {data_atual} é Igual a Data: {data_entrada} Entao a data digitada é Presente'


if __name__ == '__main__':
    app.run(debug=True, port=5003)
