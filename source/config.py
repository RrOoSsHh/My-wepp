
import redis
r = redis.Redis('localhost',decode_responses=True)

token = 'REPLACE_ME'
Dev_Zaid = token.split(':')[0]
sudo_id = 7716872374
botUsername = 'Hdhdur7y3eybot'
from kvsqlite.sync import Client as DB
ytdb = DB('ytdb.sqlite')
sounddb = DB('sounddb.sqlite')
wsdb = DB('wsdb.sqlite')