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
from pyrogram.errors import *
from helpers.botname import strip_botname
from config import *
from helpers.Ranks import *
from helpers.Ranks import isLockCommand


@Client.on_message(filters.text & filters.group, group=14)
def mutesHandler(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')
    Thread(target=mute_func,args=(c,m,k)).start()
    
    
def mute_func(c,m,k):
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

   if text == 'كتم' and m.reply_to_message and m.reply_to_message.from_user:
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if not admin_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
        if id == m.from_user.id:
           return m.reply('شفيك تبي تنزل نفسك')
        if pre_pls(id, m.chat.id):
           rank = get_rank(id,m.chat.id)
           return m.reply(f'{k} هييه مايمديك تكتم {rank} يورع!')
        if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مكتوم من قبل')
        else:
          r.set(f'{id}:mute:{m.chat.id}{Dev_Esraa}', 1)
          r.sadd(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} تم كتمه في المجموعه')
   
   if re.match("^كتم عام (.*?)$", text) and len(text.split()) ==  3:
      if not '@' in text and not re.findall('[0-9]+', text):
          return
      if not dev_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} هذا الامر يخص ( المطور وفوق ) بس')      
      user = text.split()[2]
      try:
        id = int(user)
      except:
        id = user.replace('@','')
      try:
         get = c.get_chat(user)
         mention = f'[{get.first_name}](tg://user?id={get.id})'
         id = get.id
      except:
         return m.reply(f'{k} مافيه يوزر كذا')
      if dev_pls(id, m.chat.id):
         rank = get_rank(id,m.chat.id)
         return m.reply(f'{k} هييه مايمديك تكتم {rank} يورع!')
      if r.get(f'{id}:mute:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مكتوم عام من قبل')
      else:
          r.set(f'{id}:mute:{Dev_Esraa}', 1)
          r.sadd(f'listMUTE:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} كتمته عام')

   if re.match("^كتم (.*?)$", text) and len(text.split()) == 2:
      if not '@' in text and not re.findall('[0-9]+', text):
          return
      if not admin_pls(m.from_user.id,m.chat.id):
         return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
      user = text.split()[1]
      try:
        id = int(user)
      except:
        id = user.replace('@','')
      try:
         get = c.get_chat(user)
         mention = f'[{get.first_name}](tg://user?id={get.id})'
         id = get.id
      except:
         return m.reply(f'{k} مافيه يوزر كذا')
      if id == m.from_user.id:
        return m.reply('شفيك تبي تنزل نفسك')
      if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
         return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مكتوم من قبل')
      if pre_pls(id, m.chat.id):
         rank = get_rank(id,m.chat.id)
         return m.reply(f'{k} هييه مايمديك تكتم {rank} يورع!')
      r.set(f'{id}:mute:{m.chat.id}{Dev_Esraa}', 1)
      r.sadd(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
      return m.reply(f'{k} المستخدم ↤ {mention}\n{k} كتمته')
   
   if text == 'الغاء الكتم' and m.reply_to_message and m.reply_to_message.from_user:
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if not admin_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
        if not r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مكتوم قبل')
        else:
          r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
          r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} ابشر الغيت كتمه')
   
   if re.match("^الغاء الكتم العام (.*?)$", text) and len(text.split()) ==  4:
      if not '@' in text and not re.findall('[0-9]+', text):
          return
      if not dev2_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev²🎖️ 〗فقط .')
      user = text.split()[3]
      try:
        id = int(user)
      except:
        id = user.replace('@','')
      try:
         get = c.get_chat(user)
         mention = f'[{get.first_name}](tg://user?id={get.id})'
         id = get.id
      except:
         id = re.findall('[0-9]+', text)[0] if re.findall('[0-9]+', text) else None
         if not id:  return m.reply(f"{k} مافيه مستخدم كذا")
         mention = f'[{id}](tg://user?id={id})'
      if not r.get(f'{id}:mute:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مكتوم عام من قبل')
      else:
          r.delete(f'{id}:mute:{Dev_Esraa}')
          r.srem(f'listMUTE:{Dev_Esraa}',id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} لغيت كتمته عام')

   if re.match("^الغاء الكتم (.*?)$", text) and len(text.split()) ==  3:
      if not '@' in text and not re.findall('[0-9]+', text):
          return
      if not admin_pls(m.from_user.id,m.chat.id):
         return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
      user = text.split()[2]
      try:
        id = int(user)
      except:
        id = user.replace('@','')
      try:
         get = c.get_chat(user)
         mention = f'[{get.first_name}](tg://user?id={get.id})'
         id = get.id
      except:
         id = re.findall('[0-9]+', text)[0] if re.findall('[0-9]+', text) else None
         if not id:  return m.reply(f"{k} مافيه مستخدم كذا")
         mention = f'[{id}](tg://user?id={id})'
      if not r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}'):
         return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مكتوم من قبل')
      r.delete(f'{id}:mute:{m.chat.id}{Dev_Esraa}')
      r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
      return m.reply(f'{k} المستخدم ↤ {mention}\n{k} أبشر الغيت كتمه')
   
   if re.match("^حظر عام (.*?)$", text) and len(text.split()) ==  3:
      if not '@' in text and not re.findall('[0-9]+', text):
          return
      if not dev2_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev²🎖️ 〗فقط .')      
      user = text.split()[2]
      try:
        id = int(user)
      except:
        id = user.replace('@','')
      try:
         get = c.get_chat(user)
         mention = f'[{get.first_name}](tg://user?id={get.id})'
         id = get.id
      except:
         return m.reply(f'{k} مافيه يوزر كذا')
      if dev_pls(id, m.chat.id):
         rank = get_rank(id,m.chat.id)
         return m.reply(f'{k} هييه مايمديك تحظر {rank} يورع!')
      if r.get(f'{id}:gban:{Dev_Esraa}'):
          return m.reply(f'{k} الحمار「 {mention} 」\n{k} محظور عام من قبل')
      else:
          r.set(f'{id}:gban:{Dev_Esraa}', 1)
          r.sadd(f'listGBAN:{Dev_Esraa}', id)
          return m.reply(f'{k} الحمار「 {mention} 」\n{k} حظرته عام')
   
   if re.match("^حظر عام من الالعاب (.*?)$", text) and len(text.split()) ==  5:
      if not '@' in text and not re.findall('[0-9]+', text):
          return
      if not dev_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev🎖️ 〗فقط .')
      user = text.split()[4]
      try:
        id = int(user)
      except:
        id = user.replace('@','')
      try:
         get = c.get_chat(user)
         mention = f'[{get.first_name}](tg://user?id={get.id})'
         id = get.id
      except:
         return m.reply(f'{k} مافيه يوزر كذا')
      if dev_pls(id, m.chat.id):
         rank = get_rank(id,m.chat.id)
         return m.reply(f'{k} هييه مايمديك تحظر {rank} يورع!')
      if r.get(f'{id}:gbangames:{Dev_Esraa}'):
          return m.reply(f'{k} الحمار「 {mention} 」\n{k} محظور من الالعاب من قبل')
      else:
          r.set(f'{id}:gbangames:{Dev_Esraa}', 1)
          r.sadd(f'listGBANGAMES:{Dev_Esraa}', id)
          r.delete(f'{id}:Floos')
          r.srem("BankList",id)
          return m.reply(f'{k} الحمار「 {mention} 」\n{k} حظرته عام من الالعاب')
   
   if re.match("^الغاء الحظر العام من الالعاب (.*?)$", text) and len(text.split()) ==  6:
      if not '@' in text and not re.findall('[0-9]+', text):
          return
      if not dev_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev🎖️ 〗فقط .')
      user = text.split()[5]
      try:
        id = int(user)
      except:
        id = user.replace('@','')
      try:
         get = c.get_chat(user)
         mention = f'[{get.first_name}](tg://user?id={get.id})'
         id = get.id
      except:
         id = re.findall('[0-9]+', text)[0] if re.findall('[0-9]+', text) else None
         if not id:  return m.reply(f"{k} مافيه مستخدم كذا")
         mention = f'[{id}](tg://user?id={id})'
      if not r.get(f'{id}:gbangames:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو محظور من الالعاب من قبل')
      else:
          r.delete(f'{id}:gbangames:{Dev_Esraa}')
          r.srem(f'listGBANGAMES:{Dev_Esraa}',id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} لغيت حظره من الالعاب عام')

   if re.match("^الغاء الحظر العام (.*?)$", text) and len(text.split()) ==  4:
      if not '@' in text and not re.findall('[0-9]+', text):
          return
      if not dev_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev🎖️ 〗فقط .')
      user = text.split()[3]
      try:
        id = int(user)
      except:
        id = user.replace('@','')
      try:
         get = c.get_chat(user)
         mention = f'[{get.first_name}](tg://user?id={get.id})'
         id = get.id
      except:
         id = re.findall('[0-9]+', text)[0] if re.findall('[0-9]+', text) else None
         if not id:  return m.reply(f"{k} مافيه مستخدم كذا")
         mention = f'[{id}](tg://user?id={id})'
      if not r.get(f'{id}:gban:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو محظور عام من قبل')
      else:
          r.delete(f'{id}:gban:{Dev_Esraa}')
          r.srem(f'listGBAN:{Dev_Esraa}',id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} لغيت حظره عام')

@Client.on_message(filters.group, group=15)
def muteResponse(c,m):
    del_formutes(c,m)
    
def del_formutes(c,m):
   if r.get(f'{m.from_user.id}:gban:{Dev_Esraa}'):
     try:
        m.chat.ban_member(m.from_user.id)
     except:
        m.delete()
   if r.get(f'{m.from_user.id}:mute:{m.chat.id}{Dev_Esraa}') or r.get(f'{m.from_user.id}:mute:{Dev_Esraa}'):
     try:
       m.delete()
     except FloodWait as x:
       time.sleep(x.value)
     except Exception:
       pass




@Client.on_message(filters.text & filters.group, group=16)
def mutesHandlerG(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')
    Thread(target=mute_funcg,args=(c,m,k)).start()
    
    
def mute_funcg(c,m,k):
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
       
   if text == 'كتم عام' and m.reply_to_message and m.reply_to_message.from_user:
        if not dev2_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev²🎖️ 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if dev2_pls(id, m.chat.id):
           rank = get_rank(id,m.chat.id)
           return m.reply(f'{k} هييه مايمديك تكتم {rank} يورع!')
        if r.get(f'{id}:mute:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مكتوم عام من قبل')
        else:
          r.set(f'{id}:mute:{Dev_Esraa}', 1)
          r.sadd(f'listMUTE:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} كتمته عام')
      
   if text == 'حظر عام' and m.reply_to_message and m.reply_to_message.from_user:
        if not dev2_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev²🎖️ 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if dev2_pls(id, m.chat.id):
           rank = get_rank(id,m.chat.id)
           return m.reply(f'{k} هييه مايمديك تحظر {rank} يورع!')
        if r.get(f'{id}:gban:{Dev_Esraa}'):
          return m.reply(f'{k} الحمار「 {mention} 」\n{k} محظور عام من قبل')
        else:
          r.set(f'{id}:gban:{Dev_Esraa}', 1)
          r.sadd(f'listGBAN:{Dev_Esraa}', id)
          return m.reply(f'{k} الحمار「 {mention} 」\n{k} حظرته عام')
   
   if text == 'حظر عام من الالعاب' and m.reply_to_message and m.reply_to_message.from_user:
        if not dev_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev🎖️ 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if dev_pls(id, m.chat.id):
           rank = get_rank(id,m.chat.id)
           return m.reply(f'{k} هييه مايمديك تحظر {rank} يورع!')
        if r.get(f'{id}:gbangames:{Dev_Esraa}'):
          return m.reply(f'{k} الحمار「 {mention} 」\n{k} محظور من الالعاب من قبل')
        else:
          r.set(f'{id}:gbangames:{Dev_Esraa}', 1)
          r.sadd(f'listGBANGAMES:{Dev_Esraa}', id)
          r.delete(f'{id}:Floos')
          r.srem("BankList",id)
          return m.reply(f'{k} الحمار「 {mention} 」\n{k} حظرته عام من الالعاب')

   if text == 'الغاء الكتم العام' and m.reply_to_message and m.reply_to_message.from_user:
        if not dev2_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev²🎖️ 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if dev2_pls(id, m.chat.id):
           rank = get_rank(id,m.chat.id)
           return m.reply(f'{k} هييه مايمديك تكتم {rank} يورع!')
        if not r.get(f'{id}:mute:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو مكتوم عام من قبل')
        else:
          r.delete(f'{id}:mute:{Dev_Esraa}')
          r.srem(f'listMUTE:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} لغيت كتمته عام')
   
   if text == 'الغاء الحظر العام من الالعاب' and m.reply_to_message and m.reply_to_message.from_user:
        if not dev_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev🎖️ 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if dev_pls(id, m.chat.id):
           rank = get_rank(id,m.chat.id)
           return m.reply(f'{k} هييه مايمديك تكتم {rank} يورع!')
        if not r.get(f'{id}:gbangames:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو محظور من الالعاب من قبل')
        else:
          r.delete(f'{id}:gbangames:{Dev_Esraa}')
          r.srem(f'listGBANGAMES:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} لغيت حظره من الالعاب')

   if text == 'الغاء الحظر العام' and m.reply_to_message and m.reply_to_message.from_user:
        if not dev2_pls(m.from_user.id,m.chat.id):
          return m.reply(f'{k} عذراً الامر يخص ↤〖 Dev²🎖️ 〗فقط .')
        id = m.reply_to_message.from_user.id
        mention = m.reply_to_message.from_user.mention
        if dev2_pls(id, m.chat.id):
           rank = get_rank(id,m.chat.id)
           return m.reply(f'{k} هييه مايمديك تكتم {rank} يورع!')
        if not r.get(f'{id}:gban:{Dev_Esraa}'):
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} مو محظور عام من قبل')
        else:
          r.delete(f'{id}:gban:{Dev_Esraa}')
          r.srem(f'listGBAN:{Dev_Esraa}', id)
          return m.reply(f'{k} المستخدم ↤ {mention}\n{k} لغيت حظره عام')
   