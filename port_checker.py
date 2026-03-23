import socket

# Cria socket TCP/IPv4
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.settimeout(5.0) # Timeout para não tentar conectar pra sempre

ip      = input('Informe o IP ou endereço do site: ')
porta   = input('Informe a porta que quer checar: ')
while not porta.isdigit():
    porta = input('Favor inserir um valor inteiro para a porta: ')


try:
    cliente.connect((ip, int(porta)))
    print('Conexão existente.')
except socket.timeout as e:
    print(f'A operação do socket não respondeu em tempo hábil.')
except socket.gaierror as e:
    print(f'Erro ao buscar o endereço.')
except ConnectionRefusedError as e:
    print(f'Conexão recusada para: {ip}:{porta}.')
    print(f'Favor checar se o endereço, IP e porta estão corretos.')
finally:
    cliente.close()