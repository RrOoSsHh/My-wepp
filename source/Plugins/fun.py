'''


██████╗░██████╗░██████╗░
██╔══██╗╚════██╗██╔══██╗
██████╔╝░█████╔╝██║░░██║
██╔══██╗░╚═══██╗██║░░██║
██║░░██║██████╔╝██████╔╝
╚═╝░░╚═╝╚═════╝░╚═════╝░


[ = This plugin is a part from Rosh Source code = ]
{"Developer":"https://t.me/hererosh"}

'''

import random, re, time
from threading import Thread
from pyrogram import *
from pyrogram.enums import *
from pyrogram.types import *
from helpers.botname import strip_botname
from config import *
from helpers.Ranks import *
from helpers.Ranks import isLockCommand


@Client.on_message(filters.text & filters.group, group=34)
def funHandler(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')
    channel = r.get(f'{Dev_Esraa}:BotChannel') if r.get(f'{Dev_Esraa}:BotChannel') else 'maxbothere'
    Thread(target=funFunc,args=(c,m,k,channel)).start()
    
def funFunc(c,m,k,channel):
   if r.get(f'{m.chat.id}:disableFun:{Dev_Esraa}'):  return 
   if not r.get(f'{m.chat.id}:enable:{Dev_Esraa}'):  return
   if r.get(f'{m.from_user.id}:mute:{m.chat.id}{Dev_Esraa}'):  return 
   if r.get(f'{m.from_user.id}:mute:{Dev_Esraa}'):  return 
   if r.get(f'{m.chat.id}:addCustom:{m.from_user.id}{Dev_Esraa}'):  return
   if r.get(f'{m.chat.id}:delCustom:{m.from_user.id}{Dev_Esraa}') or r.get(f'{m.chat.id}:delCustomG:{m.from_user.id}{Dev_Esraa}'):  return 
   if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and not admin_pls(m.from_user.id,m.chat.id):  return  
   if r.get(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}'):  return 
   text = m.text
   name = r.get(f'{Dev_Esraa}:BotName') if r.get(f'{Dev_Esraa}:BotName') else 'ماكس'
   text = strip_botname(text, name)
   if r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}'):
       text = r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}')
   if r.get(f'Custom:{Dev_Esraa}&text={text}'):
       text = r.get(f'Custom:{Dev_Esraa}&text={text}')
   if isLockCommand(m.from_user.id, m.chat.id, text): return
   ################# CAKE #################
   if text == 'رفع كيك' or text == 'رفع كيكه' or text == 'رفع كيكة':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:CakeList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} كيكه من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:CakeList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:CakeName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته كيكه 🍰')
   
   if text == 'تنزيل كيك' or text == 'تنزيل كيكه' or text == 'تنزيل كيكة':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:CakeList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو كيكه من قبل')
       else:
         r.srem(f'{Dev_Esraa}:CakeList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:CakeName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من كيكه')
   
   if text == 'قائمه الكيك' or text == 'قائمة الكيك':
     if not r.smembers(f'{Dev_Esraa}:CakeList:{m.chat.id}'):
       return m.reply(f'{k} قائمة الكيك فاضية')
     else:
       txt = '- قائمة الكيك 🍰\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:CakeList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:CakeName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += '\n☆'
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة الكيك' or text == 'مسح قائمه الكيك':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} هذا الامر يخص ( الادمن وفوق ) بس')
     else:
       if not r.smembers(f'{Dev_Esraa}:CakeList:{m.chat.id}'):
         return m.reply(f'{k} قائمة الكيك فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة الكيك')
         for cake in r.smembers(f'{Dev_Esraa}:CakeList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:CakeList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:CakeName:{cake}')
           
   ################# CAKE #################
   
   ################# 3SL #################
   if text == 'رفع عسل':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:3SLList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} عسل من قبل\n☆')
       else:
         r.sadd(f'{Dev_Esraa}:3SLList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:3SLName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته عسل 🍯')
   
   if text == 'تنزيل عسل':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:3SLList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو عسل من قبل')
       else:
         r.srem(f'{Dev_Esraa}:3SLList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:3SLName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من عسل')
   
   if text == 'قائمه العسل' or text == 'قائمة العسل':
     if not r.smembers(f'{Dev_Esraa}:3SLList:{m.chat.id}'):
       return m.reply(f'{k} قائمة العسل فاضية')
     else:
       txt = '- قائمة العسل 🍯\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:3SLList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:3SLName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة العسل' or text == 'مسح قائمه العسل':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:3SLList:{m.chat.id}'):
         return m.reply(f'{k} قائمة العسل فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة العسل')
         for cake in r.smembers(f'{Dev_Esraa}:3SLList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:3SLList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:3SLName:{cake}')

   ################# 3SL #################
   
   ################# ZQ #################
   if text == 'رفع زق':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:ZQList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} زق من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:ZQList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:ZQName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته زق 💩')
   
   if text == 'تنزيل زق':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:ZQList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو زق من قبل')
       else:
         r.srem(f'{Dev_Esraa}:ZQList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:ZQName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من زق')
   
   if text == 'قائمه الزق' or text == 'قائمة الزق':
     if not r.smembers(f'{Dev_Esraa}:ZQList:{m.chat.id}'):
       return m.reply(f'{k} قائمة الزق فاضية')
     else:
       txt = '- قائمة الزق 💩\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:ZQList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:ZQName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة الزق' or text == 'مسح قائمه الزق':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:ZQList:{m.chat.id}'):
         return m.reply(f'{k} قائمة الزق فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة الزق')
         for cake in r.smembers(f'{Dev_Esraa}:ZQList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:ZQList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:ZQName:{cake}')

   ################# ZQ #################
   
   ################# 7MR #################
   if text == 'رفع حمار':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:7MRList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} حمار من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:7MRList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:7MRName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته حمار 🦓')
   
   if text == 'تنزيل حمار':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:7MRList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو حمار من قبل')
       else:
         r.srem(f'{Dev_Esraa}:7MRList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:7MRName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من حمار')
   
   if text == 'قائمه الحمير' or text == 'قائمة الحمير':
     if not r.smembers(f'{Dev_Esraa}:7MRList:{m.chat.id}'):
       return m.reply(f'{k} قائمة الحمير فاضية')
     else:
       txt = '- قائمة الحمير 🦓\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:7MRList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:7MRName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة الحمير' or text == 'مسح قائمه الحمير':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:7MRList:{m.chat.id}'):
         return m.reply(f'{k} قائمة الحمير فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة الحمير')
         for cake in r.smembers(f'{Dev_Esraa}:7MRList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:7MRList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:7MRName:{cake}')

   ################# 7MR #################
   
   ################# COW #################
   if text == 'رفع بقرة' or text == 'رفع بقره':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:COWList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} بقرة من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:COWList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:COWName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته بقرة 🐄')
   
   if text == 'تنزيل بقرة' or text == 'تنزيل بقره':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:COWList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو بقرة من قبل')
       else:
         r.srem(f'{Dev_Esraa}:COWList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:COWName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من بقرة')
   
   if text == 'قائمه البقر' or text == 'قائمة البقر':
     if not r.smembers(f'{Dev_Esraa}:COWList:{m.chat.id}'):
       return m.reply(f'{k} قائمة البقر فاضية')
     else:
       txt = '- قائمة البقر 🐄\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:COWList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:COWName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة البقر' or text == 'مسح قائمه البقر':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:COWList:{m.chat.id}'):
         return m.reply(f'{k} قائمة البقر فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة البقر')
         for cake in r.smembers(f'{Dev_Esraa}:COWList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:COWList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:COWName:{cake}')

   ################# COW #################
   
   ################# DOG #################
   if text == 'رفع كلب':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:DOGList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} كلب من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:DOGList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:DOGName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته كلب 🐩')
   
   if text == 'تنزيل كلب':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:DOGList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو كلب من قبل\n☆')
       else:
         r.srem(f'{Dev_Esraa}:DOGList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:DOGName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من كلب')
   
   if text == 'قائمه الكلاب' or text == 'قائمة الكلاب':
     if not r.smembers(f'{Dev_Esraa}:DOGList:{m.chat.id}'):
       return m.reply(f'{k} قائمة الكلاب فاضية')
     else:
       txt = '- قائمة الكلاب 🐩\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:DOGList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:DOGName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة الكلاب' or text == 'مسح قائمه الكلاب':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:DOGList:{m.chat.id}'):
         return m.reply(f'{k} قائمة الكلاب فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة الكلاب')
         for cake in r.smembers(f'{Dev_Esraa}:DOGList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:DOGList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:DOGName:{cake}')

   ################# DOG #################
   
   ################# MON #################
   if text == 'رفع قرد':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:MONList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} قرد من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:MONList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:MONName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته قرد 🐒')
   
   if text == 'تنزيل قرد':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:MONList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو قرد من قبل')
       else:
         r.srem(f'{Dev_Esraa}:MONList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:MONName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من قرد')
   
   if text == 'قائمه القرود' or text == 'قائمة القرود':
     if not r.smembers(f'{Dev_Esraa}:MONList:{m.chat.id}'):
       return m.reply(f'{k} قائمة القرود فاضية')
     else:
       txt = '- قائمة القرود 🐒\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:MONList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:MONName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة القرود' or text == 'مسح قائمه القرود':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:MONList:{m.chat.id}'):
         return m.reply(f'{k} قائمة القرود فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة القرود')
         for cake in r.smembers(f'{Dev_Esraa}:MONList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:MONList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:MONName:{cake}')

   ################# MON #################
   
   ################# TES #################
   if text == 'رفع تيس':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:TESList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} تيس من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:TESList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:TESName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته تيس 🐐')
   
   if text == 'تنزيل تيس':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:TESList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو تيس من قبل')
       else:
         r.srem(f'{Dev_Esraa}:TESList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:TESName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من تيس')
   
   if text == 'قائمه التيس' or text == 'قائمة التيس':
     if not r.smembers(f'{Dev_Esraa}:TESList:{m.chat.id}'):
       return m.reply(f'{k} قائمة التيوس فاضية')
     else:
       txt = '- قائمة التيوس 🐐\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:TESList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:TESName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة التيس' or text == 'مسح قائمه التيس':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:TESList:{m.chat.id}'):
         return m.reply(f'{k} قائمة التيوس فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة التيوس')
         for cake in r.smembers(f'{Dev_Esraa}:TESList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:TESList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:TESName:{cake}')

   ################# TES #################
   
   
   ################# TOR #################
   if text == 'رفع ثور':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:TORList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ثور من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:TORList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:TORName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته ثور 🐂')
   
   if text == 'تنزيل ثور':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:TORList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو ثور من قبل')
       else:
         r.srem(f'{Dev_Esraa}:TORList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:TORName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من ثور')
   
   if text == 'قائمه الثور' or text == 'قائمة الثور':
     if not r.smembers(f'{Dev_Esraa}:TORList:{m.chat.id}'):
       return m.reply(f'{k} قائمة الثور فاضية')
     else:
       txt = '- قائمة الثور 🐂\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:TORList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:TORName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة الثور' or text == 'مسح قائمه الثور':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:TORList:{m.chat.id}'):
         return m.reply(f'{k} قائمة الثور فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة الثور')
         for cake in r.smembers(f'{Dev_Esraa}:TORList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:TORList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:TORName:{cake}')

   ################# TOR #################
   
   
   ################# B3S #################
   if text == 'رفع باعوص':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:B3SList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} باعوص من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:B3SList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:B3SName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته باعوص 🏅')
   
   if text == 'تنزيل باعوص':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:B3SList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو باعوص من قبل')
       else:
         r.srem(f'{Dev_Esraa}:B3SList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:B3SName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من باعوص')
   
   if text == 'قائمه البواعيص' or text == 'قائمة البواعيص':
     if not r.smembers(f'{Dev_Esraa}:B3SList:{m.chat.id}'):
       return m.reply(f'{k} قائمة البواعيص فاضية')
     else:
       txt = '- قائمة البواعيص 🏅\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:B3SList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:B3SName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة البواعيص' or text == 'مسح قائمه البواعيص':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:B3SList:{m.chat.id}'):
         return m.reply(f'{k} قائمة البواعيص فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة البواعيص')
         for cake in r.smembers(f'{Dev_Esraa}:B3SList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:B3SList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:B3SName:{cake}')

   ################# B3S #################
   
   ################# DJJ #################
   if text == 'رفع دجاجه' or text == 'رفع دجاجة':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:DJJList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} دجاجه من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:DJJList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:DJJName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته دجاجه 🐓')
   
   if text == 'تنزيل دجاجه' or text == 'تنزيل دجاجة':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:DJJList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو دجاجه من قبل')
       else:
         r.srem(f'{Dev_Esraa}:DJJList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:DJJName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من دجاجه')
   
   if text == 'قائمه الدجاج' or text == 'قائمة الدجاج':
     if not r.smembers(f'{Dev_Esraa}:DJJList:{m.chat.id}'):
       return m.reply(f'{k} قائمة الدجاج فاضية')
     else:
       txt = '- قائمة الدجاج 🐓\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:DJJList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:DJJName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة الدجاج' or text == 'مسح قائمه الدجاج':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:DJJList:{m.chat.id}'):
         return m.reply(f'{k} قائمة الدجاج فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة الدجاج')
         for cake in r.smembers(f'{Dev_Esraa}:DJJList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:DJJList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:DJJName:{cake}')

   ################# DJJ #################
   
   ################# HTF #################
   if text == 'رفع هطف':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:HTFList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} هطف من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:HTFList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:HTFName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته هطف 🧱')
   
   if text == 'تنزيل هطف':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:HTFList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو هطف من قبل')
       else:
         r.srem(f'{Dev_Esraa}:HTFList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:HTFName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من هطف')
   
   if text == 'قائمه الهطوف' or text == 'قائمة الهطوف':
     if not r.smembers(f'{Dev_Esraa}:HTFList:{m.chat.id}'):
       return m.reply(f'{k} قائمة الهطوف فاضية')
     else:
       txt = '- قائمة الهطوف 🧱\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:HTFList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:HTFName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة الهطوف' or text == 'مسح قائمه الهطوف':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:HTFList:{m.chat.id}'):
         return m.reply(f'{k} قائمة الهطوف فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة الهطوف')
         for cake in r.smembers(f'{Dev_Esraa}:HTFList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:HTFList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:HTFName:{cake}')

   ################# HTF #################
   
   ################# SYD #################
   if text == 'رفع صياد':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:SYDList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} صياد من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:SYDList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:SYDName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته صياد 🔫')
   
   if text == 'تنزيل صياد':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:SYDList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو صياد من قبل')
       else:
         r.srem(f'{Dev_Esraa}:SYDList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:SYDName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من صياد')
   
   if text == 'قائمه الصيادين' or text == 'قائمة الصيادين':
     if not r.smembers(f'{Dev_Esraa}:SYDList:{m.chat.id}'):
       return m.reply(f'{k} قائمة الصيادين فاضية')
     else:
       txt = '- قائمة الصيادين 🔫\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:SYDList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:SYDName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة الصيادين' or text == 'مسح قائمه الصيادين':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:SYDList:{m.chat.id}'):
         return m.reply(f'{k} قائمة الصيادين فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة الصيادين')
         for cake in r.smembers(f'{Dev_Esraa}:SYDList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:SYDList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:SYDName:{cake}')

   ################# SYD #################
   
   ################# 5RF #################
   if text == 'رفع خروف':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:5RFList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} خروف من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:5RFList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:5RFName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته خروف 🐏')
   
   if text == 'تنزيل خروف':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:5RFList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو خروف من قبل')
       else:
         r.srem(f'{Dev_Esraa}:5RFList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:5RFName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من خروف')
   
   if text == 'قائمه الخرفان' or text == 'قائمة الخرفان':
     if not r.smembers(f'{Dev_Esraa}:5RFList:{m.chat.id}'):
       return m.reply(f'{k} قائمة الخرفان فاضية')
     else:
       txt = '- قائمة الخرفان 🐏\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:5RFList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:5RFName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة الخرفان' or text == 'مسح قائمه الخرفان':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:5RFList:{m.chat.id}'):
         return m.reply(f'{k} قائمة الخرفان فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة الخرفان')
         for cake in r.smembers(f'{Dev_Esraa}:5RFList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:5RFList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:5RFName:{cake}')

   ################# 5RF #################
   
   ################# TEZ #################
   if text == 'رفع طيز':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if r.sismember(f'{Dev_Esraa}:TEZList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} طيز من قبل')
       else:
         r.sadd(f'{Dev_Esraa}:TEZList:{m.chat.id}',id)
         r.set(f'{Dev_Esraa}:TEZName:{id}', mention)
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر رفعته طيز 🍑')
   
   if text == 'تنزيل طيز':
     if m.reply_to_message and m.reply_to_message.from_user:
       mention = m.reply_to_message.from_user.mention
       id = m.reply_to_message.from_user.id
       if not r.sismember(f'{Dev_Esraa}:TEZList:{m.chat.id}',id):
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} مو طيز من قبل')
       else:
         r.srem(f'{Dev_Esraa}:TEZList:{m.chat.id}',id)
         r.delete(f'{Dev_Esraa}:TEZName:{id}')
         return m.reply(f'「 ⁪⁬⁪⁬{mention} 」\n{k} ابشر نزلته من طيز')
   
   if text == 'قائمه الطيز' or text == 'قائمة الطيز':
     if not r.smembers(f'{Dev_Esraa}:TEZList:{m.chat.id}'):
       return m.reply(f'{k} قائمة الطيز فاضية')
     else:
       txt = '- قائمة الطيز 🍑\n'
       count = 1
       for cake in r.smembers(f'{Dev_Esraa}:TEZList:{m.chat.id}'):
          mention = r.get(f'{Dev_Esraa}:TEZName:{cake}')
          txt += f'{count} ➣ ⁪⁬⁪⁬{mention} ࿓ ( `{cake}` )\n'
          count += 1
       txt += ''
       return m.reply(txt, disable_web_page_preview=True)
   
   if text == 'مسح قائمة الطيز' or text == 'مسح قائمه الطيز':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.smembers(f'{Dev_Esraa}:TEZList:{m.chat.id}'):
         return m.reply(f'{k} قائمة الطيز فاضية')
       else:
         m.reply(f'{k} ابشر مسحت قائمة الطيز')
         for cake in r.smembers(f'{Dev_Esraa}:TEZList:{m.chat.id}'):
           r.srem(f'{Dev_Esraa}:TEZList:{m.chat.id}',int(cake))
           r.delete(f'{Dev_Esraa}:TEZName:{cake}')

   ################# TEZ #################
   
   ################# 🔮 #################
   
   if text == 'رفع لقلبي' and m.reply_to_message:
     return m.reply('{} رفعته لقلبك\n{} اللهم حسد 😔'.format(k,k))
   
   if text == 'تنزيل من قلبي' and m.reply_to_message:
     return m.reply('اح اح ماتوصل')
   
   ################# 🔮 #################
   
   
   
   
       
      
   
   
   