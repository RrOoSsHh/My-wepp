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


@Client.on_message(filters.text & filters.group, group=7)
def ranksCommandsHandler(c,m):
   k = r.get(f'{Dev_Esraa}:botkey')
   Thread(target=ranks_reply_promote,args=(c,m,k)).start()
   

def ranks_reply_promote(c,m,k):
    if not r.get(f'{m.chat.id}:enable:{Dev_Esraa}'):  return
    if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and not admin_pls(m.from_user.id,m.chat.id):  return 
    if r.get(f'{m.from_user.id}:mute:{m.chat.id}{Dev_Esraa}'):  return 
    if r.get(f'{m.from_user.id}:mute:{Dev_Esraa}'):  return 
    if r.get(f'{m.chat.id}:addCustom:{m.from_user.id}{Dev_Esraa}'):  return 
    if r.get(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}'):  return 
    if r.get(f'{m.chat.id}:delCustom:{m.from_user.id}{Dev_Esraa}') or r.get(f'{m.chat.id}:delCustomG:{m.from_user.id}{Dev_Esraa}'):  return 
    text = m.text
    name = r.get(f'{Dev_Esraa}:BotName') if r.get(f'{Dev_Esraa}:BotName') else 'ماكس'
    text = strip_botname(text, name)
    if r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}'):
       text = r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}')
    if r.get(f'Custom:{Dev_Esraa}&text={text}'):
       text = r.get(f'Custom:{Dev_Esraa}&text={text}')
    if isLockCommand(m.from_user.id, m.chat.id, text): return
    if text == 'تعطيل الرفع':
      if not owner_pls(m.from_user.id, m.chat.id):
        return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
      else:
        if r.get(f'{m.chat.id}:disableRanks:{Dev_Esraa}'):
          return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الرفع معطل من قبل')
        else:
          r.set(f'{m.chat.id}:disableRanks:{Dev_Esraa}', 1)
          return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت الرفع')
    
    if text == 'تفعيل الرفع':
      if not owner_pls(m.from_user.id, m.chat.id):
        return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
      else:
        if not r.get(f'{m.chat.id}:disableRanks:{Dev_Esraa}'):
          return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الرفع مفعل من قبل')
        else:
          r.delete(f'{m.chat.id}:disableRanks:{Dev_Esraa}')
          return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت الرفع')
    
    cid = m.chat.id
    
    if r.get(f'{m.chat.id}:disableRanks:{Dev_Esraa}'):  return
    rank = get_rank(m.from_user.id, m.chat.id)
    if text.startswith('رفع Dev '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return
        if not devp_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev🎖️ 〗فقط .')
        if len(text.split()) == 4:
           user = text.split()[3]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        '''
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        '''
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        
           
        if r.get(f'{id}:rankDEV2:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مرفوع Dev²🎖️ من قبل')
        else:
          r.set(f'{id}:rankDEV2:{Dev_Esraa}', 1)
          r.sadd(f'{Dev_Esraa}DEV2', id)
          return m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار Dev²🎖')
          if r.get(f'{id}:mute:{Dev_Esraa}'):
            r.delete(f'{id}:mute:{Dev_Esraa}')
            r.srem(f'listMUTE:{Dev_Esraa}', id)
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
    
    if text == 'رفع Dev' and m.reply_to_message and m.reply_to_message.from_user:
        if not devp_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev🎖️ 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')        
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')           
        if r.get(f'{id}:rankDEV2:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مرفوع Dev²🎖️ من قبل')
        else:
          r.set(f'{id}:rankDEV2:{Dev_Esraa}', 1)
          r.sadd(f'{Dev_Esraa}DEV2', id)
          return m.reply(f'{k} الحلو 「 {mention}\n{k} رفعته صار Dev²🎖')
          if r.get(f'{id}:mute:{Dev_Esraa}'):
            r.delete(f'{id}:mute:{Dev_Esraa}')
            r.srem(f'listMUTE:{Dev_Esraa}', id)
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
          
    if text.startswith('رفع MY '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return False
        if not dev2_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev²🎖️ 〗فقط .')
        if len(text.split()) == 3:
           user = text.split()[2]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        '''
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        '''
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if r.get(f'{id}:rankDEV:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مرفوع Myth🎖️ من قبل')
        else:
          r.set(f'{id}:rankDEV:{Dev_Esraa}', 1)
          r.sadd(f'{Dev_Esraa}DEV', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار Myth🎖️')
          if r.get(f'{id}:mute:{Dev_Esraa}'):
            r.delete(f'{id}:mute:{Dev_Esraa}')
            r.srem(f'listMUTE:{Dev_Esraa}', id)
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
    
    if text == 'رفع MY' and m.reply_to_message and m.reply_to_message.from_user:
        if not dev2_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev²🎖️ 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')        
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if r.get(f'{id}:rankDEV:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مرفوع Myth🎖️ من قبل')
        else:
          r.set(f'{id}:rankDEV:{Dev_Esraa}', 1)
          r.sadd(f'{Dev_Esraa}DEV', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار Myth🎖️')
          if r.get(f'{id}:mute:{Dev_Esraa}'):
            r.delete(f'{id}:mute:{Dev_Esraa}')
            r.srem(f'listMUTE:{Dev_Esraa}', id)
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
    
    cid = m.chat.id
    
    if text.startswith('رفع مالك اساسي '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return
        if not ggowner_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 مالك القروب وفوق 〗فقط .')
        if len(text.split()) == 4:
           user = text.split()[3]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        '''
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        '''
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')           
        if r.get(f'{cid}:rankGOWNER:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مالك اساسي من قبل')
        else:
          r.set(f'{cid}:rankGOWNER:{id}{Dev_Esraa}', 1)
          r.sadd(f'{cid}:listGOWNER:{Dev_Esraa}', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار مالك اساسي')
          if r.get(f'{id}:mute:{Dev_Esraa}'):
            r.delete(f'{id}:mute:{Dev_Esraa}')
            r.srem(f'listMUTE:{Dev_Esraa}', id)
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
          return 
    
    if text == 'رفع مالك اساسي' and m.reply_to_message and m.reply_to_message.from_user:
        if not ggowner_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 مالك القروب وفوق 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention       
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')           
        if r.get(f'{cid}:rankGOWNER:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مالك اساسي من قبل')
        else:
          r.set(f'{cid}:rankGOWNER:{id}{Dev_Esraa}', 1)
          r.sadd(f'{cid}:listGOWNER:{Dev_Esraa}', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار مالك اساسي')
          if r.get(f'{id}:mute:{Dev_Esraa}'):
            r.delete(f'{id}:mute:{Dev_Esraa}')
            r.srem(f'listMUTE:{Dev_Esraa}', id)
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
          return 
    
    if text.startswith('رفع مالك '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return
        if not gowner_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
        if len(text.split()) == 3:
           user = text.split()[2]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        '''
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        '''
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if r.get(f'{cid}:rankOWNER:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مالك من قبل')
        else:
          r.set(f'{cid}:rankOWNER:{id}{Dev_Esraa}', 1)
          r.sadd(f'{cid}:listOWNER:{Dev_Esraa}', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار مالك')
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
    
    if text == 'رفع مالك' and m.reply_to_message and m.reply_to_message.from_user:
        if not gowner_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if r.get(f'{cid}:rankOWNER:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مرفوع مالك من قبل')
        else:
          r.set(f'{cid}:rankOWNER:{id}{Dev_Esraa}', 1)
          r.sadd(f'{cid}:listOWNER:{Dev_Esraa}', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار مالك')
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
    
    
    if text.startswith('رفع مدير '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return
        if not owner_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
        if len(text.split()) == 3:
           user = text.split()[2]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        '''
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        '''
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')           
        if r.get(f'{cid}:rankMOD:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مرفوع مدير من قبل')
        else:
          r.set(f'{cid}:rankMOD:{id}{Dev_Esraa}', 1)
          r.sadd(f'{cid}:listMOD:{Dev_Esraa}', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار مدير')
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
    
    if text == 'رفع مدير' and m.reply_to_message and m.reply_to_message.from_user:
        if not owner_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')           
        if r.get(f'{cid}:rankMOD:{id}{Dev_Esraa}'):
          return m.reply(f'المستخدم ↤ {mention}\n{k} مدير من قبل')
        else:
          r.set(f'{cid}:rankMOD:{id}{Dev_Esraa}', 1)
          r.sadd(f'{cid}:listMOD:{Dev_Esraa}', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار مدير')
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
    
    if text.startswith('رفع ادمن '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return
        if not mod_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .')
        if len(text.split()) == 3:
           user = text.split()[2]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        '''
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        '''
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
           
        if r.get(f'{cid}:rankADMIN:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} ادمن من قبل')
        else:
          r.set(f'{cid}:rankADMIN:{id}{Dev_Esraa}', 1)
          r.sadd(f'{cid}:listADMIN:{Dev_Esraa}', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار ادمن')
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
    
    if text == 'رفع ادمن' and m.reply_to_message and m.reply_to_message.from_user:        
        if not mod_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
           
        if r.get(f'{cid}:rankADMIN:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} ادمن من قبل')
        else:
          r.set(f'{cid}:rankADMIN:{id}{Dev_Esraa}', 1)
          r.sadd(f'{cid}:listADMIN:{Dev_Esraa}', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار ادمن')
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
    
    if text.startswith('رفع مميز '):
      if not '@' in text and not re.findall('[0-9]+', text):
          return
      if not admin_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
      else:
        if len(text.split()) == 3:
           user = text.split()[2]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        '''
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        '''
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if r.get(f'{cid}:rankPRE:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مميز من قبل')
        else:
          r.set(f'{cid}:rankPRE:{id}{Dev_Esraa}', 1)
          r.sadd(f'{cid}:listPRE:{Dev_Esraa}', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار مميز')
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
    
    if text == 'رفع مميز' and m.reply_to_message and m.reply_to_message.from_user:
      if not admin_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .')
      else:
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف ارفع نفسي')
        if id == m.from_user.id:
           return m.reply(f'{k} هطف تبي ترفع نفسك؟')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if r.get(f'{cid}:rankPRE:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مميز من قبل')
        else:
          r.set(f'{cid}:rankPRE:{id}{Dev_Esraa}', 1)
          r.sadd(f'{cid}:listPRE:{Dev_Esraa}', id)
          m.reply(f'{k} الحلو 「 {mention} 」\n{k} رفعته صار مميز')
          if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
          
    
    
    
@Client.on_message(filters.text & filters.group, group=8)
def ranksCommandsHandlerDemote(c,m):
   k = r.get(f'{Dev_Esraa}:botkey')
   ranks_reply_demote(c,m,k)


def ranks_reply_demote(c,m,k):
    if not r.get(f'{m.chat.id}:enable:{Dev_Esraa}'):  return
    if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and not admin_pls(m.from_user.id,m.chat.id):  return 
    if r.get(f'{m.from_user.id}:mute:{m.chat.id}{Dev_Esraa}'):  return 
    if r.get(f'{m.from_user.id}:mute:{Dev_Esraa}'):  return 
    if r.get(f'{m.chat.id}:addCustom:{m.from_user.id}{Dev_Esraa}'):  return 
    if r.get(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}'):  return 
    if r.get(f'{m.chat.id}:delCustom:{m.from_user.id}{Dev_Esraa}') or r.get(f'{m.chat.id}:delCustomG:{m.from_user.id}{Dev_Esraa}'):  return 
    text = m.text
    name = r.get(f'{Dev_Esraa}:BotName') if r.get(f'{Dev_Esraa}:BotName') else 'ماكس'
    text = strip_botname(text, name)
    if r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}'):
       text = r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}')
    if r.get(f'Custom:{Dev_Esraa}&text={text}'):
       text = r.get(f'Custom:{Dev_Esraa}&text={text}')
    if isLockCommand(m.from_user.id, m.chat.id, text): return
    rank = get_rank(m.from_user.id, m.chat.id)
    cid = m.chat.id
    
    if text == 'تنزيل Dev' and m.reply_to_message and m.reply_to_message.from_user:
        if not devp_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev²🎖️ 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention     
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')           
        if not r.get(f'{id}:rankDEV2:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو Dev²🎖')
        else:
          r.delete(f'{id}:rankDEV2:{Dev_Esraa}')
          r.srem(f'{Dev_Esraa}DEV2', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من Dev²🎖')
    
    if text.startswith('تنزيل Dev '):
      if not '@' in text and not re.findall('[0-9]+', text):
          return
      if not devp_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev🎖️ 〗فقط .')
      else:
        if len(text.split()) == 4:
           user = text.split()[3]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        '''
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        '''
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')           
        if not r.get(f'{id}:rankDEV2:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو Dev²🎖')
        else:
          r.delete(f'{id}:rankDEV2:{Dev_Esraa}')
          r.srem(f'{Dev_Esraa}DEV2', id)
          return m.reply(f'「 {mention} 」\n{k} نزلته من Dev²🎖')
          
    if text == 'تنزيل MY'  and m.reply_to_message and m.reply_to_message.from_user:
        if not dev2_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev²🎖️ 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')        
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')           
        if not r.get(f'{id}:rankDEV:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو Myth🎖️ من قبل')
        else:
          r.delete(f'{id}:rankDEV:{Dev_Esraa}')
          r.srem(f'{Dev_Esraa}DEV', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من Myth🎖️')
    
    if text.startswith('تنزيل MY '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return
        if not dev2_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev²🎖️ 〗فقط .')
        if len(text.split()) == 3:
           user = text.split()[2]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        '''
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        '''
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')
        
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
           
        if not r.get(f'{id}:rankDEV:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو Myth🎖️ من قبل')
        else:
          r.delete(f'{id}:rankDEV:{Dev_Esraa}')
          r.srem(f'{Dev_Esraa}DEV', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من Myth🎖️')
    
    
    
    if text == 'تنزيل مالك اساسي' and m.reply_to_message and m.reply_to_message.from_user:
        if not ggowner_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 مالك القروب وفوق 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention        
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')
        if not r.get(f'{cid}:rankGOWNER:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مالك اساسي')
        else:
          r.delete(f'{cid}:rankGOWNER:{id}{Dev_Esraa}')
          r.srem(f'{cid}:listGOWNER:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من المالك الاساسي')
    
    if text.startswith('تنزيل مالك اساسي '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return
        if not ggowner_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 مالك القروب وفوق 〗فقط .')
        if len(text.split()) == 4:
           user = text.split()[3]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        '''
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        '''
        
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')
        if not r.get(f'{cid}:rankGOWNER:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مالك اساسي')
        else:
          r.delete(f'{cid}:rankGOWNER:{id}{Dev_Esraa}')
          r.srem(f'{cid}:listGOWNER:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من المالك الاساسي')
    
    
    if text.startswith('تنزيل مالك '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return
        if not gowner_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
        if len(text.split()) == 3:
           user = text.split()[2]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')        
        '''
        if m.reply_to_message and m.reply_to_message.from_user:
           id = m.reply_to_message.from_user.id
           mention = m.reply_to_message.from_user.mention
        '''        
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')        
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')        
        if not r.get(f'{cid}:rankOWNER:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مالك من قبل')
        else:
          r.delete(f'{cid}:rankOWNER:{id}{Dev_Esraa}')
          r.srem(f'{cid}:listOWNER:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من المالك')
    
    if text == 'تنزيل مالك' and m.reply_to_message and m.reply_to_message.from_user:    
        if not gowner_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention     
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')        
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')        
        if not r.get(f'{cid}:rankOWNER:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مالك من قبل')
        else:
          r.delete(f'{cid}:rankOWNER:{id}{Dev_Esraa}')
          r.srem(f'{cid}:listOWNER:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من المالك')

    if text.startswith('تنزيل مدير '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return 
        if not owner_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
        if len(text.split()) == 3:
           user = text.split()[2]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')
        
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
           
        if not r.get(f'{cid}:rankMOD:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مدير من قبل')
        else:
          r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
          r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من رتبة المدير')
    
    if text == 'تنزيل مدير' and m.reply_to_message and m.reply_to_message.from_user:
        if not owner_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')
        
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
           
        if not r.get(f'{cid}:rankMOD:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مدير من قبل')
        else:
          r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
          r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من رتبة المدير')
    
    if text.startswith('تنزيل ادمن '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return 
        if not mod_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .')
        if len(text.split()) == 3:
           user = text.split()[2]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if not r.get(f'{cid}:rankADMIN:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو ادمن من قبل')
        else:
          r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
          r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من رتبة الادمن')
    
    if text == 'تنزيل ادمن' and m.reply_to_message and m.reply_to_message.from_user:
        if not mod_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if not r.get(f'{cid}:rankADMIN:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو ادمن من قبل')
        else:
          r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
          r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من رتبة الادمن')
    
    if text.startswith('تنزيل مميز '):
        if not '@' in text and not re.findall('[0-9]+', text):
          return 
        if not admin_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
        if len(text.split()) == 3:
           user = text.split()[2]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
        
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if not r.get(f'{cid}:rankPRE:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مميز من قبل')
        else:
          r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
          r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من المميزين')
    
    if text == 'تنزيل مميز' and m.reply_to_message and m.reply_to_message.from_user:
        if not admin_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')
        if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
        if not r.get(f'{cid}:rankPRE:{id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مميز من قبل')
        else:
          r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
          r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من المميزين')
    
    if text.startswith('تنزيل الكل '):
       if not '@' in text and not re.findall('[0-9]+', text):
          return 
       if not mod_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .')
       
       if len(text.split()) == 3:
           user = text.split()[2]
           if user.startswith('@'):
              try:
                 get = c.get_chat(user)
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا اليوزر')
           else:
              try:
                 get = c.get_chat(int(user))
                 mention = f'[{get.first_name}](tg://user?id={get.id})'
                 id = get.id
              except:
                 return m.reply(f'{k} مافيه عضو بهذا الآيدي')
       
       if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
       if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')
       if devp_pls(m.from_user.id,m.chat.id):
          rank = get_rank(id,cid)
          if id == m.from_user.id:
             return m.reply(f'{k} مافيك تنزل نفسك')
          if not rank == 'عضو' and not id in [7716872374]:
              m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
              r.delete(f'{id}:rankDEV2:{Dev_Esraa}')
              r.srem(f'{Dev_Esraa}DEV2', id)
              r.delete(f'{id}:rankDEV:{Dev_Esraa}')
              r.srem(f'{Dev_Esraa}DEV', id)
              r.delete(f'{cid}:rankGOWNER:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listGOWNER:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankOWNER:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listOWNER:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
              return
          if id in [7716872374]:
              return m.reply(f'{k} مايمديك تستخدم الأمر على مبرمج السورس')
          else:
              return m.reply(f'{k} ماله رتبة')
       
       if dev2_pls(m.from_user.id, m.chat.id):
          rank = get_rank(id,cid)
          if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [7716872374]:
              m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank} ')
              r.delete(f'{id}:rankDEV:{Dev_Esraa}')
              r.srem(f'{Dev_Esraa}DEV', id)
              r.delete(f'{cid}:rankGOWNER:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listGOWNER:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankOWNER:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listOWNER:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
              return
          if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')):
              return m.reply(f'{k} رتبته اعلى منك')
          else:
              return m.reply(f'{k} ماله رتبة')

       if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [7716872374] and not r.get(
               f'{id}:rankDEV2:{Dev_Esraa}'):
           m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
           r.delete(f'{cid}:rankGOWNER:{id}{Dev_Esraa}')
           r.srem(f'{cid}:listGOWNER:{Dev_Esraa}', id)
           r.delete(f'{cid}:rankOWNER:{id}{Dev_Esraa}')
           r.srem(f'{cid}:listOWNER:{Dev_Esraa}', id)
           r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
           r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
           r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
           r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
           r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
           r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
           return
       if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')) or not r.get(
               f'{id}:rankDEV2:{Dev_Esraa}'):
           return m.reply(f'{k} رتبته اعلى منك')
       else:
           return m.reply(f'{k} ماله رتبة')
       
       if gowner_pls(m.from_user.id, m.chat.id):
          rank = get_rank(id,cid)
          if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [7716872374] and not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}') and not r.get(f'{id}:rankDEV:{Dev_Esraa}'):
              m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
              r.delete(f'{cid}:rankOWNER:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listOWNER:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
              return
          if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')) or not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}') or r.get(f'{id}:rankDEV:{Dev_Esraa}'):
              return m.reply(f'{k} رتبته اعلى منك')
          else:
              return m.reply(f'{k} ماله رتبة')
       
       if owner_pls(m.from_user.id, m.chat.id):
          rank = get_rank(id,cid)
          if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [7716872374] and not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}') and not r.get(f'{id}:rankDEV:{Dev_Esraa}') and not r.get(
                  f'{cid}:rankGOWNER:{id}{Dev_Esraa}'):
              m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
              r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
              return
          if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')) or not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}') or r.get(f'{id}:rankDEV:{Dev_Esraa}') or r.get(
                  f'{cid}:rankGOWNER:{id}{Dev_Esraa}'):
              return m.reply(f'{k} رتبته اعلى منك')
          else:
              return m.reply(f'{k} ماله رتبة')
       
       if mod_pls(m.from_user.id, m.chat.id):
          rank = get_rank(id,cid)
          if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [7716872374] and not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}') and not r.get(f'{id}:rankDEV:{Dev_Esraa}') and not r.get(
                  f'{cid}:rankGOWNER:{id}{Dev_Esraa}'):
              m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
              r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
              return
          if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')) or not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}') or r.get(f'{id}:rankDEV:{Dev_Esraa}') or r.get(
                  f'{cid}:rankGOWNER:{id}{Dev_Esraa}'):
              return m.reply(f'{k} رتبته اعلى منك')
          else:
              return m.reply(f'{k} ماله رتبة')
       
       if admin_pls(m.from_user.id, m.chat.id):
          rank = get_rank(id,cid)
          if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [7716872374] and not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}') and not r.get(f'{id}:rankDEV:{Dev_Esraa}') and not r.get(
                  f'{cid}:rankGOWNER:{id}{Dev_Esraa}') and not r.get(f'{cid}:rankOWNER:{id}{Dev_Esraa}'):
              m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
              r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
              return
          if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')) or not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}') or r.get(f'{id}:rankDEV:{Dev_Esraa}') or r.get(
                  f'{cid}:rankGOWNER:{id}{Dev_Esraa}') or r.get(f'{cid}:rankOWNER:{id}{Dev_Esraa}'):
              return m.reply(f'{k} رتبته اعلى منك')
          else:
              return m.reply(f'{k} ماله رتبة')
    
    
    if text == 'تنزيل الكل' and m.reply_to_message and m.reply_to_message.from_user:
       if not owner_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
       
       id = m.reply_to_message.from_user.id
       mention= m.reply_to_message.from_user.mention
       
       if rank == get_rank(id, cid):
           return m.reply('نفس رتبتك ترا')
       if id == int(Dev_Esraa):
           return m.reply('ركز حبيبي كيف انزل نفسي')
       if devp_pls(m.from_user.id,m.chat.id):
          rank = get_rank(id,cid)
          if id == m.from_user.id:
             return m.reply(f'{k} مافيك تنزل نفسك')
          if not rank == 'عضو' and not id in [7716872374]:
              m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
              r.delete(f'{id}:rankDEV2:{Dev_Esraa}')
              r.srem(f'{Dev_Esraa}DEV2', id)
              r.delete(f'{id}:rankDEV:{Dev_Esraa}')
              r.srem(f'{Dev_Esraa}DEV', id)
              r.delete(f'{cid}:rankGOWNER:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listGOWNER:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankOWNER:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listOWNER:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
              return
          if id in [7716872374]:
              return m.reply(f'{k} مايمديك تستخدم الأمر على مبرمج السورس')
          else:
             return m.reply(f'{k} ماله رتبة')
       
       if dev2_pls(m.from_user.id, m.chat.id):
          rank = get_rank(id,cid)
          if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [7716872374]:
              m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
              r.delete(f'{id}:rankDEV:{Dev_Esraa}')
              r.srem(f'{Dev_Esraa}DEV', id)
              r.delete(f'{cid}:rankGOWNER:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listGOWNER:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankOWNER:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listOWNER:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
              return
          if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')):
              return m.reply(f'{k} رتبته اعلى منك')
          else:
              return m.reply(f'{k} ماله رتبة')
       
       if dev_pls(m.from_user.id, m.chat.id):
          rank = get_rank(id,cid)
          if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [7716872374] and not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}'):
              m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
              r.delete(f'{cid}:rankGOWNER:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listGOWNER:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankOWNER:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listOWNER:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
              return
          if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')) or not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}'):
              return m.reply(f'{k} رتبته اعلى منك')
          else:
              return m.reply(f'{k} ماله رتبة')

       if gowner_pls(m.from_user.id, m.chat.id):
           rank = get_rank(id, cid)
           if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [
               7716872374] and not r.get(f'{id}:rankDEV2:{Dev_Esraa}') and not r.get(f'{id}:rankDEV:{Dev_Esraa}'):
               m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
               r.delete(f'{cid}:rankOWNER:{id}{Dev_Esraa}')
               r.srem(f'{cid}:listOWNER:{Dev_Esraa}', id)
               r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
               r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
               r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
               r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
               r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
               r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
               return
           if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')) or not r.get(
                   f'{id}:rankDEV2:{Dev_Esraa}') or r.get(f'{id}:rankDEV:{Dev_Esraa}'):
               return m.reply(f'{k} رتبته اعلى منك')
           else:
               return m.reply(f'{k} ماله رتبة')
       
       if owner_pls(m.from_user.id, m.chat.id):
          rank = get_rank(id,cid)
          if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [7716872374] and not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}') and not r.get(f'{id}:rankDEV:{Dev_Esraa}') and not r.get(
                  f'{cid}:rankGOWNER:{id}{Dev_Esraa}'):
              m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
              r.delete(f'{cid}:rankMOD:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listMOD:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
              r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
              r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
              return
          if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')) or not r.get(
                  f'{id}:rankDEV2:{Dev_Esraa}') or r.get(f'{id}:rankDEV:{Dev_Esraa}') or r.get(
                  f'{cid}:rankGOWNER:{id}{Dev_Esraa}'):
              return m.reply(f'{k} رتبته اعلى منك')
          else:
              return m.reply(f'{k} ماله رتبة')

       if mod_pls(m.from_user.id, m.chat.id):
           rank = get_rank(id, cid)
           if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [
               7716872374] and not r.get(f'{id}:rankDEV2:{Dev_Esraa}') and not r.get(
                   f'{id}:rankDEV:{Dev_Esraa}') and not r.get(f'{cid}:rankGOWNER:{id}{Dev_Esraa}') and not r.get(
                   f'{cid}:rankOWNER:{id}{Dev_Esraa}'):
               m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
               r.delete(f'{cid}:rankADMIN:{id}{Dev_Esraa}')
               r.srem(f'{cid}:listADMIN:{Dev_Esraa}', id)
               r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
               r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
               return
           if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')) or not r.get(
                   f'{id}:rankDEV2:{Dev_Esraa}') or r.get(f'{id}:rankDEV:{Dev_Esraa}') or r.get(
                   f'{cid}:rankGOWNER:{id}{Dev_Esraa}') or r.get(f'{cid}:rankOWNER:{id}{Dev_Esraa}'):
               return m.reply(f'{k} رتبته اعلى منك')
           else:
               return m.reply(f'{k} ماله رتبة')

       if admin_pls(m.from_user.id, m.chat.id):
           rank = get_rank(id, cid)
           if not rank == 'عضو' and not id == int(r.get(f'{Dev_Esraa}botowner')) and not id in [
               7716872374] and not r.get(f'{id}:rankDEV2:{Dev_Esraa}') and not r.get(
                   f'{id}:rankDEV:{Dev_Esraa}') and not r.get(f'{cid}:rankGOWNER:{id}{Dev_Esraa}') and not r.get(
                   f'{cid}:rankOWNER:{id}{Dev_Esraa}') and not r.get(f'{cid}:rankMOD:{id}{Dev_Esraa}'):
               m.reply(f'{k} المستخدم ↤ {mention}\n{k} نزلته من {rank}')
               r.delete(f'{cid}:rankPRE:{id}{Dev_Esraa}')
               r.srem(f'{cid}:listPRE:{Dev_Esraa}', id)
               return
           if id in [7716872374] or id == int(r.get(f'{Dev_Esraa}botowner')) or r.get(
                   f'{id}:rankDEV2:{Dev_Esraa}') or r.get(f'{id}:rankDEV:{Dev_Esraa}') or r.get(
                   f'{cid}:rankGOWNER:{id}{Dev_Esraa}') or r.get(f'{cid}:rankOWNER:{id}{Dev_Esraa}') or r.get(
                   f'{cid}:rankMOD:{id}{Dev_Esraa}'):
               return m.reply(f'{k} رتبته اعلى منك')
           else:
               return m.reply(f'{k} ماله رتبة') 