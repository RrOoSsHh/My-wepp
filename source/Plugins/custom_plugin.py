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
from helpers.gett import get_user_info


@Client.on_message(filters.text & filters.group, group=31)
def addPluginHandler(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')
    Thread(target=plugin_func,args=(c,m,k)).start()
    
def plugin_func(c,m,k):
   if not r.get(f'{m.chat.id}:enable:{Dev_Esraa}'):
        return
   if r.get(f'{m.from_user.id}:mute:{m.chat.id}{Dev_Esraa}'):  return 
   if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and not admin_pls(m.from_user.id,m.chat.id):  return
   if r.get(f'{m.from_user.id}:mute:{Dev_Esraa}'):  return 
   
   if r.get(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}'):  return
   if r.get(f'{m.chat.id}:addCustom:{m.from_user.id}{Dev_Esraa}'):  return 
   if r.get(f'{m.chat.id}:delCustom:{m.from_user.id}{Dev_Esraa}') or r.get(f'{m.chat.id}:delCustomG:{m.from_user.id}{Dev_Esraa}'):  return 
   text = m.text
   name = r.get(f'{Dev_Esraa}:BotName') if r.get(f'{Dev_Esraa}:BotName') else 'ماكس'
   text = strip_botname(text, name)
   if r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}'):
       text = r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}')
   if r.get(f'Custom:{Dev_Esraa}&text={text}'):
       text = r.get(f'Custom:{Dev_Esraa}&text={text}')
   
   if r.get(f'{m.from_user.id}:setAddP4:{m.chat.id}{Dev_Esraa}') or r.get(f'{m.from_user.id}:setAddP:{m.chat.id}{Dev_Esraa}') or r.get(f'{m.from_user.id}:setAddP2:{m.chat.id}{Dev_Esraa}') or r.get(f'{m.from_user.id}:setAddP3:{m.chat.id}{Dev_Esraa}') or r.get(f'{m.from_user.id}:setAddP4:{m.chat.id}{Dev_Esraa}') or r.get(f'{m.from_user.id}:setDelp:{m.chat.id}{Dev_Esraa}'):
     if text == 'الغاء':
       m.reply(f'{k} ابشر ياعيني لغيت كلشي')
       r.delete(f'{m.from_user.id}:setAddP:{m.chat.id}{Dev_Esraa}')
       r.delete(f'{m.from_user.id}:setAddP2:{m.chat.id}{Dev_Esraa}')
       r.delete(f'{m.from_user.id}:setAddP3:{m.chat.id}{Dev_Esraa}')
       r.delete(f'{m.from_user.id}:setAddP4:{m.chat.id}{Dev_Esraa}')
       r.delete(f'{m.from_user.id}:setDelp:{m.chat.id}{Dev_Esraa}')
       return 
     
   if text == 'اضف ميزة' or text == 'اضف ميزه':
     if devp_pls(m.from_user.id,m.chat.id):
        r.set(f'{m.from_user.id}:setAddP:{m.chat.id}{Dev_Esraa}',1)
        return m.reply(f'{k} هلا عيني ارسل اسم الميزة الحين')
   
   if r.get(f'{m.from_user.id}:setAddP:{m.chat.id}{Dev_Esraa}') and devp_pls(m.from_user.id,m.chat.id) and len(m.text.split()) == 1:
      r.delete(f'{m.from_user.id}:setAddP:{m.chat.id}{Dev_Esraa}')
      r.set(f'{m.from_user.id}:setAddP2:{m.chat.id}{Dev_Esraa}',m.text)
      return m.reply(f'{k} تمام عيني ارسل نوع الميزة الحين\n{k} صوت\n{k} فيديو\n{k} صور\n{k} قيفات\n{k} بصمات')
   
   if text in ['صوره','فيديو','متحركه','بصمه','صوت'] and r.get(f'{m.from_user.id}:setAddP2:{m.chat.id}{Dev_Esraa}') and devp_pls(m.from_user.id,m.chat.id):
      miza = r.get(f'{m.from_user.id}:setAddP2:{m.chat.id}{Dev_Esraa}')
      r.delete(f'{m.from_user.id}:setAddP2:{m.chat.id}{Dev_Esraa}')
      r.set(f'{m.from_user.id}:setAddP3:{m.chat.id}{Dev_Esraa}',f'miza={miza}&&type={m.text}')
      return m.reply(f'{k} ارسل يوزر القناة الحين')
   
   if r.get(f'{m.from_user.id}:setAddP3:{m.chat.id}{Dev_Esraa}') and devp_pls(m.from_user.id,m.chat.id):
      miza = r.get(f'{m.from_user.id}:setAddP3:{m.chat.id}{Dev_Esraa}')
      miza += f'&&channel={m.text.replace("@","")}'
      r.delete(f'{m.from_user.id}:setAddP3:{m.chat.id}{Dev_Esraa}')
      r.set(f'{m.from_user.id}:setAddP4:{m.chat.id}{Dev_Esraa}', miza)
      return m.reply(f'{k} ارسل الحين ايديات الرسايل العشوائية\n{k} مثال 1 - 100')
   
   if r.get(f'{m.from_user.id}:setAddP4:{m.chat.id}{Dev_Esraa}') and devp_pls(m.from_user.id,m.chat.id):
      miza = r.get(f'{m.from_user.id}:setAddP4:{m.chat.id}{Dev_Esraa}')
      id1 = int(m.text.split('-')[0])
      id2 = int(m.text.split('-')[1])
      r.delete(f'{m.from_user.id}:setAddP4:{m.chat.id}{Dev_Esraa}')
      miza_name = miza.split('miza=')[1].split('&&')[0]
      miza_type = miza.split('&&type=')[1].split('&&')[0]
      miza_channel = miza.split('&&channel=')[1].split('&&')[0]
      r.set(f'{miza_name}:customPlugin:{Dev_Esraa}', f'type={miza_type}&&channel={miza_channel}&&random={id1}_{id2}')
      r.sadd(f'customPlugins:{Dev_Esraa}', miza_name)
      return m.reply(f'{k} ابشر ضفت الميزة ( {miza_name} )\n{k} نوع الميزة {miza_type}\n{k} قناة الميزة ( @{miza_channel} )')
   
   if text == 'مسح ميزة' or text == 'مسح ميزه':
     if devp_pls(m.from_user.id,m.chat.id):
        r.set(f'{m.from_user.id}:setDelp:{m.chat.id}{Dev_Esraa}',1)
        return m.reply(f'{k} هلا عيني ارسل اسم الميزة الحين')
        
   if r.get(f'{m.from_user.id}:setDelp:{m.chat.id}{Dev_Esraa}') and devp_pls(m.from_user.id,m.chat.id):
     if not r.get(f'{m.text}:customPlugin:{Dev_Esraa}'):
       r.delete(f'{m.from_user.id}:setDelp:{m.chat.id}{Dev_Esraa}')
       return m.reply(f'{k} مافي ميزة بهالأسم')
     else:
       r.srem(f'customPlugins:{Dev_Esraa}', m.text)
       r.delete(f'{m.text}:customPlugin:{Dev_Esraa}')
       r.delete(f'{m.from_user.id}:setDelp:{m.chat.id}{Dev_Esraa}')
       r.delete(f'{m.text}:customPluginD:{Dev_Esraa}{m.chat.id}')
       return m.reply(f'{k} الميزة ( {m.text} ) مسحتها .')
   
   if text == 'المميزات المضافه':
     if devp_pls(m.from_user.id,m.chat.id):
       if not r.smembers(f'customPlugins:{Dev_Esraa}'):
         return m.reply(f'{k} مافي ولا ميزة مضافة')
       else:
         text = 'المميزات المضافه:\n━━━━━━━━━\n'
         count = 1
         for miza in r.smembers(f'customPlugins:{Dev_Esraa}'):
            text += f'{count}) - {miza}\n'
            count += 1
         text += ''
         return m.reply(text)
   
   if r.get(f'{m.text}:customPlugin:{Dev_Esraa}'):
      if r.get(f'{m.text}:customPluginD:{Dev_Esraa}{m.chat.id}'):
         return
      else:
         miza = r.get(f'{m.text}:customPlugin:{Dev_Esraa}')
         type = miza.split('type=')[1].split('&&')[0]
         channel = miza.split('&&channel=')[1].split('&&')[0]
         random1 = int(miza.split('&&random=')[1].split('_')[0])
         random2 = int(miza.split('&&random=')[1].split('_')[1])
         rand = random.randint(random1,random2)
         if type == 'صوره':
            m.reply_photo(f'https://t.me/{channel}/{rand}')
         
         if type == 'فيديو':
            m.reply_video(f'https://t.me/{channel}/{rand}')
        
         if type == 'متحركه':
            m.reply_animation(f'https://t.me/{channel}/{rand}')
         
         if type == 'بصمه':
            m.reply_voice(f'https://t.me/{channel}/{rand}')
         
         if type == 'صوت':
            m.reply_audio(f'https://t.me/{channel}/{rand}')
   
   if text.startswith('تعطيل ') and len(text.split()) == 2:
      miza = text.split()[1]
      if r.get(f'{miza}:customPlugin:{Dev_Esraa}'):
        if not owner_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .') 
        else:
          if r.get(f'{miza}:customPluginD:{Dev_Esraa}{m.chat.id}'):
            return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ميزة {miza} معطله من قبل')
          else:
            r.set(f'{miza}:customPluginD:{Dev_Esraa}{m.chat.id}',1)
            return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت ميزة {miza}')
   
   if text.startswith('تفعيل ') and len(text.split()) == 2:
      miza = text.split()[1]
      if r.get(f'{miza}:customPlugin:{Dev_Esraa}'):
        if not owner_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .') 
        else:
          if not r.get(f'{miza}:customPluginD:{Dev_Esraa}{m.chat.id}'):
            return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ميزة {miza} مفعله من قبل')
          else:
            r.delete(f'{miza}:customPluginD:{Dev_Esraa}{m.chat.id}')
            return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت ميزة {miza}')
   
            
            
          
   
   
   
   
      
   