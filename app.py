import datetime
from flask import Flask, jsonify

app = Flask(__name__)


@app.route('/verificar-data/<data_entrada>')
def verificar_data(data_entrada):
    data_convertida = (datetime.datetime.strptime(data_entrada, "%d-%m-%Y")).date()
    # .now() ou .today()
    agora_today = (datetime.datetime.today()).date()
    if data_convertida > agora_today:
        var_situacao =  f'Futuro {data_convertida}'
    elif data_convertida < agora_today:
        var_situacao = f'Passado {data_convertida}'
    else:
        var_situacao = f'Presente {data_convertida}'


    dia = (data_convertida - agora_today).days
    ano = (data_convertida.year - agora_today.year)
    mes = ((data_convertida.month - agora_today.month)+(12 * ano))

    print( f'teste_dia: {dia}')
    print( f'teste_mes: {mes}')
    print( f'teste_ano: {ano}')


    dados = {
        "situacao":var_situacao,
        "dia_diferenca":abs(int(dia)),
        "meses_diferenca":abs (ano),
        "ano_diferenca":abs (mes)
    }
    return jsonify(dados), 200
    return f'{var_situacao}, falta quantos dias, mes e ano'

    # if data_atual > data_entrada:
    #     return f'A Data: {data_atual} é maior que a Data: {data_entrada} Por (tantos dias) Entao a data digitada é Passado'
    #
    # if data_atual < data_entrada:
    #     return f'A Data: {data_atual} é Menor que a Data: {data_entrada} Entao a data digitada é Futuro'
    #
    # if data_atual == data_entrada:
    #     return f'A Data: {data_atual} é Igual a Data: {data_entrada} Entao a data digitada é Presente'


if __name__ == '__main__':
    app.run(debug=True, port=5003)
