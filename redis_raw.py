import redis

redis_conn = redis.Redis(host='localhost', port=6379, db=0)

redis_conn.set('chave1', 'algum_valor')

meu_valor = redis_conn.get('chave1').decode('utf-8')

redis_conn.delete('chave1')

print(meu_valor)