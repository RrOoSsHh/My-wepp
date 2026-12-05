import random, re, time, pytz, os, gtts, requests 
import speech_recognition as sr
from pydub import AudioSegment
from hijri_converter import Hijri, Gregorian
from datetime import datetime
from threading import Thread
from pyrogram import *
from pyrogram.enums import *
from pyrogram.types import *
from helpers.botname import strip_botname
from config import *
from helpers.Ranks import isLockCommand
from helpers.gett import get_user_info
from helpers.Ranks import *
from helpers.persianData import persianInformation
from .welcome_and_rules import *
from .games import *
from PIL import Image
from asyncio import run as RUN
from Python_ARQ import ARQ
from aiohttp import ClientSession
#from googletrans import Translator as googletranstr
from mutagen.mp3 import MP3 as mutagenMP3
from pyrogram.raw.functions.channels import GetMessages
from pyrogram.raw.functions.users import GetFullUser
from pyrogram.raw.functions.account import ReorderUsernames
from pyrogram.raw.types import MessageMediaEmpty, InputMessageID
from pyrogram.raw.types import InputUser
from pyrogram.file_id import FileId, FileType, ThumbnailSource
from io import BytesIO
#from main import TelegramBot

ARQ_API_KEY = "QOAKOC-RMPFZI-ZABHUM-IUFQBL-ARQ"
ARQ_API_URL = "https://arq.hamker.dev"

#translator = googletranstr()


list_UwU = [
    "كس",
    "كسمك",
    "كسختك",
    "عير",
    "كسخالتك",
    "خرا بالله",
    "عير بالله",
    "كسخواتكم",
    "كحاب",
    "مناويج",
    "مناويج",
    "كحبه",
    "ابن الكحبه",
    "فرخ",
    "فروخ",
    "طيزك",
    "طيزختك",
    "كسمك",
    "يا ابن الخول",
    "المتناك",
    "شرموط",
    "شرموطه",
    "ابن الشرموطه",
    "ابن الخول",
    "ابن العرص",
    "منايك",
    "متناك",
    "ابن المتناكه",
    "زبك",
    "عرص",
    "زبي",
    "خول",
    "لبوه",
    "لباوي",
    "ابن اللبوه",
    "منيوك",
    "كسمكك",
    "متناكه",
    "يا عرص",
    "يا خول",
    "قحبه",
    "القحبه",
    "شراميط",
    "العلق",
    "العلوق",
    "العلقه",
    "كسمك",
    "يا ابن الخول",
    "المتناك",
    "شرموط",
    "شرموطه",
    "ابن الشرموطه",
    "ابن الخول",
    "االمنيوك",
    "كسمككك",
    "الشرموطه",
    "ابن العرث",
    "ابن الحيضانه",
    "زبك",
    "خول",
    "زبي",
    "قاحب"
]

list_Shiaa = [
   "يا علي",
   "يا حسين",
   "ياعلي",
   "ياحسين",
   "علي ولي الله",
   "عليا ولي الله",
   "عائشه زانيه",
   "عائشة زانية",
   "عائشة عاهرة",
   "عائشه عاهره",
   "خرب ربك",
   "خرب الله",
   "يلعن ربك",
   "يلعن الله",
   "يا عمر",
   "ياعمر",
   "يا محمد",
   "يامحمد",
   "زوجات الرسول",
   "عير بالسنة",
   "عير بالسنه",
   "خرب السنه",
   "خرا بالسنه",
   "خرب السنة",
   "خرا بالسنة",
   "والحسين",
   "والعباس",
   "وعلي",
   "والامام علي",
   "ربنا علي",
   "علي الله",
   "الله علي",
   "رب علي",
   "علي رب"
]

def Find(text):
  m = r"(?i)\b((?:https?://|www\d{0,3}[.]|[a-z0-9.\-]+[.][a-z]{2,4}/)(?:[^\s()<>]+|\(([^\s()<>]+|(\([^\s()<>]+\)))*\))+(?:\(([^\s()<>]+|(\([^\s()<>]+\)))*\)|[^\s!()\[\]{};:'\".,<>?«»“”‘’]))"
  url = re.findall(m,text)  
  return [x[0] for x in url]

'''
         r.get(f'{m.chat.id}:mute:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockJoin:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockChannels:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockEdit:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockEditM:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockVoice:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockVideo:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockNot:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockPhoto:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockStickers:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockAnimations:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockFiles:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockPersian:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockUrls:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockHashtags:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockMessages:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockTags:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockBots:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockSpam:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockInline:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockForward:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockAudios:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockaddContacts:{Dev_Esraa}')
         r.get(f'{m.chat.id}:lockSHTM:{Dev_Esraa}')
'''
@Client.on_message(filters.group, group=27)
def guardLocksResponse(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')    
    channel = r.get(f'{Dev_Esraa}:BotChannel') if r.get(f'{Dev_Esraa}:BotChannel') else 'maxbothere'
    Thread(target=guardResponseFunction,args=(c,m,k,channel)).start()

@Client.on_edited_message(filters.group & filters.media, group=27)
def guardLocksResponse2(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')    
    channel = r.get(f'{Dev_Esraa}:BotChannel') if r.get(f'{Dev_Esraa}:BotChannel') else 'maxbothere'
    Thread(target=guardResponseFunction2,args=(c,m,k,channel)).start()

def guardResponseFunction2(c,m,k,channel):
  if not r.get(f'{m.chat.id}:enable:{Dev_Esraa}'):  return
  warner = '''
• عذراً عزيزي ↤ {} 
{} ممنوع {}

'''
  warn = False
  reason = False
  
  if m.sender_chat:
     id = m.sender_chat.id
     mention = f'[{m.sender_chat.title}](t.me/{channel})'
  if m.from_user:
     id = m.from_user.id
     mention = m.from_user.mention
     
  if r.get(f'{m.chat.id}:lockEdit:{Dev_Esraa}') and m.text and not pre_pls(id,m.chat.id):
     m.delete()
     warn = True
     reason = 'التعديل'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)

  if r.get(f'{m.chat.id}:lockEditM:{Dev_Esraa}') and m.media and not pre_pls(id,m.chat.id):
     m.delete()
     warn = True
     reason = 'تعديل الميديا'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)

  
    
def guardResponseFunction(c,m,k,channel):
  if not r.get(f'{m.chat.id}:enable:{Dev_Esraa}'):  return
  warner = '''
• عذراً عزيزي ↤ {} 
{} ممنوع إرسال  {}

'''
  warn = False
  reason = False
  
  if r.get(f'{m.chat.id}:lockNot:{Dev_Esraa}') and m.service:
     m.delete()
  
  
  if r.get(f'{m.chat.id}:lockaddContacts:{Dev_Esraa}') and m.from_user and m.new_chat_members:
     if pre_pls(m.from_user.id,m.chat.id): return 
     for me in m.new_chat_members:
       if not me.id == m.from_user.id:
          warn = True
          mention = m.from_user.mention
          m.chat.ban_member(me.id)
          reason = 'تضيف حد هنا'
          m.delete()
          if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}'):
             return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  if m.sender_chat:
     id = m.sender_chat.id
     mention = f'[{m.sender_chat.title}](t.me/{channel})'
  if m.from_user:
     id = m.from_user.id
     mention = m.from_user.mention
     
  
  #print(id)
  if m.photo or m.video or m.sticker or m.animation:
        media_key = f'{m.chat.id}:allMD:{Dev_Esraa}:media'
        r.sadd(media_key, m.id)
        #print(media_key)
  
  if m.media:
    rep = m
    if rep.sticker:
           file_id = rep.sticker.file_id
    if rep.animation:
           file_id = rep.animation.file_id
    if rep.photo:
           file_id = rep.photo.file_id
    if rep.video:
           file_id = rep.video.file_id
    if rep.voice:
           file_id = rep.voice.file_id
    if rep.audio:
           file_id = rep.audio.file_id
    if rep.document:
           file_id = rep.document.file_id
    idd = file_id[-6:]
    if r.get(f'{idd}:NotAllow:{m.chat.id}{Dev_Esraa}'):
      if not admin_pls(id,m.chat.id):
        return m.delete() 
      
  if m.text and r.smembers(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}'):
    if not admin_pls(id,m.chat.id):
     for word in r.smembers(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}'):
       if word in m.text:
         return m.delete()

  if r.get(f'{id}:mute:{m.chat.id}{Dev_Esraa}') or r.get(f'{id}:mute:{Dev_Esraa}'):  return False 
  
  if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and not admin_pls(id,m.chat.id):
     m.delete()
     return False
  
  if pre_pls(id,m.chat.id):
     return False 
     
  if r.get(f'{m.chat.id}:lockBots:{Dev_Esraa}') and m.new_chat_members:
     for mem in m.new_chat_members:
        if mem.is_bot:
          return m.chat.ban_member(mem.id)
  
     
  if r.get(f'{m.chat.id}:lockJoin:{Dev_Esraa}') and m.new_chat_members:
    for mem in m.new_chat_members:
      if not admin_pls(mem.id,m.chat.id):
         m.chat.ban_member(mem.id)
         m.chat.unban_member(mem.id)
         return False
         
  if r.get(f'{m.chat.id}:lockChannels:{Dev_Esraa}') and m.sender_chat:
    if not m.sender_chat.id == m.chat.id:
       m.chat.ban_member(m.sender_chat.id)
       return False 
  
  if r.get(f'{m.chat.id}:lockSpam:{Dev_Esraa}'): 
     if not r.get(f'{id}in_spam:{m.chat.id}{Dev_Esraa}'):
        r.set(f'{id}in_spam:{m.chat.id}{Dev_Esraa}',1, ex=10)
     else:
        if int(r.get(f'{id}in_spam:{m.chat.id}{Dev_Esraa}')) == 10:
           if m.from_user:
              r.set(f'{id}:mute:{m.chat.id}{Dev_Esraa}', 1)
              r.sadd(f'{m.chat.id}:listMUTE:{Dev_Esraa}', id)
              r.delete(f'{id}in_spam:{m.chat.id}{Dev_Esraa}')
              return m.reply(f'{k} المستخدم ↤ {mention}\n{k} كتمتك يالبثر عشان تتعلم تكرر')
           
           if m.sender_chat:
              m.chat.ban_member(m.sender_chat)
              return m.reply(f'{k} المستخدم ↤ {mention}\n{k} حظرتك يالبثر عشان تتعلم تكرر')
        else:
           get = int(r.get(f'{id}in_spam:{m.chat.id}{Dev_Esraa}'))
           r.set(f'{id}in_spam:{m.chat.id}{Dev_Esraa}',get+1, ex=10)
  
  if r.get(f'{m.chat.id}:lockInline:{Dev_Esraa}') and m.via_bot: 
     m.delete()
     warn = True
     reason = 'انلاين'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  if r.get(f'{m.chat.id}:lockForward:{Dev_Esraa}') and m.forward_date: 
     m.delete()
     warn = True
     reason = 'توجيهات'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
        
  '''
  if r.get(f'{m.chat.id}:lockForward:{Dev_Esraa}') and m.forward_from_chat: 
     m.delete()
     warn = True
     reason = 'توجيهات'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  '''
  
  if r.get(f'{m.chat.id}:lockAudios:{Dev_Esraa}') and m.audio: 
     m.delete()
     warn = True
     reason = 'صوت'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  if r.get(f'{m.chat.id}:lockVideo:{Dev_Esraa}') and m.video: 
     m.delete()
     warn = True
     reason = 'فيديوهات'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  if r.get(f'{m.chat.id}:lockPhoto:{Dev_Esraa}') and m.photo: 
     m.delete()
     warn = True
     reason = 'صور'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  if r.get(f'{m.chat.id}:lockStickers:{Dev_Esraa}') and m.sticker: 
     m.delete()
     warn = True
     reason = 'ملصقات'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)

  if r.get(f'{m.chat.id}:lockAnimations:{Dev_Esraa}') and m.animation: 
     m.delete()
     warn = True
     reason = 'متحركات'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  if r.get(f'{m.chat.id}:lockFiles:{Dev_Esraa}') and m.document: 
     m.delete()
     warn = True
     reason = 'ملفات'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
        
  
  if r.get(f'{m.chat.id}:lockPersian:{Dev_Esraa}') and m.text:
    if "ه‍" in m.text or "ی" in m.text or "ک" in m.text or "چ" in m.text:
      m.delete()
      warn = True
      reason = 'فارسي'
      if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}'):
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  if r.get(f'{m.chat.id}:lockPersian:{Dev_Esraa}') and m.caption:
    if "ه‍" in m.caption or "ی" in m.caption or "ک" in m.caption or 'چ' in m.caption:
      m.delete()
      warn = True
      reason = 'فارسي'
      if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}'):
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)

  if r.get(f'{m.chat.id}:lockUrls:{Dev_Esraa}') and m.text and len(Find(m.text.html)) > 0: 
     m.delete()
     warn = True
     reason = 'روابط'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  if r.get(f'{m.chat.id}:lockHashtags:{Dev_Esraa}') and m.text and len(re.findall(r"#(\w+)", m.text)) > 0: 
     m.delete()
     warn = True
     reason = 'هاشتاق'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  if r.get(f'{m.chat.id}:lockMessages:{Dev_Esraa}') and m.text and len(m.text) > 150: 
     m.delete()
     warn = True
     reason = 'كلام كثير'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  if r.get(f'{m.chat.id}:lockVoice:{Dev_Esraa}') and m.voice: 
     m.delete()
     warn = True
     reason = 'فويس'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  if r.get(f'{m.chat.id}:lockTags:{Dev_Esraa}') and '"type": "MessageEntityType.MENTION"' in str(m): 
     m.delete()
     warn = True
     reason = 'منشنات'
     if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
        r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
        return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
        
  if r.get(f'{m.chat.id}:lockSHTM:{Dev_Esraa}') and (m.caption or m.text):
     if m.caption:
         txt = m.caption
     if m.text:
         txt = m.text
     for a in list_UwU:
         if txt == a or f' {a} ' in txt or a in txt:
            m.delete()
            warn = True
            reason = 'السب هنا'
            if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
                 r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
                 return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  
  """
  if r.get(f'{m.chat.id}:lockKFR:{Dev_Esraa}') and (m.caption or m.text):
     if m.caption:
         txt = m.caption.replace("*","").replace("`","").replace("|","").replace("#","").replace("<","").replace(">","").replace("_","").replace("ـ","").replace("َ","").replace("ٕ","").replace("ُ","").replace("ِ","").replace("ٰ","").replace("ٖ","").replace("ً","").replace("ّ","").replace("ٌ","").replace("ٍ","").replace("ْ","").replace("ٔ","").replace("'","").replace('"',"")
     if m.text:
         txt = m.text.replace("*","").replace("`","").replace("|","").replace("#","").replace("<","").replace(">","").replace("_","").replace("ـ","").replace("َ","").replace("ٕ","").replace("ُ","").replace("ِ","").replace("ٰ","").replace("ٖ","").replace("ً","").replace("ّ","").replace("ٌ","").replace("ٍ","").replace("ْ","").replace("ٔ","").replace("'","").replace('"',"")
     for kfr in list_Shiaa:
         if kfr in txt:
            m.delete()
            warn = True
            reason = 'الكفر هنا'
            if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
                 r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
                 return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)
  """
  
  if r.get(f'{m.chat.id}:lockJoinPersian:{Dev_Esraa}') and m.new_chat_members:
      if m.from_user.first_name:
         if (m.from_user.first_name in persianInformation['names'] or m.from_user.id in persianInformation['ids'] or "ه‍" in m.from_user.first_name or "ی" in m.from_user.first_name or "ک" in m.from_user.first_name or 'چ' in m.from_user.first_name or '👙' in m.from_user.first_name) and not pre_pls(m.from_user.id,m.chat.id):
            if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}'):
                m.reply('''
「 {} 」 
{} تم حظره لاشتباهه ببوت إيراني

'''.format(m.from_user.mention,k))
            return c.ban_chat_member(m.chat.id,m.from_user.id)
            
      if m.from_user.last_name:
         if (m.from_user.last_name in persianInformation['last_names'] or m.from_user.id in persianInformation['ids'] or "ه‍" in m.from_user.last_name or "ی" in m.from_user.last_name or "ک" in m.from_user.last_name or 'چ' in m.from_user.last_name or '👙' in m.from_user.last_name) and not pre_pls(m.from_user.id,m.chat.id):
            if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}'):
                m.reply('''
「 {} 」 
{} تم حظره لاشتباهه ببوت إيراني

'''.format(m.from_user.mention,k))
            return c.ban_chat_member(m.chat.id,m.from_user.id)
            
  if r.get(f'{m.chat.id}:enableVerify:{Dev_Esraa}') and m.new_chat_members:
     for me in m.new_chat_members:
       if not pre_pls(me.id,m.chat.id):
         c.restrict_chat_member(m.chat.id,  me.id, ChatPermissions(can_send_messages=False))
         get_random = get_for_verify(me)
         question=get_random['question']
         reply_markup=get_random['key']
         return m.reply(f'{k} قيدناك عشان نتاكد انك شخص حقيقي مو زومبي\n\n{question}', reply_markup=reply_markup)
  
  if m.media and r.get(f'{m.chat.id}:lockNSFW:{Dev_Esraa}'):
    print("nsfw scanner")
    if not admin_pls(id,m.chat.id):
      if m.sticker:
        id = m.sticker.thumbs[0].file_id
      if m.photo:
        id = m.photo.file_id
      if m.video:
        id = m.video.thumbs[0].file_id
      if m.animation:
        id = m.animation.thumbs[0].file_id
    file = c.download_media(id)
    Thread(target=scanR,args=(c,m,id,file)).start()
  
  if (r.get(f'{m.chat.id}:lockStory:{Dev_Esraa}')) and not pre_pls(id, m.chat.id):
    msg = c.invoke(
      GetMessages(
        channel=c.resolve_peer(m.chat.id),
        id=[
          InputMessageID(id=m.id)
        ]
      )
    )
    if (msg.messages[0].media) and isinstance(msg.messages[0].media, MessageMediaEmpty):
            m.delete()
            warn = True
            reason = 'الستوريات هنا'
            if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}') and not r.get(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}'):
                 r.set(f'{Dev_Esraa}:inWARN:{m.from_user.id}{m.chat.id}',1,ex=60)
                 return m.reply(warner.format(mention,k,reason),disable_web_page_preview=True)

def scanR(c,m,id,file):
	RUN(scan4(c,m,id,file))

async def scan4(c,m,id,file):
 session = ClientSession()
 arq = ARQ(ARQ_API_URL, ARQ_API_KEY, session)
 resp = await arq.nsfw_scan(file=file)
 if resp.result.is_nsfw:
   print("xNSFW")
   await m.delete()
   k = r.get(f'{Dev_Esraa}:botkey')
   await m.reply(f"{k} المستخدم ↤ {m.from_user.mention}\n{k} تم حذف رسالتك لإحتوائها على محتوى إباحي .")
 os.remove(file)
 await session.close()

def get_for_verify(me):
  for_verify = [
  {
  'question':'ماهو الحيوان الذي ينتهي اسمه بحرف الباء ؟',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('فأر', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('وشق', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('بشار الأسد', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('حمار', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('كلب', callback_data=f'yes:{me.id}'),
      InlineKeyboardButton ('قطة', callback_data=f'no:{me.id}'),
    ]
  ])
  },
  
  {
  'question':'ماهي عاصمة فرنسا؟',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('دمشق', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('الرياض', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('باريس', callback_data=f'yes:{me.id}'),
    ],
    [
      InlineKeyboardButton ('الكويت', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('القاهرة', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('ماشا والدب', callback_data=f'no:{me.id}'),
    ]
  ])
  },

  {
  'question':'نادي يبدأ بحرف الباء :',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('برشلونا', callback_data=f'yes:{me.id}'),
      InlineKeyboardButton ('الهلال', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('النصر', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('الزمالك', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('ريال مدريد', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('مانشستر', callback_data=f'no:{me.id}'),
    ]
  ])
  },
  
  {
  'question':'دولة يبدأ اسمها بحرف التاء :',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('قطر', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('امريكا', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('سوريا', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('مصر', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('الصين', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('تركيا', callback_data=f'yes:{me.id}'),
    ]
  ])
  },
  
  {
  'question':'اختر هذا الايموجي - 🤑 -',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('🍭', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('🤑', callback_data=f'yes:{me.id}'),
      InlineKeyboardButton ('🏆', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('🌀', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('🪨', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('💎', callback_data=f'no:{me.id}'),
    ]
  ])
  },
  
  {
  'question':'اختر هذا الايموجي - 🔓 -',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('🏆', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('💎', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('🙄', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('💸', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('💣', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('🔓', callback_data=f'yes:{me.id}'),
    ]
  ])
  },
  
  {
  'question':'اختر هذا الايموجي - 🌠 -',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('☄️', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('🙈', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('🦄', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('🌠', callback_data=f'yes:{me.id}'),
      InlineKeyboardButton ('🌈', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('🧑‍💻', callback_data=f'no:{me.id}'),
    ]
  ])
  },
  
  {
  'question':'ماهي عاصمة سوريا',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('دمشق', callback_data=f'yes:{me.id}'),
      InlineKeyboardButton ('دير الزور', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('ادلب', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('ليو ميسي', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('الرياض', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('مزة فيلات', callback_data=f'no:{me.id}'),
    ]
  ])
  },
  
  {
  'question':'ماهي عملة الولايات المتحدة الأمريكية',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('الروبية', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('الجنيه', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('الليرة', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('الدولار', callback_data=f'yes:{me.id}'),
      InlineKeyboardButton ('الدينار', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('الين', callback_data=f'no:{me.id}'),
    ]
  ])
  },
  
  {
  'question':'اسم مذكر يبدأ بحرف ز',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('زيد', callback_data=f'yes:{me.id}'),
      InlineKeyboardButton ('علي', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('محمد', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('عمر', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('المريخ', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('احمد', callback_data=f'no:{me.id}'),
    ]
  ])
  },
  
  {
  'question':'اسم مؤنث ينتهي بحرف ي',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('لورين', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('ماجدة', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('علياء', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('أماني', callback_data=f'yes:{me.id}'),
      InlineKeyboardButton ('فرح', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('أمل', callback_data=f'no:{me.id}'),
    ]
  ])
  },
  
  {
  'question':'اسم مؤنث يبدأ بحرف أ',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('لورين', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('ماجدة', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('علياء', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('أمل', callback_data=f'yes:{me.id}'),
      InlineKeyboardButton ('فرح', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('يمنى', callback_data=f'no:{me.id}'),
    ]
  ])
  },
  
  {
  'question':'الأسبوع كم يوم؟',
  'key': InlineKeyboardMarkup ([
    [
      InlineKeyboardButton ('1', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('2', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('3', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('4', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('5', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('6', callback_data=f'no:{me.id}'),
    ],
    [
      InlineKeyboardButton ('7', callback_data=f'yes:{me.id}'),
      InlineKeyboardButton ('8', callback_data=f'no:{me.id}'),
      InlineKeyboardButton ('9', callback_data=f'no:{me.id}'),
    ]
  ])
  },
  
  ]
  return random.choice(for_verify)
     
@Client.on_chat_join_request(filters.group,group=100)
def antiPersian(c,m):
   if r.get(f'{m.chat.id}:lockJoinPersian:{Dev_Esraa}'):
       k = r.get(f'{Dev_Esraa}:botkey')    
       if not pre_pls(m.from_user.id,m.chat.id):
        if m.from_user.first_name:
         if m.from_user.first_name in persianInformation['names'] or m.from_user.id in persianInformation['ids'] or "ه‍" in m.from_user.first_name or "ی" in m.from_user.first_name or "ک" in m.from_user.first_name or 'چ' in m.from_user.first_name or '👙' in m.from_user.first_name:
            c.decline_chat_join_request(m.chat.id,m.from_user.id)
            if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}'):
                c.send_message(m.chat.id,'''
「 {} 」 
{} تم رفض طلب انضمامه لاشتباهه ببوت إيراني

'''.format(m.from_user.mention,k))
            return True
        if m.from_user.last_name:
         if m.from_user.last_name in persianInformation['last_names'] or m.from_user.id in persianInformation['ids'] or "ه‍" in m.from_user.last_name or "ی" in m.from_user.last_name or "ک" in m.from_user.last_name or 'چ' in m.from_user.last_name or '👙' in m.from_user.last_name:
            c.decline_chat_join_request(m.chat.id,m.from_user.id)
            if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}'):
                c.send_message(m.chat.id,'''
「 {} 」 
{} تم رفض طلب انضمامه لاشتباهه ببوت إيراني

'''.format(m.from_user.mention,k))
            return True

@Client.on_message(filters.group & filters.text, group=28)
def guardCommandsHandler(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')
    channel = r.get(f'{Dev_Esraa}:BotChannel') if r.get(f'{Dev_Esraa}:BotChannel') else 'maxbothere'
    Thread(target=guardCommands,args=(c,m,k,channel)).start()
   

def guardCommands(c,m,k,channel):
   if not r.get(f'{m.chat.id}:enable:{Dev_Esraa}'):  return False
   if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and not admin_pls(m.from_user.id,m.chat.id):  return False 
   if r.get(f'{m.from_user.id}:mute:{m.chat.id}{Dev_Esraa}'):  return False 
   if r.get(f'{m.from_user.id}:mute:{Dev_Esraa}'):  return False 
   if r.get(f'{m.chat.id}:addCustom:{m.from_user.id}{Dev_Esraa}'):  return False 
   if r.get(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}'):  return False 
   if r.get(f'{m.chat.id}:delCustom:{m.from_user.id}{Dev_Esraa}') or r.get(f'{m.chat.id}:delCustomG:{m.from_user.id}{Dev_Esraa}'):  return False 
   text = m.text
   name = r.get(f'{Dev_Esraa}:BotName') if r.get(f'{Dev_Esraa}:BotName') else 'ماكس'
   text = strip_botname(text, name)
   if r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}'):
       text = r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}')
   if r.get(f'Custom:{Dev_Esraa}&text={text}'):
       text = r.get(f'Custom:{Dev_Esraa}&text={text}')
   if isLockCommand(m.from_user.id, m.chat.id, text): return
   Open = '''
{} بواسطة ↤  {} 
{} تم فتح {}

'''
   Openn = '''
{} بواسطة ↤ {} 
{} {} مفتوح من قبل

'''
   Openn2 = '''
{} بواسطة ↤ {} 
{} {} مفتوحه من قبل

'''
   
   lock = '''
{} بواسطة ↤ {} 
{} تم قفل {}

'''
   
   lockn = '''
{} بواسطة ↤ {}  
{} {} مقفل من قبل

'''
   locknn = '''
{} بواسطة ↤ {} 
{} {} مقفله من قبل

'''
   
   if text == 'الاعدادات':
     if not mod_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} هذا الامر يخص 〖 المدير 〗 فقط')
     else:
       x1 = 'مقفول' if r.get(f'{m.chat.id}:lockAudios:{Dev_Esraa}') else 'مفتوح'
       x2 = 'مقفول' if r.get(f'{m.chat.id}:lockVideo:{Dev_Esraa}') else 'مفتوح'
       x3 = 'مقفول' if r.get(f'{m.chat.id}:lockVoice:{Dev_Esraa}') else 'مفتوح'
       x4 = 'مقفول' if r.get(f'{m.chat.id}:lockPhoto:{Dev_Esraa}') else 'مفتوح'
       x5 = 'مقفول' if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') else 'مفتوح'
       x6 = 'مقفول' if r.get(f'{m.chat.id}:lockInline:{Dev_Esraa}') else 'مفتوح'
       x7 = 'مقفول' if r.get(f'{m.chat.id}:lockForward:{Dev_Esraa}') else 'مفتوح'
       x8 = 'مقفول' if r.get(f'{m.chat.id}:lockHashtags:{Dev_Esraa}') else 'مفتوح'
       x9 = 'مقفول' if r.get(f'{m.chat.id}:lockEdit:{Dev_Esraa}') else 'مفتوح'
       x10 = 'مقفول' if r.get(f'{m.chat.id}:lockStickers:{Dev_Esraa}') else 'مفتوح'
       x11 = 'مقفول' if r.get(f'{m.chat.id}:lockFiles:{Dev_Esraa}') else 'مفتوح'
       x12 = 'مقفول' if r.get(f'{m.chat.id}:lockAnimations:{Dev_Esraa}') else 'مفتوح'
       x13 = 'مقفول' if r.get(f'{m.chat.id}:lockUrls:{Dev_Esraa}') else 'مفتوح'
       x14 = 'مقفول' if r.get(f'{m.chat.id}:lockBots:{Dev_Esraa}') else 'مفتوح'
       x15 = 'مقفول' if r.get(f'{m.chat.id}:lockTags:{Dev_Esraa}') else 'مفتوح'
       x16 = 'مقفول' if r.get(f'{m.chat.id}:lockNot:{Dev_Esraa}') else 'مفتوح'
       x17 = 'مقفول' if r.get(f'{m.chat.id}:lockaddContacts:{Dev_Esraa}') else 'مفتوح'
       x18 = 'مقفول' if r.get(f'{m.chat.id}:lockMessages:{Dev_Esraa}') else 'مفتوح'
       x19 = 'مقفول' if r.get(f'{m.chat.id}:lockSHTM:{Dev_Esraa}') else 'مفتوح'
       x20 = 'مقفول' if r.get(f'{m.chat.id}:lockSpam:{Dev_Esraa}') else 'مفتوح'
       x21 = 'مقفول' if r.get(f'{m.chat.id}:lockChannels:{Dev_Esraa}') else 'مفتوح'
       x22 = 'مقفول' if r.get(f'{m.chat.id}:lockEditM:{Dev_Esraa}') else 'مفتوح'
       x23 = 'مقفول' if r.get(f'{m.chat.id}:lockJoin:{Dev_Esraa}') else 'مفتوح'
       x24 = 'مقفول' if r.get(f'{m.chat.id}:lockPersian:{Dev_Esraa}') else 'مفتوح'
       x25 = 'مقفول' if r.get(f'{m.chat.id}:lockJoinPersian:{Dev_Esraa}') else 'مفتوح'
       x26 = 'مقفول' if r.get(f'{m.chat.id}:lockNSFW:{Dev_Esraa}') else 'مفتوح'
       return m.reply(f'''
اعدادات المجموعة :

{k} الملفات الصوتية ⇠ ( {x1} )
{k} الفيديو ⇠ ( {x2} )
{k} الفويس ⇠ ( {x3} )
{k} الصور ⇠ ( {x4} )

{k} الدردشة ⇠ ( {x5} )
{k} الانلاين ⇠ ( {x6} )
{k} التوجيه ⇠ ( {x7} )
{k} الهشتاق ⇠ ( {x8} )
{k} التعديل ⇠ ( {x9} )
{k} الستيكرات ⇠ ( {x10} )

{k} الملفات ⇠ ( {x11} )
{k} المتحركات ⇠ ( {x12} )
{k} الروابط ⇠ ( {x13} )
{k} البوتات ⇠ ( {x14} )
{k} اليوزرات ⇠ ( {x15} )

{k} الاشعارات ⇠ ( {x16} )
{k} الاضافة ⇠ ( {x17} )

{k} الكلام الكثير ⇠ ( {x18} )
{k} السب ⇠ ( {x19} )
{k} التكرار ⇠ ( {x20} )
{k} القنوات ⇠ ( {x21} )
{k} تعديل الميديا ⇠ ( {x22} )

{k} الدخول ⇠ ( {x23} )
{k} الفارسية ⇠ ( {x24} )
{k} دخول الإيراني ⇠ ( {x25} )
{k} الإباحي ⇠ ( {x26} )

~ @{channel}''')
   
   
   if text == 'الساعه' or text == 'الساعة' or text == 'الوقت':
        TIME_ZONE = "Asia/Riyadh"
        ZONE = pytz.timezone(TIME_ZONE)
        TIME = datetime.now(ZONE)
        clock = TIME.strftime("%I:%M %p")
        return m.reply(f'{k} الساعة ( {clock} )')
   
   if text == 'القوانين':
      if r.get(f'{m.chat.id}:CustomRules:{Dev_Esraa}'):
          rules = r.get(f'{m.chat.id}:CustomRules:{Dev_Esraa}')
      else:
          rules = f'''{k} ممنوع نشر الروابط 
{k} ممنوع التكلم او نشر صور اباحيه 
{k} ممنوع اعاده توجيه 
{k} ممنوع العنصرية بكل انواعها 
{k} الرجاء احترام المدراء والادمنيه'''
      return m.reply(rules, disable_web_page_preview=True)
   
   if text == 'التاريخ':
        b = Hijri.today().isoformat()       
        a = b.split('-')
        year = int(a[0])
        month = int(a[1])
        day = int(a[2])
        hijri = Hijri(year, month, day)
        hijri_date = str(b).replace('-','/')
        hijri_month = hijri.month_name('ar')
        
        b = Gregorian.today().isoformat()
        a = b.split('-')
        year = int(a[0])
        month = int(a[1])
        day = int(a[2])
        geo = Gregorian(year, month, day)
        geo_date = str(b).replace('-','/')
        geo_month = geo.month_name('en')[:3]
        
        return m.reply(f'''
التاريخ:
{k} هجري ↢ {hijri_date} {hijri_month}
{k} ميلادي ↢ {geo_date} {geo_month}
''')
        
   if text == 'المالك':
        custom_owner = r.get(f'{m.chat.id}:CustomOwner:{Dev_Esraa}')
        if custom_owner:
            owner1 = m.chat.get_member(custom_owner)
            owner = owner1.user
            owner_id = owner.id
        else:
            owner = None
            owner_id = None
            for mm in m.chat.get_members(filter=ChatMembersFilter.ADMINISTRATORS):
                if mm.status == ChatMemberStatus.OWNER:
                    owner = mm.user
                    owner_id = owner.id
                    break
        if owner:
            owner_username = get_user_info(owner.id)
            caption = f"• USE ↦ {owner.mention}\n\n"
            caption += f"• Owner User ↦ {owner_username}"
            button = InlineKeyboardMarkup(
                [[InlineKeyboardButton(owner.first_name, user_id=owner.id)]]
            )
            if owner.photo:
                owner_user = c.invoke(GetFullUser(id=(c.resolve_peer(owner_id))))
                photo = owner_user.full_user.profile_photo
                video = photo.video_sizes[0] if photo.video_sizes else None
                if video:
                    file = BytesIO()
                    for byte in c.stream_media(
                            message=FileId(
                                file_type=FileType.PHOTO,
                                dc_id=photo.dc_id,
                                media_id=photo.id,
                                access_hash=photo.access_hash,
                                file_reference=photo.file_reference,
                                thumbnail_source=ThumbnailSource.THUMBNAIL,
                                thumbnail_file_type=FileType.PHOTO,
                                thumbnail_size=video.type,
                                volume_id=0, local_id=0).encode()):
                        file.write(byte)
                    file.name = f'{owner.id}vid.mp4'
                    m.reply_animation(file, caption=caption, reply_markup=button)
                else:
                    for photo in c.get_chat_photos(owner_id, limit=1):
                        m.reply_photo(photo.file_id, caption=caption, reply_markup=button)
            else:
                m.reply(caption, reply_markup=button)

   if text == 'اطردني':
     if r.get(f'{m.chat.id}:enableKickMe:{Dev_Esraa}'):
        get = m.chat.get_member(m.from_user.id)
        if get.status in [ChatMemberStatus.OWNER, ChatMemberStatus.ADMINISTRATOR]:
           return m.reply(f'{k} ممنوع طرد الحلوين')
        if admin_pls(m.from_user.id,m.chat.id):
           return m.reply(f'{k} ممنوع طرد الحلوين')
        else:
           m.reply(f'طردتك يانفسية , وارسلت لك الرابط خاص تقدر ترجع متى مابغيت يامعقد')
           m.chat.ban_member(m.from_user.id)
           time.sleep(0.5)
           c.unban_chat_member(m.chat.id, m.from_user.id)
           link = c.get_chat(m.chat.id).invite_link
           try:
             c.send_message(m.from_user.id, f'{k} حبيبي النفسية رابط القروب الي طردتك منه: {link}')
           except:
             pass
           return False
           
   if text == 'الرابط':
      if not r.get(f'{m.chat.id}:disableLINK:{Dev_Esraa}'):
          link = c.get_chat(m.chat.id).invite_link
          join_group_button = InlineKeyboardButton(f"{m.chat.title}", url=link)
          inline_keyboard = InlineKeyboardMarkup(inline_keyboard=[[join_group_button]])
          return m.reply(f'[{m.chat.title}]({link})', reply_markup=inline_keyboard)
          
   if m.text == 'نداء':
      if not r.get(f'{m.chat.id}:disableNdA:{Dev_Esraa}'):
          chat_id = m.chat.id
          mm = c.get_chat_members(chat_id)
          mmm = [mm for mm in mm if not mm.user.is_bot and not mm.user.is_deleted]
          rrm = random.choice(mmm)
          rmm = f"[{rrm.user.first_name}](tg://user?id={rrm.user.id})"
          rm = random.choice([f"وين مختفي ي حلو {rmm}",f"بسك نوم تعال {rmm}",f"القروب مشتاق لك {rmm}",f"وين الغيبه {rmm}",f"لاتجي انت بالذات {rmm}",f"ي واحشنا {rmm}",f"مصدق انهم ينادونك {rmm}",f"ي الغثيث تعال {rmm}",f"ينادونك {rmm}"])
          c.send_message(chat_id, rm, reply_to_message_id=m.id)

   if m.text == 'زوجني':
      if not r.get(f'{m.chat.id}:disableZogNY:{Dev_Esraa}'):
          chat_id = m.chat.id
          mm = c.get_chat_members(chat_id)
          mmm = [mm for mm in mm if not mm.user.is_bot and not mm.user.is_deleted]
          rrm = random.choice(mmm)
          rmm = f"[{rrm.user.first_name}](tg://user?id={rrm.user.id})"
          rm = random.choice([f"زوجتك ↓↓↓ \n {rmm}",f"زوجتك ↓↓↓ \n {rmm}"])
          c.send_message(chat_id, rm, reply_to_message_id=m.id)

   if text == 'انشاء رابط':
     if not mod_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} هذا الامر يخص 〖 Myth,المالك الاساسي ,المدير 〗 فقط')
     link = c.get_chat(m.chat.id).invite_link
     c.revoke_chat_invite_link(m.chat.id,link)
     return m.reply(f'{k} ابشر سويت رابط جديد ارسل "الرابط"')
   
   if text.startswith('@all'):
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} هذا الامر يخص〚 الادمن,المدير,المنشئ,Myth 〛فقط')
     if r.get(f'{m.chat.id}:disableALL:{Dev_Esraa}'):
       return m.reply('المنشن معطل')
     if r.get(f'{m.chat.id}:inMention:{Dev_Esraa}'):
       return False
     if r.get(f'{m.chat.id}:inMentionWAIT:{Dev_Esraa}'):
       get = r.ttl(f'{m.chat.id}:inMentionWAIT:{Dev_Esraa}')
       tm = time.strftime('%M:%S', time.gmtime(get))
       return m.reply(f'{k} سويت منشن من شوي تعال بعد {tm}')
     else:
       if len(text.split()) > 1:
          reason = text.split(None,1)[1]
       else:
          reason = ''
       users_list = []
       r.set(f'{m.chat.id}:inMention:{Dev_Esraa}',1)
       m.reply(f'{k} بسوي منشن يحلو ، اذا تبي توقفه ارسل `/Cancel` او `ايقاف`')
       for mm in m.chat.get_members(limit=150):
          if mm.user and not mm.user.is_deleted and not mm.user.is_bot:
             users_list.append(mm.user.mention)
       final_list = [users_list[x:x+5] for x in range(0, len(users_list),5)]
       ftext = f"{reason}\n\n"
       for a in final_list:
           for i in a:
             if not r.get(f'{m.chat.id}:inMention:{Dev_Esraa}'):
               return False 
             ftext += f"{i} , "
           c.send_message(
                m.chat.id,
                ftext
           )
           ftext = f"{reason}\n\n"
       r.delete(f'{m.chat.id}:inMention:{Dev_Esraa}')
       r.set(f'{m.chat.id}:inMentionWAIT:{Dev_Esraa}',1, ex=1200)
 
   if text.lower() == '/cancel' or text == 'ايقاف':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:inMention:{Dev_Esraa}'):
         return m.reply(f'{k} مو قاعده اسوي منشن ركز')
       else:
         r.delete(f'{m.chat.id}:inMention:{Dev_Esraa}')
         return m.reply('ابشر وقفت المنشن')
       
   if text == 'منشن':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} هذا الامر يخص〚 الادمن,المدير,المنشئ,Myth 〛 فقط')
     return m.reply('استخدم امر\n`@all` مع الكلام')
   
   if text == 'تعطيل المنشن':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableALL:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention} \n{k} المنشن معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableALL:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention} \n{k} ابشر عطلت المنشن')
   
   if text == 'تعطيل النداء':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableNdA:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention} \n{k} النداء معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableNdA:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention} \n{k} ابشر عطلت النداء')
 
   if text == 'تفعيل النداء':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableNdA:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention} \n{k} النداء مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableNdA:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention} \n{k} ابشر فعلت النداء')

   if text == 'تعطيل زوجني':
     if not mod_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableZogNY:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} زوجني معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableZogNY:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت زوجني')

   if text == 'تفعيل زوجني':
     if not mod_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableZogNY:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} زوجني مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableZogNY:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت زوجني')

   if text == 'تفعيل المنشن':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableALL:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} المنشن مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableALL:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت المنشن')
         
   if text == 'تعطيل امسح':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableallMd:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} امسح معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableallMd:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت امسح')
   
   if text == 'تفعيل امسح':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableallMd:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} امسح مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableallMd:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت امسح')
         
   if text == 'تعطيل الترحيب':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableWelcome:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الترحيب معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableWelcome:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت الترحيب')
   
   if text == 'تفعيل الترحيب':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableWelcome:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الترحيب مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableWelcome:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت الترحيب')
   

   if text == 'تعطيل الرابط':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableLINK:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الرابط معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableLINK:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت الرابط')
   
   if text == 'تفعيل الرابط':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableLINK:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الرابط مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableLINK:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت الرابط')
   
   if text == 'تعطيل البايو':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableBio:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} البايو معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableBio:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت البايو')
   
   if text == 'تفعيل البايو':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableBio:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} البايو مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableBio:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت البايو')
   
   if text == 'تعطيل اطردني':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:enableKickMe:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} اطردني معطل من قبل')
       else:
         r.delete(f'{m.chat.id}:enableKickMe:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت اطردني')
   
   if text == 'تفعيل اطردني':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:enableKickMe:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} اطردني مفعل من قبل')
       else:
         r.set(f'{m.chat.id}:enableKickMe:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت اطردني')
   
   if text == 'تعطيل التحقق':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:enableVerify:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} التحقق معطل من قبل')
       else:
         r.delete(f'{m.chat.id}:enableVerify:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت التحقق')
   
   if text == 'تفعيل التحقق':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:enableVerify:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} التحقق مفعل من قبل')
       else:
         r.set(f'{m.chat.id}:enableVerify:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت التحقق')

   if text == 'تعطيل انطقي' or text == 'تعطيل انطق':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableSay:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} انطقي معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableSay:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت انطقي')
   
   if text == 'تفعيل انطقي' or text == 'تفعيل انطق':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableSay:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} انطقي مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableSay:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت انطقي')
   
   if text.startswith('انطق '):
     if not r.get(f'{m.chat.id}:disableSay:{Dev_Esraa}'):
         txt = text.split(None,1)[1]
         if len(txt) > 500:
           return m.reply('توكل مايمدي انطق اكثر من ٥٠٠ حرف بتعب بعدين') 
         """
         det = translator.detect(txt).lang.lower()
         if det == 'fa' or det == 'ar':
           lang = 'ar'
         else:
           lang = det
         """
         id = random.randint(999,10000)
         """
         o = gtts.gTTS(text=txt, lang="ar", slow=False)
         o.save(f'zaid{id}.mp3')
         """
         with open(f"zaid{id}.mp3","wb") as f:
           try: c.send_chat_action(m.chat.id, ChatAction.RECORD_AUDIO)
           except: pass
           f.write(requests.get(f"https://eduardo-tate.com/AI/voice.php?text={txt}&model=3").content)
         '''
         audio = MP3(f'zaid{id}.mp3')
         duration=int(audio.info.length)
         os.rename(f'zaid{id}.mp3',f'zaid{id}.ogg')
         TelegramBot.send_voice(
         m.chat.id,
         voice,
         caption=f'الكلمة: {txt}',
         duration=duration
         )
         '''
         try: c.send_chat_action(m.chat.id, ChatAction.RECORD_AUDIO)
         except: pass
         os.system(f'ffmpeg -i zaid{id}.mp3 -ac 1 -strict -2 -codec:a libopus -b:a 128k -vbr off -ar 24000 zaid{id}.ogg')
         try: c.send_chat_action(m.chat.id, ChatAction.UPLOAD_AUDIO)
         except: pass
         m.reply_voice(f'zaid{id}.ogg',caption=f'الكلمة: {txt}')
         '''
         voice = open(f'zaid{id}.ogg','rb')
         url = f"https://api.telegram.org/bot{c.bot_token}/sendVoice"
         response=requests.post(url, data={'chat_id': m.chat.id,'caption':f'الكلمة: {txt}','reply_to_message_id':m.id}, files={'voice': voice})
         os.remove(f'zaid{id}.ogg')
         '''
         os.remove(f'zaid{id}.ogg')
         os.remove(f'zaid{id}.mp3')
         return True
   
   if text.startswith('انطقي '):
     if not r.get(f'{m.chat.id}:disableSay:{Dev_Esraa}'):
         txt = text.split(None,1)[1]
         if len(txt) > 500:
           return m.reply('توكل مايمدي انطق اكثر من ٥٠٠ حرف بتعب بعدين') 
         """
         det = translator.detect(txt).lang.lower()
         if det == 'fa' or det == 'ar':
           lang = 'ar'
         else:
           lang = det
         """
         id = random.randint(999,10000)
         """
         o = gtts.gTTS(text=txt, lang="ar", slow=False)
         o.save(f'zaid{id}.mp3')
         """
         with open(f"zaid{id}.mp3","wb") as f:
           try: c.send_chat_action(m.chat.id, ChatAction.RECORD_AUDIO)
           except: pass
           f.write(requests.get(f"https://eduardo-tate.com/AI/voice.php?text={txt}").content)
         '''
         audio = MP3(f'zaid{id}.mp3')
         duration=int(audio.info.length)
         os.rename(f'zaid{id}.mp3',f'zaid{id}.ogg')
         TelegramBot.send_voice(
         m.chat.id,
         voice,
         caption=f'الكلمة: {txt}',
         duration=duration
         )
         '''
         try: c.send_chat_action(m.chat.id, ChatAction.RECORD_AUDIO)
         except: pass
         os.system(f'ffmpeg -i zaid{id}.mp3 -ac 1 -strict -2 -codec:a libopus -b:a 128k -vbr off -ar 24000 zaid{id}.ogg')
         try: c.send_chat_action(m.chat.id, ChatAction.UPLOAD_AUDIO)
         except: pass
         m.reply_voice(f'zaid{id}.ogg',caption=f'الكلمة: {txt}')
         '''
         voice = open(f'zaid{id}.ogg','rb')
         url = f"https://api.telegram.org/bot{c.bot_token}/sendVoice"
         response=requests.post(url, data={'chat_id': m.chat.id,'caption':f'الكلمة: {txt}','reply_to_message_id':m.id}, files={'voice': voice})
         os.remove(f'zaid{id}.ogg')
         '''
         os.remove(f'zaid{id}.ogg')
         os.remove(f'zaid{id}.mp3')
         return True
   
   if (text == 'وش يقول' or text == 'وش تقول؟') and m.reply_to_message and m.reply_to_message.voice:
       if m.reply_to_message.voice.file_size > 20971520:
          return m.reply('حجمه اكثر من ٢٠ ميجابايت، توكل')
       id = random.randint(99,1000)
       voice = m.reply_to_message.download(f"./zaid{id}.wav")
       s = sr.Recognizer()
       sound = AudioSegment.from_ogg(voice)
       wav_file = sound.export(voice, format="wav")
       with sr.AudioFile(wav_file) as src:
          audio_source = s.record(src)
       try:
          text = s.recognize_google(audio_source, language='ar-SA')
       except Exception as e:
          print (e)
          os.remove(f'zaid{id}.wav')
          return m.reply('عجزت افهم وش يقول ')
       os.remove(f'zaid{id}.wav')
       return m.reply(f'يقول : {text}')
   
   if (text == 'zaid' or text == 'زوز') and m.reply_to_message and m.reply_to_message.voice and m.from_user.id == 7716872374:
       if m.reply_to_message.voice.file_size > 20971520:
          return m.reply('حجمه اكثر من ٢٠ ميجابايت، توكل')
       id = random.randint(99,1000)
       voice = m.reply_to_message.download(f"./zaid{id}.wav")
       s = sr.Recognizer()
       sound = AudioSegment.from_ogg(voice)
       wav_file = sound.export(voice, format="wav")
       with sr.AudioFile(wav_file) as src:
          audio_source = s.record(src)
       try:
          text = s.recognize_google(audio_source, language='en-US')
       except Exception as e:
          print (e)
          os.remove(f'zaid{id}.wav')
          return m.reply('عجزت افهم وش يقول ')
       os.remove(f'zaid{id}.wav')
       return m.reply(f'يقول : {text}')
  
   if text.startswith('منع '):
      if mod_pls(m.from_user.id,m.chat.id):
         noice = text.split(None, 1)[1]
         if r.sismember(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}', noice):
           return m.reply(f'{k} الكلمة ( {noice} ) موجودة بقائمة المنع',disable_web_page_preview=True)
         else:
           r.sadd(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}', noice)
           return m.reply(f'{k} الكلمة ( {noice} ) اضفتها الى قائمة المنع',disable_web_page_preview=True)
   
   if text.startswith('الغاء منع ') and len(text.split()) > 2:
      if mod_pls(m.from_user.id,m.chat.id):
         noice = text.split(None, 2)[2]
         if not r.sismember(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}', noice):
           return m.reply(f'{k} الكلمة ( {noice} ) مو مضافة بقائمة المنع',disable_web_page_preview=True)
         else:
           r.srem(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}', noice)
           return m.reply(f'{k} ابشر مسحت ( {noice} ) من قائمة المنع',disable_web_page_preview=True)

   if text == 'منع' and m.reply_to_message and m.reply_to_message.media:
      if mod_pls(m.from_user.id,m.chat.id):
         rep = m.reply_to_message
         if rep.sticker:
           file_id = rep.sticker.file_id
           type = 'sticker'
         if rep.animation:
           file_id = rep.animation.file_id
           type = 'animation'
         if rep.photo:
           file_id = rep.photo.file_id
           type = 'photo'
         if rep.video:
           file_id = rep.photo.file_id
           type = 'video'
         if rep.voice:
           file_id = rep.voice.file_id
           type = 'voice'
         if rep.audio:
           file_id = rep.audio.file_id
           type = 'audio'
         if rep.document:
           file_id = rep.document.file_id
           type = 'document'
         
         id = file_id[-6:]
         if r.get(f'{id}:NotAllow:{m.chat.id}{Dev_Esraa}'):
            return m.reply(f'{k} موجودة بقائمة المنع')
         else:
            r.set(f'{id}:NotAllow:{m.chat.id}{Dev_Esraa}', 1)
            r.sadd(f'{m.chat.id}:NotAllowedList:{Dev_Esraa}', f'file={id}&by={m.from_user.id}&type={type}&file_id={file_id}')
            return m.reply(f'{k} واضفناها لقائمة المنع')
   
   if text == 'الغاء منع' and m.reply_to_message and m.reply_to_message.media:
      if mod_pls(m.from_user.id,m.chat.id):
         rep = m.reply_to_message
         if rep.sticker:
           file_id = rep.sticker.file_id
           type = 'sticker'
         if rep.animation:
           file_id = rep.animation.file_id
           type = 'animation'
         if rep.photo:
           file_id = rep.photo.file_id
           type = 'photo'
         if rep.video:
           file_id = rep.photo.file_id
           type = 'video'
         if rep.voice:
           file_id = rep.voice.file_id
           type = 'voice'
         if rep.audio:
           file_id = rep.audio.file_id
           type = 'audio'
         if rep.document:
           file_id = rep.document.file_id
           type = 'document'
         
         id = file_id[-6:]
         if not r.get(f'{id}:NotAllow:{m.chat.id}{Dev_Esraa}'):
            return m.reply(f'{k} مو موجودة بقائمة المنع')
         else:
            r.delete(f'{id}:NotAllow:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:NotAllowedList:{Dev_Esraa}', f'file={id}&by={m.from_user.id}&type={type}&file_id={file_id}')
            return m.reply(f'{k} ابشر شلتها من قائمه المنع')

   if text == 'منع' and m.reply_to_message and not m.reply_to_message.media:
      if mod_pls(m.from_user.id,m.chat.id):
         return m.reply(f'{k} المنع بالرد فقط للوسائط')
   
   if text == 'قائمه المنع' or text == 'قائمة المنع':
      text1 = 'الكلمات الممنوعة:\n'
      text2 = 'الوسائط الممنوعة:\n'
      count = 1
      count2 = 1
      if mod_pls(m.from_user.id,m.chat.id):
        if not r.smembers(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}') and not r.smembers(f'{m.chat.id}:NotAllowedList:{Dev_Esraa}'):
          return m.reply(f'{k} مافي شي ممنوع')
        else:
          if not r.smembers(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}'):
             text1 += 'لايوجد'
          else:
            for a in r.smembers(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}'):
              text1 += f'{count} - {a}\n'
              count += 1
          if not r.smembers(f'{m.chat.id}:NotAllowedList:{Dev_Esraa}'):
              text2 += 'لايوجد'
          else:
            for a in r.smembers(f'{m.chat.id}:NotAllowedList:{Dev_Esraa}'):
               g = a
               id = g.split('file=')[1].split('&')[0]
               by = g.split('by=')[1].split('&')[0]
               type = g.split('type=')[1].split('&')[0]
               text2 += f'{count2} - (`{id}`) ↣ ( [{type}](tg://user?id={by}) )\n'
          return m.reply(f'{text1}\n{text2}', disable_web_page_preview=True)
      
   if text == 'مسح قائمه المنع' or text == 'مسح قائمة المنع':
      if mod_pls(m.from_user.id,m.chat.id):
        if not r.smembers(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}') and not r.smembers(f'{m.chat.id}:NotAllowedList:{Dev_Esraa}'):
          return m.reply(f'{k} مافي شي ممنوع')
        else:
          if r.smembers(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}'):
               r.delete(f'{m.chat.id}:NotAllowedListText:{Dev_Esraa}')
          if r.smembers(f'{m.chat.id}:NotAllowedList:{Dev_Esraa}'):
            for a in r.smembers(f'{m.chat.id}:NotAllowedList:{Dev_Esraa}'):
               file_id = a.split('file=')[1].split('&by=')[0]
               r.delete(f'{file_id}:NotAllow:{m.chat.id}{Dev_Esraa}')
          r.delete(f'{m.chat.id}:NotAllowedList:{Dev_Esraa}')
          return m.reply(f'{k} ابشر مسحت قائمة المنع')
          
               
   if text == 'قفل الكل':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockEdit:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockEditM:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockVoice:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockVideo:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockNot:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockPhoto:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockPersian:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockStickers:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockFiles:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockAnimations:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockUrls:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockHashtags:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockBots:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockTags:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockMessages:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockSpam:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockForward:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockSHTM:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockaddContacts:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockAudios:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockChannels:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockJoin:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockInline:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockNSFW:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ 「 {m.from_user.mention} 」 \n{k} كل شي مقفل يالطيب!')
       else:
         m.reply(f'{k} تم قفل جميع الاوامر \n{k} بواسطة ↤ {m.from_user.mention}')
         r.set(f'{m.chat.id}:mute:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockJoin:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockChannels:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockEdit:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockEditM:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockVoice:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockVideo:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockNot:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockPhoto:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockStickers:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockAnimations:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockFiles:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockPersian:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockUrls:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockHashtags:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockMessages:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockTags:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockBots:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockSpam:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockInline:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockForward:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockAudios:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockaddContacts:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockSHTM:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockNSFW:{Dev_Esraa}',1)
         return False 
   
   if text == 'فتح الكل':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockEdit:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockEditM:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockVoice:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockVideo:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockNot:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockPhoto:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockPersian:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockStickers:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockFiles:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockAnimations:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockUrls:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockHashtags:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockBots:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockTags:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockMessages:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockSpam:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockForward:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockSHTM:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockaddContacts:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockAudios:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockChannels:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockJoin:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockInline:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockNSFW:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention} \n{k} كل شي مفتوح يالطيب!')
       else:
         m.reply(f'{k} تم فتح جميع الاوامر \n{k} بواسطة ↤ {m.from_user.mention}')
         r.delete(f'{m.chat.id}:mute:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockJoin:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockChannels:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockEdit:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockEditM:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockVoice:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockVideo:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockNot:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockPhoto:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockStickers:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockAnimations:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockFiles:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockPersian:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockUrls:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockHashtags:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockMessages:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockTags:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockBots:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockSpam:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockInline:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockForward:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockAudios:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockaddContacts:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockSHTM:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockKFR:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockNSFW:{Dev_Esraa}')
         return False 
   
   if text == 'تفعيل الحماية' or text == 'تفعيل الحمايه':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockEditM:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockVoice:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockVideo:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockPhoto:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockPersian:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockStickers:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockFiles:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockAnimations:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockUrls:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockTags:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockMessages:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockSpam:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockForward:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockSHTM:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockAudios:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockChannels:{Dev_Esraa}') and r.get(f'{m.chat.id}:lockNSFW:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ 「 {m.from_user.mention} 」 \n{k} الحماية مفعله من قبل')
       else:
         m.reply(f'{k} بواسطة ↤ 「 {m.from_user.mention} 」 \n{k} ابشر فعلت الحمايه')
         
         r.set(f'{m.chat.id}:lockChannels:{Dev_Esraa}',1)
         r.delete(f'{m.chat.id}:disableWarn:{Dev_Esraa}')
         r.set(f'{m.chat.id}:lockVoice:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockVideo:{Dev_Esraa}',1)   
         r.set(f'{m.chat.id}:lockPhoto:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockStickers:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockAnimations:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockFiles:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockPersian:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockUrls:{Dev_Esraa}',1)         
         r.set(f'{m.chat.id}:lockMessages:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockTags:{Dev_Esraa}',1)         
         r.set(f'{m.chat.id}:lockSpam:{Dev_Esraa}',1)         
         r.set(f'{m.chat.id}:lockForward:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockAudios:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockSHTM:{Dev_Esraa}',1)
         r.set(f'{m.chat.id}:lockNSFW:{Dev_Esraa}',1)
         return False 
   
   if text == 'تعطيل الحماية' or text == 'تعطيل الحمايه':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockEditM:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockVoice:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockVideo:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockPhoto:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockPersian:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockStickers:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockFiles:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockAnimations:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockUrls:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockTags:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockMessages:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockSpam:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockForward:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockSHTM:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockAudios:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockChannels:{Dev_Esraa}') and not r.get(f'{m.chat.id}:lockNSFW:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention} \n{k} الحماية معطله من قبل')
       else:
         m.reply(f'{k} بواسطة ↤ {m.from_user.mention} \n{k} ابشر عطلت الحمايه')
         
         r.delete(f'{m.chat.id}:lockChannels:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockVoice:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockVideo:{Dev_Esraa}')   
         r.delete(f'{m.chat.id}:lockPhoto:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockStickers:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockAnimations:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockFiles:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockPersian:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockUrls:{Dev_Esraa}')         
         r.delete(f'{m.chat.id}:lockMessages:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockTags:{Dev_Esraa}')         
         r.delete(f'{m.chat.id}:lockSpam:{Dev_Esraa}')         
         r.delete(f'{m.chat.id}:lockForward:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockAudios:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockSHTM:{Dev_Esraa}')
         r.delete(f'{m.chat.id}:lockNSFW:{Dev_Esraa}')
         return False 
   
   if text == 'قفل الدردشة' or text == 'قفل الدردشه' or text == 'قفل الشات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:mute:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'الشات'))
       else:
         r.set(f'{m.chat.id}:mute:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الشات'))
   
   if text == 'فتح الدردشة' or text == 'فتح الدردشه' or text == 'فتح الشات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:mute:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'الشات'))
       else:
         r.delete(f'{m.chat.id}:mute:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الشات'))
   

   if text == 'قفل الاستوري' or text == 'قفل القصص':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockStory:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'الاستوري'))
       else:
         r.set(f'{m.chat.id}:lockStory:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الاستوري'))
   
   if text == 'فتح الاستوري' or text == 'فتح القصص':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockStory:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'الاستوري'))
       else:
         r.delete(f'{m.chat.id}:lockStory:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الاستوري'))

   if text == 'قفل التعديل':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockEdit:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'التعديل'))
       else:
         r.set(f'{m.chat.id}:lockEdit:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'التعديل'))
   
   if text == 'فتح التعديل':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockEdit:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'التعديل'))
       else:
         r.delete(f'{m.chat.id}:lockEdit:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'التعديل'))
   
   if text == 'قفل تعديل الميديا':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockEditM:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'تعديل الميديا'))
       else:
         r.set(f'{m.chat.id}:lockEditM:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'تعديل الميديا'))
   
   if text == 'فتح تعديل الميديا':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockEditM:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'تعديل الميديا'))
       else:
         r.delete(f'{m.chat.id}:lockEditM:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'تعديل الميديا'))
  
   if text == 'قفل الفويسات' or text == 'قفل الصوت':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockVoice:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'الفويس'))
       else:
         r.set(f'{m.chat.id}:lockVoice:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الفويس'))
   
   if text == 'فتح الفويسات' or text == 'فتح الصوت':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockVoice:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'الفويس'))
       else:
         r.delete(f'{m.chat.id}:lockVoice:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الفويس'))
   
   if text == 'قفل الفيديو' or text == 'قفل الفيديوهات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockVideo:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'الفيديو'))
       else:
         r.set(f'{m.chat.id}:lockVideo:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الفيديو'))
   
   if text == 'فتح الفيديو' or text == 'فتح الفيديوهات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockVideo:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'الفيديو'))
       else:
         r.delete(f'{m.chat.id}:lockVideo:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الفيديو'))
   
   if text == 'قفل الاشعارات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockNot:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'الاشعارات'))
       else:
         r.set(f'{m.chat.id}:lockNot:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الاشعارات'))
   
   if text == 'فتح الاشعارات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockNot:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'الاشعارات'))
       else:
         r.delete(f'{m.chat.id}:lockNot:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الاشعارات'))
   
   if text == 'قفل الصور':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockPhoto:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'الصور'))
       else:
         r.set(f'{m.chat.id}:lockPhoto:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الصور'))
   
   if text == 'فتح الصور':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockPhoto:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'الصور'))
       else:
         r.delete(f'{m.chat.id}:lockPhoto:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الصور'))
   
   if text == 'قفل الملصقات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockStickers:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'الملصقات'))
       else:
         r.set(f'{m.chat.id}:lockStickers:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الملصقات'))
   
   if text == 'فتح الملصقات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockStickers:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'الملصقات'))
       else:
         r.delete(f'{m.chat.id}:lockStickers:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الملصقات'))
   
   if text == 'قفل الفارسيه':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockPersian:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'الفارسيه'))
       else:
         r.set(f'{m.chat.id}:lockPersian:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الفارسيه'))
   
   if text == 'فتح الفارسيه':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockPersian:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'الفارسيه'))
       else:
         r.delete(f'{m.chat.id}:lockPersian:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الفارسيه'))
         
   if text == 'قفل الملفات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockFiles:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'الملفات'))
       else:
         r.set(f'{m.chat.id}:lockFiles:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الملفات'))
   
   if text == 'فتح الملفات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockFiles:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'الملفات'))
       else:
         r.delete(f'{m.chat.id}:lockFiles:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الملفات'))
         
   if text == 'قفل المتحركات' or text == 'قفل المتحركه':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockAnimations:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'المتحركات'))
       else:
         r.set(f'{m.chat.id}:lockAnimations:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'المتحركات'))
   
   if text == 'فتح المتحركات' or text == 'فتح المتحركه':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockAnimations:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'المتحركات'))
       else:
         r.delete(f'{m.chat.id}:lockAnimations:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'المتحركات'))
         
   if text == 'قفل الروابط':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockUrls:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'الروابط'))
       else:
         r.set(f'{m.chat.id}:lockUrls:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الروابط'))
   
   if text == 'فتح الروابط':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockUrls:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'الروابط'))
       else:
         r.delete(f'{m.chat.id}:lockUrls:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الروابط'))
   
   if text == 'قفل الهشتاق' or text == 'قفل الهاشتاق':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockHashtags:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'الهاشتاق'))
       else:
         r.set(f'{m.chat.id}:lockHashtags:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الهاشتاق'))
   
   if text == 'فتح الهشتاق' or text == 'فتح الهاشتاق':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockHashtags:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'الهاشتاق'))
       else:
         r.delete(f'{m.chat.id}:lockHashtags:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الهاشتاق'))
   
   if text == 'قفل البوتات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockBots:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'البوتات'))
       else:
         r.set(f'{m.chat.id}:lockBots:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'البوتات'))
   
   if text == 'فتح البوتات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockBots:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'البوتات'))
       else:
         r.delete(f'{m.chat.id}:lockBots:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'البوتات'))
   
   if text == 'قفل اليوزرات' or text == 'قفل المنشن':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockTags:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'اليوزرات'))
       else:
         r.set(f'{m.chat.id}:lockTags:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'اليوزرات'))
   
   if text == 'فتح اليوزرات' or text == 'فتح المنشن':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockTags:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'اليوزرات'))
       else:
         r.delete(f'{m.chat.id}:lockTags:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'اليوزرات'))
   
   """
   if text == 'قفل الكفر' or text == 'قفل الشيعه' or text == 'قفل الشيعة':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockKFR:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'الكفر'))
       else:
         r.set(f'{m.chat.id}:lockKFR:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الكفر'))
   
   if text == 'فتح الكفر' or text == 'فتح الشيعه' or text == 'فتح الشيعة':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockKFR:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'الكفر'))
       else:
         r.delete(f'{m.chat.id}:lockKFR:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الكفر'))
   """
   
   if text == 'قفل الإباحي' or text == 'قفل الاباحي':
     if not owner_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockNSFW:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'الإباحي'))
       else:
         r.set(f'{m.chat.id}:lockNSFW:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الإباحي'))
   
   if text == 'فتح الإباحي' or text == 'فتح الاباحي':
     if not owner_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockNSFW:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'االإباحي'))
       else:
         r.delete(f'{m.chat.id}:lockNSFW:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الإباحي'))
   
   if text == 'قفل الكلام الكثير' or text == 'قفل الكلايش':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockMessages:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'الكلام الكثير'))
       else:
         r.set(f'{m.chat.id}:lockMessages:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الكلام الكثير'))
   
   if text == 'فتح الكلام الكثير' or text == 'فتح الكلايش':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockMessages:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'الكلام الكثير'))
       else:
         r.delete(f'{m.chat.id}:lockMessages:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الكلام الكثير'))
   
   if text == 'قفل التكرار':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockSpam:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'التكرار'))
       else:
         r.set(f'{m.chat.id}:lockSpam:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'التكرار'))
   
   if text == 'فتح التكرار':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockSpam:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'التكرار'))
       else:
         r.delete(f'{m.chat.id}:lockSpam:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'التكرار'))
   
   if text == 'قفل التوجيه':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockForward:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'التوجيه'))
       else:
         r.set(f'{m.chat.id}:lockForward:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'التوجيه'))
   
   if text == 'فتح التوجيه':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockForward:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'التوجيه'))
       else:
         r.delete(f'{m.chat.id}:lockForward:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'التوجيه'))
   
   if text == 'قفل الانلاين':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockInline:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'الانلاين'))
       else:
         r.set(f'{m.chat.id}:lockInline:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الانلاين'))
   
   if text == 'فتح الانلاين':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockInline:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'الانلاين'))
       else:
         r.delete(f'{m.chat.id}:lockInline:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الانلاين'))
  
   
   if text == 'قفل السب':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockSHTM:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'السب'))
       else:
         r.set(f'{m.chat.id}:lockSHTM:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'السب'))
   
   if text == 'فتح السب':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockSHTM:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'السب'))
       else:
         r.delete(f'{m.chat.id}:lockSHTM:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'السب'))
   
   if text == 'قفل الاضافه' or text == 'قفل الاضافة' or text == 'قفل الجهات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockaddContacts:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'الاضافه'))
       else:
         r.set(f'{m.chat.id}:lockaddContacts:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الاضافه'))
   
   if text == 'فتح الاضافه' or text == 'فتح الاضافة' or text == 'فتح الجهات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockaddContacts:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'الاضافه'))
       else:
         r.delete(f'{m.chat.id}:lockaddContacts:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الاضافه'))
   
   if text == 'قفل دخول البوتات' or text == 'قفل الوهمي' or text == 'قفل الايراني':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockJoinPersian:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'دخول البوتات'))
       else:
         r.set(f'{m.chat.id}:lockJoinPersian:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'دخول البوتات'))
   
   if text == 'فتح دخول البوتات' or text == 'فتح الوهمي' or text == 'فتح الايراني':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockJoinPersian:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'دخول البوتات'))
       else:
         r.delete(f'{m.chat.id}:lockJoinPersian:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'دخول البوتات'))
   
   if text == 'قفل الصوت':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockAudios:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'الصوت'))
       else:
         r.set(f'{m.chat.id}:lockAudios:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الصوت'))
   
   if text == 'فتح الصوت':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockAudios:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'الصوت'))
       else:
         r.delete(f'{m.chat.id}:lockAudios:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الصوت'))
   
   if text == 'قفل القنوات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockChannels:{Dev_Esraa}'):
         return m.reply(locknn.format(k,m.from_user.mention,k,'القنوات'))
       else:
         r.set(f'{m.chat.id}:lockChannels:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'القنوات'))
   
   if text == 'فتح القنوات':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockChannels:{Dev_Esraa}'):
         return m.reply(Openn2.format(k,m.from_user.mention,k,'القنوات'))
       else:
         r.delete(f'{m.chat.id}:lockChannels:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'القنوات'))
   
   if text == 'قفل الدخول':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:lockJoin:{Dev_Esraa}'):
         return m.reply(lockn.format(k,m.from_user.mention,k,'الدخول'))
       else:
         r.set(f'{m.chat.id}:lockJoin:{Dev_Esraa}',1)
         return m.reply(lock.format(k,m.from_user.mention,k,'الدخول'))
   
   if text == 'فتح الدخول':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:lockJoin:{Dev_Esraa}'):
         return m.reply(Openn.format(k,m.from_user.mention,k,'الدخول'))
       else:
         r.delete(f'{m.chat.id}:lockJoin:{Dev_Esraa}')
         return m.reply(Open.format(k,m.from_user.mention,k,'الدخول'))

   if text == 'تعطيل التحذير':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} التحذير معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableWarn:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت التحذير')
         
   if text == 'امسح':
        if not admin_pls(m.from_user.id, m.chat.id):
            return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
        else:
            if r.get(f'{m.chat.id}:disableallMd:{Dev_Esraa}'):
                return m.reply(f'{k} عذراً امر امسح معطل من قبل المالكين اكتب ( `تفعيل امسح` )')
            else:
                media_key = f'{m.chat.id}:allMD:{Dev_Esraa}:media'
                stored_message_ids = r.smembers(media_key)
                if stored_message_ids:
                    try:
                        deleted_count = 0
                        for message_id in stored_message_ids:
                            c.delete_messages(m.chat.id, int(message_id))
                            deleted_count += 1
                        r.delete(media_key)
                        m.reply(f'{k} تم حذف {deleted_count} من الميديا')
                    except Exception as e:
                        print(f'{k} حدث خطأ أثناء حذف الميديا: {str(e)}')
                else:
                    return m.reply(f'{k} لا توجد ميديا بالقروب')

                
   if text == 'تفعيل التحذير':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableWarn:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} التحذير مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableWarn:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت التحذير')
   
   if text == 'تعطيل اليوتيوب':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableYT:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} اليوتيوب معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableYT:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت اليوتيوب')
   
   if text == 'تفعيل اليوتيوب':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableYT:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} اليوتيوب مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableYT:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت اليوتيوب')
   
   if text == 'تعطيل الساوند':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableSound:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الساوند معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableSound:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت الساوند')
   
   if text == 'تفعيل الساوند':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableSound:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الساوند مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableSound:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت الساوند')
   
   if text == 'تعطيل الانستا':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableINSTA:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الانستا معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableINSTA:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت الانستا')
   
   if text == 'تفعيل الانستا':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableINSTA:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الانستا مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableINSTA:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت الانستا')
   
   if text == 'تعطيل اهمس':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableWHISPER:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} اهمس معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableWHISPER:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت اهمس')
   
   if text == 'تفعيل اهمس':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableWHISPER:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} اهمس مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableWHISPER:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت اهمس')
   
   if text == 'تعطيل التيك':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableTik:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} التيك معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableTik:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت التيك')
   
   if text == 'تفعيل التيك':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableTik:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} التيك مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableTik:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت التيك')

   if text == 'تعطيل شازام':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableShazam:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} شازام معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableShazam:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت شازام')
   
   if text == 'تفعيل شازام':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableShazam:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} شازام مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableShazam:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت شازام')

   if text == 'تعطيل الالعاب':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableGames:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الالعاب معطله من قبل')
       else:
         r.set(f'{m.chat.id}:disableGames:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت الالعاب')
   
   if text == 'تفعيل الالعاب':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableGames:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الالعاب مفعله من قبل')
       else:
         r.delete(f'{m.chat.id}:disableGames:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت الالعاب')
   if text == 'تفعيل البنك':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableBank:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} البنك مفعل من قبل')
       else:
         r.delete(f'{m.chat.id}:disableBank:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت البنك')
         
   if text == 'تعطيل البنك':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableBank:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} البنك معطل من قبل')
       else:
         r.set(f'{m.chat.id}:disableBank:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت البنك')
         
   if text == 'تعطيل الكت':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableKto:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الكت معطله من قبل')
       else:
         r.set(f'{m.chat.id}:disableKto:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت الكت')
        
   if text == 'تعطيل الصور':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disablePhG:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الصور معطله من قبل')
       else:
         r.set(f'{m.chat.id}:disablePhG:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت الصور')
       
   if text == 'تفعيل الصور':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disablePhG:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الصور مفعله من قبل')
       else:
         r.delete(f'{m.chat.id}:disablePhG:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت الصور')
         
   if text == 'تفعيل الكت':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableKto:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الكت مفعله من قبل')
       else:
         r.delete(f'{m.chat.id}:disableKto:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت الكت')
         
   if text == 'تعطيل الترجمة' or text == 'تعطيل الترجمه':
     if not admin_pls(m.from_user.id,m.chat.id):
      return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableTrans:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الترجمه معطله من قبل')
       else:
         r.set(f'{m.chat.id}:disableTrans:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت الترجمه')
   
   if text == 'تفعيل الترجمة' or text == 'تفعيل الترجمه':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableTrans:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} الترجمه مفعله من قبل')
       else:
         r.delete(f'{m.chat.id}:disableTrans:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت الترجمه')
   
   if text == 'تعطيل التسلية' or text == 'تعطيل التسليه':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if r.get(f'{m.chat.id}:disableFun:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} التسلية معطله من قبل')
       else:
         r.set(f'{m.chat.id}:disableFun:{Dev_Esraa}',1)
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر عطلت التسلية')
   
   if text == 'تفعيل التسلية' or text == 'تفعيل التسليه':
     if not admin_pls(m.from_user.id,m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       if not r.get(f'{m.chat.id}:disableFun:{Dev_Esraa}'):
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} التسلية مفعله من قبل')
       else:
         r.delete(f'{m.chat.id}:disableFun:{Dev_Esraa}')
         return m.reply(f'{k} بواسطة ↤ {m.from_user.mention}\n{k} ابشر فعلت التسلية')

   if text == '/ar' and m.reply_to_message and (m.reply_to_message.text or m.reply_to_message.caption):
      if not r.get(f'{m.chat.id}:disableTrans:{Dev_Esraa}'):
          text = m.reply_to_message.text or m.reply_to_message.caption
          translation = requests.get(f'https://hozory.com/translate/?target=ar&text={text}').json()['result']['translate']
          m.reply(f'`{translation}`')
          
   if text == '/en' and m.reply_to_message and (m.reply_to_message.text or m.reply_to_message.caption):
      if not r.get(f'{m.chat.id}:disableTrans:{Dev_Esraa}'):
          text = m.reply_to_message.text or m.reply_to_message.caption
          translation = requests.get(f'https://hozory.com/translate/?target=en&text={text}').json()['result']['translate']
          m.reply(f'`{translation}`')
      
   
   if text == 'ترجمه' and m.reply_to_message and (m.reply_to_message.text or m.reply_to_message.caption):
      if not r.get(f'{m.chat.id}:disableTrans:{Dev_Esraa}'):
          text = m.reply_to_message.text or m.reply_to_message.caption
          # en = requests.get(f'https://hozory.com/translate/?target=en&text={text}').json()['result']['translate']
          # ar = requests.get(f'https://hozory.com/translate/?target=ar&text={text}').json()['result']['translate']
          ru = requests.get(f'https://hozory.com/translate/?target=ru&text={text}').json()['result']
          zh = requests.get(f'https://hozory.com/translate/?target=zh&text={text}').json()['result']
          fr = requests.get(f'https://hozory.com/translate/?target=fr&text={text}').json()['result']
          du = requests.get(f'https://hozory.com/translate/?target=de&text={text}').json()['result']
          tr = requests.get(f'https://hozory.com/translate/?target=tr&text={text}').json()['result']
          #txt = f"🇷🇺 : \n {ru}\n\n🇨🇳 : \n {zh}\n\n🇫🇷 :\n {fr}\n\n🇩🇪 :\n {du}\n\n🇹🇷 : \n{tr}"
          return m.reply(txt)
   
   if text.startswith("ترجمه ") and m.reply_to_message and (m.reply_to_message.text or m.reply_to_message.caption):
      if not r.get(f'{m.chat.id}:disableTrans:{Dev_Esraa}'):
          lang = text.split()[1]
          text = m.reply_to_message.text or m.reply_to_message.caption
          translation = requests.get(f'https://hozory.com/translate/?target={lang}&text={text}').json()['result']['translate']
          m.reply(f'`{translation}`')
   
   if text == 'ابلاغ' and m.reply_to_message:
      text = f'{k} تم ابلاغ المشرفين'
      cc = 0
      for mm in c.get_chat_members(m.chat.id,filter=ChatMembersFilter.ADMINISTRATORS):         
        if not mm.user.is_deleted and not mm.user.is_bot:
           cc += 1
           text += f'[⁪⁬⁪⁬⁮⁪⁬⁪⁬⁮](tg://user?id={mm.user.id})'
      if cc == 0:  return False
      return m.reply(text, reply_markup=InlineKeyboardMarkup(
        [[
          InlineKeyboardButton ('⚠️', callback_data='delAdminMSG')
        ]]
      ))
   
   
   if text == 'المقيدين':
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       co = 0
       cc = 1
       text = 'قائمه المقيديين •\n ━━━━━━━━━━━━\n'
       for mm in c.get_chat_members(m.chat.id,filter=ChatMembersFilter.RESTRICTED):
        if co == 100: break
        if not mm.user.is_deleted:
          co += 1
          user = get_user_info(mm.user.id)
          text += f'{cc} - {user} ࿓ ( `{mm.user.id}` )\n'
          cc += 1
       text += ''
       if co == 0:
         return m.reply(f'{k} مافيه مقيديين')
       else:
         return m.reply(text)
   
   if text == 'مسح المقيدين':
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       co = 0
       for mm in c.get_chat_members(m.chat.id,filter=ChatMembersFilter.RESTRICTED):
         co += 1
         c.restrict_chat_member(m.chat.id,
        mm.user.id, ChatPermissions(
        can_send_messages=True, can_send_media_messages=True,
        can_send_other_messages=True, can_send_polls=True,
        can_invite_users=True, can_add_web_page_previews=True,
        can_change_info=True, can_pin_messages=True))
       if co == 0:
          return m.reply(f'{k} مافيه مقيديين')
       else:
          return m.reply(f'{k} تم مسح ( {co} ) من المقيدين')
   
   if text == 'تثبيت' and m.reply_to_message:
     if admin_pls(m.from_user.id, m.chat.id):
        m.reply_to_message.pin(disable_notification=False)
        m.reply(f'{k} ابشر ثبتت الرسالة ')
   
   if text == 'الغاء التثبيت' and m.reply_to_message:
     if admin_pls(m.from_user.id, m.chat.id):
        m.reply_to_message.unpin()
        m.reply(f'{k} ابشر لغيت تثبيت الرسالة ')
   
   if text.startswith('تقييد') and len(text.split()) == 2:
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
        try:
          user = int(text.split()[1])
        except:
          user = text.split()[1].replace('@','')
        try:
          get = m.chat.get_member(user)
          if m.from_user.id == get.user.id:
             return m.reply('شفيك تبي تنزل نفسك')
          if pre_pls(get.user.id,m.chat.id):
             rank = get_rank(get.user.id,m.chat.id)
             return m.reply(f'{k} هييه مايمديك تقييد {rank} ياورع!')
          if get.status == ChatMemberStatus.RESTRICTED:
            return m.reply(f'{k} مقيد من قبل\n{k} المستخدم ↤ {get.user.mention}')
        except:
          return m.reply(f'{k} مافي عضو بهذا اليوزر')
        c.restrict_chat_member(m.chat.id,
        get.user.id, ChatPermissions(
        can_send_messages=False))
        return m.reply(f'{k} تم تقييده في المجموعه\n{k} المستخدم ↤ {get.user.mention}')
   
   if text == 'تقييد' and m.reply_to_message and m.reply_to_message.from_user:
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
        if m.from_user.id == m.reply_to_message.from_user.id:
          return m.reply('شفيك تبي تنزل نفسك')
        get = m.chat.get_member(m.reply_to_message.from_user.id)
        if pre_pls(m.reply_to_message.from_user.id,m.chat.id):
             rank = get_rank(m.reply_to_message.from_user.id,m.chat.id)
             return m.reply(f'{k} هييه مايمديك تقييد {rank} ياورع!')  
        if get.status == ChatMemberStatus.RESTRICTED:
          return m.reply(f'{k} مقيد من قبل\n{k} المستخدم ↤ {m.reply_to_message.from_user.mention}')
        c.restrict_chat_member(m.chat.id,
        m.reply_to_message.from_user.id, ChatPermissions(
        can_send_messages=False))
        return m.reply(f'{k} تم تقييده في المجموعه\n{k} المستخدم ↤ {m.reply_to_message.from_user.mention}')
   
   if text.startswith('الغاء تقييد ') or text.startswith('الغاء التقييد ') and len(text.split()) == 3:
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
        try:
          user = int(text.split()[2])
        except:
          user = text.split()[2].replace('@','')
        try:
          get = m.chat.get_member(user)
          if not get.status == ChatMemberStatus.RESTRICTED:
            return m.reply(f'{k} مو مقيد من قبل \n{k} المستخدم ↤ {get.user.mention}')
        except:
          return m.reply(f'{k} مافي عضو بهذا اليوزر')
        c.restrict_chat_member(m.chat.id,
        get.user.id, ChatPermissions(
        can_send_messages=True, can_send_media_messages=True,
        can_send_other_messages=True, can_send_polls=True,
        can_invite_users=True, can_add_web_page_previews=True,
        can_change_info=True, can_pin_messages=True))
        return m.reply(f'{k} ابشر الغيت تقييده\n{k} المستخدم ↤ {get.user.mention}')
   
   if text == 'الغاء تقييد' or text == 'الغاء التقييد' and m.reply_to_message and m.reply_to_message.from_user:
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
        get = m.chat.get_member(m.reply_to_message.from_user.id)
        if not get.status == ChatMemberStatus.RESTRICTED:
          return m.reply(f'{k} مو مقيد من قبل\n{k} المستخدم ↤ {m.reply_to_message.from_user.mention}')
        c.restrict_chat_member(m.chat.id,
        m.reply_to_message.from_user.id, ChatPermissions(
        can_send_messages=True, can_send_media_messages=True,
        can_send_other_messages=True, can_send_polls=True,
        can_invite_users=True, can_add_web_page_previews=True,
        can_change_info=True, can_pin_messages=True))
        return m.reply(f'{k} ابشر الغيت تقييده\n{k} المستخدم ↤ {m.reply_to_message.from_user.mention}')
  
   
   
   if text == 'المحظورين':
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       co = 0
       cc = 1
       text = 'المحظورين •\n ━━━━━━━━━━━━\n'
       for mm in c.get_chat_members(m.chat.id,filter=ChatMembersFilter.BANNED):
         if co == 100: break
         if mm.user:
           if not mm.user.is_deleted:
             co += 1
             user = get_user_info(mm.user.id)
             text += f'{cc} - {user} ࿓ ( `{mm.user.id}` )\n'
             cc += 1
         if mm.chat:
             co += 1
             user = f'@{mm.chat.username}'
             text += f'{cc} - {user} ࿓ (`{mm.chat.id}`)\n'
             cc += 1
       text += ''
       if co == 0:
         return m.reply(f'{k} مافيه محظورين')
       else:
         return m.reply(text)
   
   if text == 'مسح المحظورين':
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       co = 0
       for mm in c.get_chat_members(m.chat.id,filter=ChatMembersFilter.BANNED):
         if mm.user:
           co += 1
           c.unban_chat_member(m.chat.id,mm.user.id)
         if mm.chat:
           co += 1
           c.unban_chat_member(m.chat.id,mm.chat.id)
       if co == 0:
          return m.reply(f'{k} مافيه محظورين')
       else:
          return m.reply(f'{k} ابشر مسحت ( {co} ) من المحظورين')
   
   if text.startswith('حظر') and len(text.split()) == 2:
     if not '@' in text and not re.findall('[0-9]+', text):
          return
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
        try:
          user = int(text.split()[1])
        except:
          user = text.split()[1].replace('@','')
        try:
          get = m.chat.get_member(user)
          if m.from_user.id == get.user.id:
             return m.reply('شفيك تبي تنزل نفسك')
          if pre_pls(get.user.id,m.chat.id):
             rank = get_rank(get.user.id,m.chat.id)
             return m.reply(f'{k} هييه مايمديك تحظر {rank} ياورع!')
          if get.status == ChatMemberStatus.BANNED:
            return m.reply(f'{k} محظور من قبل\n{k} المستخدم ↤ {get.user.mention}')
        except:
          return m.reply(f'{k} مافي عضو بهذا اليوزر')
        m.chat.ban_member(get.user.id)
        return m.reply(f'{k} تم حظره من المجموعه\n{k} المستخدم ↤ {get.user.mention}')

   if text == 'حظر' and m.reply_to_message and m.reply_to_message.from_user:
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
        if m.from_user.id == m.reply_to_message.from_user.id:
          return m.reply('شفيك تبي تنزل نفسك')
        get = m.chat.get_member(m.reply_to_message.from_user.id)
        if pre_pls(m.reply_to_message.from_user.id,m.chat.id):
             rank = get_rank(m.reply_to_message.from_user.id,m.chat.id)
             return m.reply(f'{k} هييه مايمديك تحظر {rank} ياورع!')  
        if get.status == ChatMemberStatus.BANNED:
          return m.reply(f'{k} محظور من قبل \n{k} المستخدم ↤ {m.reply_to_message.from_user.mention}')
        m.chat.ban_member(m.reply_to_message.from_user.id)
        return m.reply(f'{k} تم حظره من المجموعه\n{k} المستخدم ↤ {m.reply_to_message.from_user.mention}')
   
   if text == 'طرد البوتات':
     if not owner_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
     else:
       co = 0
       for mm in m.chat.get_members(filter=ChatMembersFilter.BOTS):
         try:
           m.chat.ban_member(mm.user.id)
           co += 1
         except:
           pass
       if co == 0:
          return m.reply(f'{k} مافيه بوتات')
       else:
          return m.reply(f'{k} ابشر حظر ( {co} ) بوت')

   if text.startswith('طرد') and len(text.split()) == 2:
     if not '@' in text and not re.findall('[0-9]+', text):
          return
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
        try:
          user = int(text.split()[1])
        except:
          user = text.split()[1].replace('@','')
        try:
          get = m.chat.get_member(user)
          if m.from_user.id == get.user.id:
             return m.reply('شفيك تبي تنزل نفسك')
          if pre_pls(get.user.id,m.chat.id):
             rank = get_rank(get.user.id,m.chat.id)
             return m.reply(f'{k} هييه مايمديك تطرد {rank} ياورع!')
          if get.status == ChatMemberStatus.BANNED:
            return m.reply(f'{k} المستخدم ↤ {get.user.mention}\n{k} مطرود من قبل')
        except:
          return m.reply(f'{k} مافي عضو بهذا اليوزر')
        m.chat.ban_member(get.user.id)
        m.chat.unban_member(get.user.id)
        return m.reply(f'{k} تم طرده من المجموعه\n{k} المستخدم ↤ {get.user.mention}')

   
   if text == "اهمس" and m.reply_to_message and m.reply_to_message.from_user:
      if r.get(f'{m.chat.id}:disableWHISPER:{Dev_Esraa}'):
        return m.reply(f"{k} امر اهمس معطل")
      user_id = m.reply_to_message.from_user.id
      if user_id == m.from_user.id:
        return m.reply(f"{k} مافيك تهمس لنفسك ياغبي")
      else:
        import uuid
        id = str(uuid.uuid4())[:6]
        a = m.reply(
            f"{k} تم تحديد الهمسه لـ {m.reply_to_message.from_user.mention} \n{k} اضغط الزر لكتابة الهمسة\n-",
            reply_markup=InlineKeyboardMarkup(
                [
                  [
                    InlineKeyboardButton(
                      f"اهمس الى {m.reply_to_message.from_user.first_name[:25]} ",
                      url=f"t.me/{c.me.username}?start=hmsa{id}"
                      )
                  ]
                ]
              )
          )
        data = {"from":m.from_user.id, "to": user_id, "chat": m.chat.id,"id": a.id}
        # wsdb.set(str(id), data)
        wsdb.setex(key=id, ttl=3600, value=data)
        return True
   
   if text == "تعطيل التنظيف":
        if not gowner_pls(m.from_user.id, m.chat.id):
            return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
        else:
            if not r.hget(Dev_Esraa+str(m.chat.id), "ena-clean"):
                return m.reply(f'{k} التنظيف معطل من قبل\n{k} بواسطة ↤ {m.from_user.mention}')
            else:
                r.hdel(Dev_Esraa+str(m.chat.id), "ena-clean")
                return m.reply(f'{k} ابشر عطلت التنظيف\n{k} بواسطة ↤ {m.from_user.mention}')
    
   if text == "تفعيل التنظيف":
        if not gowner_pls(m.from_user.id, m.chat.id):
            return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
        else:
            if r.hget(Dev_Esraa+str(m.chat.id), "ena-clean"):
                return m.reply(f'{k} التنظيف مفعل من قبل\n{k} بواسطة ↤ {m.from_user.mention}')
            else:
                r.hset(Dev_Esraa+str(m.chat.id), "ena-clean", 1)
                return m.reply(f'{k} ابشر فعلت التنظيف\n{k} بواسطة ↤ {m.from_user.mention}')
    
   if re.search("^وضع وقت التنظيف [0-9]+$", text):
        if not gowner_pls(m.from_user.id, m.chat.id):
            return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
        else:
            secs = int(text.split()[3])
            if secs > 3600  or secs < 30:
                return m.reply(f"{k} عليك تحديد وقت التنظيف بالثواني من 30 الى 3600 ثانية")
            else:
                r.hset(Dev_Esraa+str(m.chat.id), "clean-secs", secs)
                return m.reply(f"{k} تم تعيين وقت التنظيف ( {secs} ) ثانية")
    
   if text == "وقت التنظيف":
        if not gowner_pls(m.from_user.id, m.chat.id):
            return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
        else:
            secs = r.hget(Dev_Esraa+str(m.chat.id), "clean-secs") or "30"
            return m.reply(f'`{secs}`')
   
   if text == 'طرد' and m.reply_to_message and m.reply_to_message.from_user:
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       try:
        if m.from_user.id == m.reply_to_message.from_user.id:
          return m.reply('شفيك تبي تنزل نفسك')
        get = m.chat.get_member(m.reply_to_message.from_user.id)
        if pre_pls(m.reply_to_message.from_user.id,m.chat.id):
             rank = get_rank(m.reply_to_message.from_user.id,m.chat.id)
             return m.reply(f'{k} هييه مايمديك تطرد {rank} ياورع!')  
        if get.status == ChatMemberStatus.BANNED:
          return m.reply(f'{k} مطرود من قبل\n{k} المستخدم ↤ {m.reply_to_message.from_user.mention}')
        m.chat.ban_member(m.reply_to_message.from_user.id)
        m.reply(f'{k} تم طرده من المجموعه\n{k} المستخدم ↤ {m.reply_to_message.from_user.mention}')
        return m.chat.unban_member(m.reply_to_message.from_user.id)
       except:
        return m.reply(f'{k} العضو مو بالمجموعة')
   
   if text.startswith('رفع الحظر ') or text.startswith('الغاء الحظر ') and len(text.split()) == 3:
     if not '@' in text and not re.findall('[0-9]+', text):
          return
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
        try:
          user = int(text.split()[2])
        except:
          user = text.split()[2].replace('@','')
        try:
          get = m.chat.get_member(user)
          if not get.status == ChatMemberStatus.BANNED:
            return m.reply(f'{k} مو محظور من قبل\n{k} المستخدم ↤ {get.user.mention}')
        except:
          return m.reply(f'{k} مافي عضو بهذا اليوزر')
        m.chat.unban_member(get.user.id)
        return m.reply(f'{k} ابشر الغيت حظره\n{k} المستخدم ↤ {get.user.mention}')
  
   
   if text == 'رفع الحظر' or text == 'الغاء الحظر' and m.reply_to_message and m.reply_to_message.from_user:
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
       try:
        get = m.chat.get_member(m.reply_to_message.from_user.id)
        if not get.status == ChatMemberStatus.BANNED:
          return m.reply(f'{k} مو محظور من قبل\n{k} المستخدم ↤ {m.reply_to_message.from_user.mention}')
        m.chat.unban_member(m.reply_to_message.from_user.id)
        return m.reply(f'{k} ابشر الغيت حظره\n{k} المستخدم ↤ {m.reply_to_message.from_user.mention}')
       except:
        return m.reply(f'{k} العضو مو بالمجموعة')
   
   if text.startswith('رفع القيود ') and len(text.split()) == 3:
     if not '@' in text and not re.findall('[0-9]+', text):
          return
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
        try:
          user = int(text.split()[2])
        except:
          user = text.split()[2].replace('@','')
        co = 0
        text = ''
        try:
          get = m.chat.get_member(user)
          if get.status == ChatMemberStatus.BANNED:
            m.chat.unban_member(get.user.id)
            text += 'حظر\n'
            co += 1
          if get.status == ChatMemberStatus.RESTRICTED:
            c.restrict_chat_member(m.chat.id,get.user.id, ChatPermissions(can_send_messages=True, can_send_media_messages=True,can_send_other_messages=True, can_send_polls=True,can_invite_users=True, can_add_web_page_previews=True,can_change_info=True, can_pin_messages=True))
            text += 'تقييد\n'
            co += 1
          if r.get(f'{get.user.id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{get.user.id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', get.user.id)
            text += 'كتم\n'
            co += 1
          if co > 0:
            return m.reply(f'رفعت القيود التالية:\n{text}')
          else:
            return m.reply(f'{k} ماله قيود من قبل\n{k} المستخدم ↤ {get.user.mention}')
          
        except:
          return m.reply(f'{k} مافي عضو بهذا اليوزر')
        m.chat.unban_member(get.user.id)
        return m.reply(f'{k} ابشر الغيت حظره\n{k} المستخدم ↤ {get.user.mention}')
  
   if text == 'رفع القيود' and m.reply_to_message and m.reply_to_message.from_user:
     if not admin_pls(m.from_user.id, m.chat.id):
       return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
     else:
        try:
          text = ''
          co = 0
          get = m.chat.get_member(m.reply_to_message.from_user.id)
          if get.status == ChatMemberStatus.BANNED:
            m.chat.unban_member(get.user.id)
            text += 'حظر\n'
            co += 1
          if get.status == ChatMemberStatus.RESTRICTED:
            c.restrict_chat_member(m.chat.id,get.user.id, ChatPermissions(can_send_messages=True, can_send_media_messages=True,can_send_other_messages=True, can_send_polls=True,can_invite_users=True, can_add_web_page_previews=True,can_change_info=True, can_pin_messages=True))
            text += 'تقييد\n'
            co += 1
          if r.get(f'{get.user.id}:mute:{m.chat.id}{Dev_Esraa}'):
            r.delete(f'{get.user.id}:mute:{m.chat.id}{Dev_Esraa}')
            r.srem(f'{m.chat.id}:listMUTE:{Dev_Esraa}', get.user.id)
            text += 'كتم\n'
            co += 1
          if co > 0:
            return m.reply(f'رفعت القيود التالية:\n{text}')
          else:
            return m.reply(f'{k} ماله قيود من قبل\n{k} المستخدم ↤ {get.user.mention}')
        except:
          return m.reply(f'{k} العضو مو بالمجموعة')

   
   
   if text == 'كشف البوتات':
     if not mod_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .')
     else:
       co = 0
       text = 'بوتات المجموعة:\n━━━━━━━━━━━━\n'
       cc = 1
       for mm in m.chat.get_members(filter=ChatMembersFilter.BOTS):
          if co == 100: break
          text += f'{cc} - {mm.user.mention}'
          if mm.status == ChatMemberStatus.ADMINISTRATOR: text += "→  مشرف "
          text += "\n"
          cc += 1
          co += 1
       text += ''
       if co == 0:
          return m.reply(f'{k} مافيه بوتات')
       else:
          return m.reply(text)
   
   if text == 'مين ضافني':
     get = m.chat.get_member(m.from_user.id).invited_by
     if not get:
       return m.reply(f'{k} محد ضافك')
     else:
       return m.reply(get.mention)
   
   if text == 'بايو عشوائي':
     return m.reply(f'{k} تحت الصيانة')
   
   if text == 'مسح' and m.reply_to_message:
     if admin_pls(m.from_user.id,m.chat.id):
       m.reply_to_message.delete()
       m.delete()
     else:
       m.delete()
   
   if text.startswith('مسح ') and len(text.split()) == 2 and re.findall('[0-9]+', text):
      count = int(re.findall('[0-9]+', text)[0])
      if not admin_pls(m.from_user.id,m.chat.id):
        return m.delete()
      else:
        if count > 800:
          return m.reply(f'{k} اختار من 1 الى 800')
        else:
          for msg in range(m.id,m.id-count,-1):
            try:
              c.delete_messages(m.chat.id,msg)
            except:
              pass

   

   if text == 'تنزيل مشرف' and m.reply_to_message and m.reply_to_message.from_user:
     if not owner_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
     else:
       try:
         c.promote_chat_member(
         m.chat.id,
         m.reply_to_message.from_user.id, 
         privileges=ChatPrivileges(
           can_manage_chat=False, can_delete_messages=False,
           can_manage_video_chats=False,can_restrict_members=False,
           can_promote_members=False,can_pin_messages=False,
           can_change_info=False, can_invite_users=False
         ))
         return m.reply(f'{k} المستخدم ↤ {m.reply_to_message.from_user.mention}\n{k} نزلته من الاشراف')
       except:
         return m.reply(f'{k} مو انا الي رفعته او ماعندي صلاحيات\n{k} المستخدم ↤ {m.reply_to_message.from_user.mention}')
        
   if text == 'رفع مشرف' and m.reply_to_message and m.reply_to_message.from_user:
     if not owner_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
     else:
        get = m.chat.get_member(c.me.id)
        priv = get.privileges
        if not priv.can_manage_chat or not priv.can_delete_messages or not priv.can_restrict_members or not priv.can_pin_messages or not priv.can_invite_users or not priv.can_change_info or not priv.can_promote_members:
          return m.reply('هات كل الصلاحيات بعدين سولف')
        else:
          r.set(f'{m.from_user.id}:promote:{m.chat.id}', m.reply_to_message.from_user.id,ex=600)
          return m.reply('''
⇜ تمام الحين ارسل صلاحيات المشرف 

* ⇠ لرفع كل الصلاحيات ما عدا رفع المشرفين 
** ⇠ لرفع كل الصلاحيات مع رفع المشرفين 

⇜ يمديك تختار الصلاحيات وتعيين لقب للمشرف في سطر واحد  

مثال: ** الهطف 
༄''',reply_markup=ForceReply (selective=True), parse_mode=ParseMode.HTML)


        
   if r.get(f'{m.from_user.id}:promote:{m.chat.id}') and owner_pls(m.from_user.id,m.chat.id):
     id = int(r.get(f'{m.from_user.id}:promote:{m.chat.id}'))
     if text.startswith('*'):
       r.delete(f'{m.from_user.id}:promote:{m.chat.id}')
       if text.startswith('**'):
         can_promote_members = True
         type = 1
       else:
         can_promote_members = False
         type = 0
       if len(text.split()) > 1:
         title = text.split(None,1)[1][:15:]
       else:
         title = None
       c.promote_chat_member(
         m.chat.id,
         id, 
         privileges=ChatPrivileges(
           can_manage_chat=True, can_delete_messages=True,
           can_manage_video_chats=True,can_restrict_members=True,
           can_promote_members=can_promote_members,
           can_change_info=True, can_invite_users=True,
           can_pin_messages=True
         )
       )
       if title:
         try:
           c.set_administrator_title(m.chat.id,id,title)
         except:
           pass
       get = m.chat.get_member(id)
       if type == 1:
         r.set(f'{m.chat.id}:rankADMIN:{get.user.id}{Dev_Esraa}', 1)
         r.sadd(f'{m.chat.id}:listADMIN:{Dev_Esraa}', get.user.id)
         return m.reply(f'{k} رفعته مشرف بكل صلاحيات\n{k} المستخدم ↤ {get.user.mention}')
       else:
         r.set(f'{m.chat.id}:rankADMIN:{get.user.id}{Dev_Esraa}', 1)
         r.sadd(f'{m.chat.id}:listADMIN:{Dev_Esraa}', get.user.id)
         return m.reply(f'{k} رفعته مشرف بكل الصلاحيات بدون رفع المشرفين\n{k} المستخدم ↤ {get.user.mention}')
   
   
       
   
   if text == 'مسح قائمة التثبيت':
     if not mod_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .')
     else:
        c.unpin_all_chat_messages(m.chat.id)
        return m.reply(f'{k} ابشر مسحت قائمة التثبيت')
   
  
   if text == 'الاوامر' or text.lower() == '/commands' or text.lower() == f'/commands@{botUsername.lower()}':
     if admin_pls(m.from_user.id,m.chat.id):
        channel = r.get(f'{Dev_Esraa}:BotChannel') if r.get(f'{Dev_Esraa}:BotChannel') else 'maxbothere'
        return m.reply(f'{k} اهلين فيك باوامر البوت\n\nللاستفسار - @{channel}',
         reply_markup=InlineKeyboardMarkup (
           [
             [
               InlineKeyboardButton ('م1', callback_data=f'commands1:{m.from_user.id}'),
               InlineKeyboardButton ('م2', callback_data=f'commands2:{m.from_user.id}')
             ],
             [
              InlineKeyboardButton ('م3', callback_data=f'commands3:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('الالعاب', callback_data=f'commands4:{m.from_user.id}'),
              InlineKeyboardButton ('التسليه', callback_data=f'commands5:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('اليوتيوب', callback_data=f'commands6:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('البنك', callback_data=f'commands7:{m.from_user.id}'),
              InlineKeyboardButton ('زواج', callback_data=f'commands8:{m.from_user.id}'),
             ],
           ]
         )
        )
     else:
        return m.reply(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .')
   
   
@Client.on_callback_query(group=1)
def CallbackQueryHandler(c,m):
    channel = r.get(f'{Dev_Esraa}:BotChannel') if r.get(f'{Dev_Esraa}:BotChannel') else 'maxbothere'
    Thread(target=CallbackQueryResponse,args=(c,m,channel)).start()

def CallbackQueryResponse(c,m,channel):
   k = r.get(f'{Dev_Esraa}:botkey')    
   if m.data == f'commands1:{m.from_user.id}':
     m.edit_message_text(f'''
للاستفسار - @{channel}


❨ اوامر الرفع والتنزيل ❩

⌯ رفع ↣ ↢ تنزيل مشرف
⌯ رفع ↣ ↢ تنزيل مالك اساسي
⌯ رفع ↣ ↢ تنزيل مالك
⌯ رفع ↣ ↢ تنزيل مدير
⌯ رفع ↣ ↢ تنزيل ادمن
⌯ رفع ↣ ↢ تنزيل مميز
⌯ تنزيل الكل  ↢ بالرد  ↢ لتنزيل الشخص من جميع رتبه
⌯ تنزيل الكل  ↢ بدون رد  ↢ لتنزيل كل رتب المجموعة

❨ اوامر المسح ❩

⌯ مسح المالكيين
⌯ مسح المدراء
⌯ مسح الادمنيه
⌯ مسح المميزين
⌯ مسح المحظورين
⌯ مسح المكتومين
⌯ مسح قائمة المنع
⌯ مسح رتبه
⌯ مسح الرتب
⌯ مسح الردود
⌯ مسح الاوامر
⌯ مسح + العدد
⌯ مسح بالرد
⌯ مسح الترحيب
⌯ مسح قائمة التثبيت

❨ اوامر الطرد الحظر الكتم ❩

⌯ حظر ↢ ❨ بالرد،بالمعرف،بالايدي ❩
⌯ طرد ↢ ❨ بالرد،بالمعرف،بالايدي ❩
⌯ كتم ↢ ❨ بالرد،بالمعرف،بالايدي ❩
⌯ تقيد ↢ ❨ بالرد،بالمعرف،بالايدي ❩
⌯ الغاء الحظر ↢ ❨ بالرد،بالمعرف،بالايدي ❩
⌯ الغاء الكتم ↢ ❨ بالرد،بالمعرف،بالايدي ❩
⌯ الغاء التقييد ↢ ❨ بالرد،بالمعرف،بالايدي ❩
⌯ رفع القيود ↢ لحذف الكتم,الحظر,التقييد
⌯ منع الكلمة
⌯ منع بالرد على قيف او ستيكر
⌯ الغاء منع الكلمة
⌯ طرد البوتات
⌯ كشف البوتات

❨ اوامر النطق ❩

⌯ انطقي + الكلمة
⌯ وش يقول؟ + بالرد على فويس لترجمه المحتوى

❨ اوامر اخرى ❩

⌯ الرابط
⌯ معلومات الرابط
⌯ انشاء رابط
⌯ بايو
⌯ بايو عشوائي
⌯ ايدي
⌯ الانشاء
⌯ مجموعاتي
⌯ @admin
⌯ نقل ملكية
⌯ صوره
⌯ افتاري
⌯ افتار + باليوزر او الرد
⌯ مين ضافني؟
⌯ شازام، قرآن، سورة + اسم السورة
''',reply_markup=InlineKeyboardMarkup (
           [
             [
               InlineKeyboardButton ('م1 ‣', callback_data='None'),
               InlineKeyboardButton ('م2', callback_data=f'commands2:{m.from_user.id}')
             ],
             [
              InlineKeyboardButton ('م3', callback_data=f'commands3:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('الالعاب', callback_data=f'commands4:{m.from_user.id}'),
              InlineKeyboardButton ('التسليه', callback_data=f'commands5:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('اليوتيوب', callback_data=f'commands6:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('البنك', callback_data=f'commands7:{m.from_user.id}'),
              InlineKeyboardButton ('زواج', callback_data=f'commands8:{m.from_user.id}'),
             ],
           ]))
     return 
   
   if m.data == f'commands2:{m.from_user.id}':
     m.edit_message_text(f'''
للاستفسار - @{channel}


❨ اوامر الوضع ❩

⌯ وضع ترحيب
⌯ وضع قوانين
⌯ تغيير رتبه
⌯ تغيير امر

❨ اوامر رؤية الاعدادات ❩

⌯ المطورين
⌯ المالكيين الاساسيين
⌯ المالكيين 
⌯ الادمنيه
⌯ المدراء
⌯ المشرفين
⌯ المميزين
⌯ القوانين
⌯ قائمه المنع
⌯ المكتومين
⌯ المطور 
⌯ معلوماتي 
⌯ الاعدادت
⌯ المجموعه
⌯ الساعه
⌯ التاريخ
⌯ صلاحياتي
⌯ لقبي
⌯ صلاحياته + بالرد
''',reply_markup=InlineKeyboardMarkup (
           [
             [
               InlineKeyboardButton ('م1', callback_data=f'commands1:{m.from_user.id}'),
               InlineKeyboardButton ('م2 ‣', callback_data='None')
             ],
             [
              InlineKeyboardButton ('م3', callback_data=f'commands3:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('الالعاب', callback_data=f'commands4:{m.from_user.id}'),
              InlineKeyboardButton ('التسليه', callback_data=f'commands5:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('اليوتيوب', callback_data=f'commands6:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('البنك', callback_data=f'commands7:{m.from_user.id}'),
              InlineKeyboardButton ('زواج', callback_data=f'commands8:{m.from_user.id}'),
             ],
           ]))
     return 
   
   if m.data == f'commands3:{m.from_user.id}':
     m.edit_message_text(f'''
للاستفسار - @{channel}


❨ اوامر الردود ❩

⌯ الردود ↢ تشوف كل الردود المضافه
⌯ الردود العشوائيه ↢ تشوف كل الردود العشوائيه المضافه
⌯ اضف رد ↢ عشان تضيف رد
⌯ اضف رد عشوائي ↢ عشان تضيف أكثر من رد
⌯ اضف رد عشوائي ↢ خاص بالاعضاء
⌯ مسح رد ↢ عشان تمسح الرد
⌯ مسح رد عشوائي ↢ عشان تمسح رد عشوائي 
⌯ مسح ردي ↢ عشان تمسح ردك اذا كان بردود الأعضاء
⌯ مسح الردود ↢ تمسح كل الردود
⌯ مسح الردود العشوائيه ↢ عشان تمسح كل الردود العشوائيه 
⌯ الرد + كلمة الرد
-

❨ اوامر القفل والفتح بالمسح ❩

⌯ قفل ↣ ↢ فتح  التعديل  
⌯ قفل ↣ ↢ فتح  الفويسات 
⌯ قفل ↣ ↢ فتح  الفيديو 
⌯ قفل ↣ ↢ فتح  الـصــور 
⌯ قفل ↣ ↢ فتح  الملصقات 
⌯ قفل ↣ ↢ فتح  الدخول 
⌯ قفل ↣ ↢ فتح  الفارسية
⌯ قفل ↣ ↢ فتح  الملفات  
⌯ قفل ↣ ↢ فتح  المتحركات 
⌯ قفل ↣ ↢ فتح  تعديل الميديا
⌯ قفل ↣ ↢ فتح  تعديل الميديا بالتقييد
⌯ قفل ↣ ↢ فتح  الدردشه 
⌯ قفل ↣ ↢ فتح  الروابط 
⌯ قفل ↣ ↢ فتح  الهشتاق 
⌯ قفل ↣ ↢ فتح  البوتات 
⌯ قفل ↣ ↢ فتح  اليوزرات 
⌯ قفل ↣ ↢ فتح  الاشعارات 
⌯ قفل ↣ ↢ فتح  الكلام الكثير
⌯ قفل ↣ ↢ فتح  التكرار 
⌯ قفل ↣ ↢ فتح  التوجيه 
⌯ قفل ↣ ↢ فتح  الانلاين 
⌯ قفل ↣ ↢ فتح  الجهات 
⌯ قفل ↣ ↢ فتح  الــكـــل 
⌯ قفل ↣ ↢ فتح  السب
⌯ قفل ↣ ↢ فتح  الاضافه
⌯ قفل ↣ ↢ فتح  الصوت
⌯ قفل ↣ ↢ فتح  القنوات 
⌯ قفل ↣ ↢ فتح الايراني
⌯ قفل ↣ ↢ فتح الإباحي

❨ اوامر التفعيل والتعطيل ❩

⌯ تفعيل ↣ ↢ تعطيل الترحيب 
⌯ تفعيل ↣ ↢ تعطيل الردود 
⌯ تفعيل ↣ ↢ تعطيل ردود الاعضاء 
⌯ تفعيل ↣ ↢ تعطيل الايدي
⌯ تفعيل ↣ ↢ تعطيل الرابط
⌯ تفعيل ↣ ↢ تعطيل اطردني
⌯ تفعيل ↣ ↢ تعطيل الحماية
⌯ تفعيل ↣ ↢ تعطيل المنشن
⌯ تفعيل ↣ ↢ تعطيل التحقق 
⌯ تفعيل ↣ ↢ تعطيل ردود المطور 
⌯ تفعيل ↣ ↢ تعطيل التحذير 
⌯ تفعيل ↣ ↢ تعطيل البايو 
⌯ تفعيل ↣ ↢ تعطيل انطقي
⌯ تفعيل ↣ ↢ تعطيل شازام
''',reply_markup=InlineKeyboardMarkup (
           [
             [
               InlineKeyboardButton ('م1', callback_data=f'commands1:{m.from_user.id}'),
               InlineKeyboardButton ('م2', callback_data=f'commands2:{m.from_user.id}')
             ],
             [
              InlineKeyboardButton ('م3 ‣', callback_data='None'),
             ],
             [
              InlineKeyboardButton ('الالعاب', callback_data=f'commands4:{m.from_user.id}'),
              InlineKeyboardButton ('التسليه', callback_data=f'commands5:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('اليوتيوب', callback_data=f'commands6:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('البنك', callback_data=f'commands7:{m.from_user.id}'),
              InlineKeyboardButton ('زواج', callback_data=f'commands8:{m.from_user.id}'),
             ],
           ]))
     return 
   
   if m.data == f'commands4:{m.from_user.id}':
     m.edit_message_text('''
☤ تفعيل الالعاب 
☤ تعطيل الالعاب 
    ╼╾
✽ جمل
✽ كلمات
✽ اغاني
✽ دين
✽ عربي
✽ اكمل
✽ صور
✽ كت تويت
✽ مؤقت
✽ اعلام
✽ معاني
✽ تخمين
✽ احكام
✽ ارقام
✽ احسب
✽ خواتم
✽ انقليزي
✽ ترتيب
✽ انمي
✽ تركيب
✽ تفكيك
✽ عواصم
✽ روليت
✽ سيارات
✽ ايموجي
✽ حجره
✽ تشفير
✽ كره قدم
✽ ديمون
╼╾
❖ فلوسي ↼ عشان تشوف فلوسك
❖ بيع فلوسي + العدد ↼ للأستبدال
''',reply_markup=InlineKeyboardMarkup (
           [
             [
               InlineKeyboardButton ('م1', callback_data=f'commands1:{m.from_user.id}'),
               InlineKeyboardButton ('م2', callback_data=f'commands2:{m.from_user.id}')
             ],
             [
              InlineKeyboardButton ('م3', callback_data=f'commands3:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('الالعاب ‣', callback_data='None'),
              InlineKeyboardButton ('التسليه', callback_data=f'commands5:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('اليوتيوب', callback_data=f'commands6:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('البنك', callback_data=f'commands7:{m.from_user.id}'),
              InlineKeyboardButton ('زواج', callback_data=f'commands8:{m.from_user.id}'),
             ],
           ]))
     return 
   
   if m.data == f'commands5:{m.from_user.id}':
     m.edit_message_text(f'''
للاستفسار - @{channel}

🍰 ⌯ رفع ↣ ↢ تنزيل كيكه
🍯 ⌯ رفع ↣ ↢ تنزيل عسل
💩 ⌯ رفع ↣ ↢ تنزيل زق
🦓 ⌯ رفع ↣ ↢ تنزيل حمار
🐄 ⌯ رفع ↣ ↢ تنزيل بقره
🐩 ⌯ رفع ↣ ↢ تنزيل كلب
🐒 ⌯ رفع ↣ ↢ تنزيل قرد
🐐 ⌯ رفع ↣ ↢ تنزيل تيس
🐂 ⌯ رفع ↣ ↢ تنزيل ثور
🏅 ⌯ رفع ↣ ↢ تنزيل باعوص
🐓 ⌯ رفع ↣ ↢ تنزيل دجاجه
🧱 ⌯ رفع ↣ ↢ تنزيل هطف
🔫 ⌯ رفع ↣ ↢ تنزيل صياد
🐏 ⌯ رفع ↣ ↢ تنزيل خاروف
❤️ ⌯ رفع لقلبي ↣ ↢ تنزيل من قلبي

⌯ قائمة الكيك
⌯ قائمة العسل
⌯ قائمة الزق
⌯ قائمة الحمير
⌯ قائمة البقر
⌯ قائمة الكلاب
⌯ قائمة القرود
⌯ قائمة التيس
⌯ قائمة الثور
⌯ قائمة البواعيص
⌯ قائمة الدجاج
⌯ قائمة الهطوف
⌯ قائمة الصيادين
⌯ قائمة الخرفان
''',reply_markup=InlineKeyboardMarkup (
           [
             [
               InlineKeyboardButton ('م1', callback_data=f'commands1:{m.from_user.id}'),
               InlineKeyboardButton ('م2', callback_data=f'commands2:{m.from_user.id}')
             ],
             [
              InlineKeyboardButton ('م3', callback_data=f'commands3:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('الالعاب', callback_data=f'commands4:{m.from_user.id}'),
              InlineKeyboardButton ('التسليه ‣', callback_data='None'),
             ],
             [
              InlineKeyboardButton ('اليوتيوب', callback_data=f'commands6:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('البنك', callback_data=f'commands7:{m.from_user.id}'),
              InlineKeyboardButton ('زواج', callback_data=f'commands8:{m.from_user.id}'),
             ],
           ]))
     return 
   
   if m.data == f'commands6:{m.from_user.id}':
     m.edit_message_text('''
⚘ اليـوتيوب

1222122 
تعطيل اليوتيوب

❋ البـحث عن اغنية ↓

بحث اسم الاغنية

يوت اسم الاغنية
⚘ الساوند كلاود 

تفعيل الساوند 
تعطيل الساوند 

❋ البـحث عن اغنية ↓

رابط الاغنية أو ساوند + اسم الاغنية


⚘ التيك توك

تفعيل التيك 
تعطيل للتيك 

❋ للتحميل من التيك ↓

تيك ورابط المقطع
''',reply_markup=InlineKeyboardMarkup (
           [
             [
               InlineKeyboardButton ('م1', callback_data=f'commands1:{m.from_user.id}'),
               InlineKeyboardButton ('م2', callback_data=f'commands2:{m.from_user.id}')
             ],
             [
              InlineKeyboardButton ('م3', callback_data=f'commands3:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('الالعاب', callback_data=f'commands4:{m.from_user.id}'),
              InlineKeyboardButton ('التسليه', callback_data=f'commands5:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('اليوتيوب ‣', callback_data='None'),
             ],
             [
              InlineKeyboardButton ('البنك', callback_data=f'commands7:{m.from_user.id}'),
              InlineKeyboardButton ('زواج', callback_data=f'commands8:{m.from_user.id}'),
             ],
           ]))
     return 
   
   if m.data == f'commands7:{m.from_user.id}':
     m.edit_message_text('''
✜ اوامر البنك

⌯ انشاء حساب بنكي  ↢ تسوي حساب وتقدر تحول فلوس مع مزايا ثانيه

⌯ مسح حساب بنكي  ↢ تلغي حسابك البنكي

⌯ تحويل ↢ تطلب رقم حساب الشخص وتحول له فلوس

⌯ حسابي  ↢ يطلع لك رقم حسابك عشان تعطيه للشخص اللي بيحول لك

⌯ فلوسي ↢ يعلمك كم فلوسك

⌯ راتب ↢ يعطيك راتبك كل ٥ دقيقة

⌯ بخشيش ↢ يعطيك بخشيش كل ٥ دقايق

⌯ زرف ↢ تزرف فلوس اشخاص كل ٥ دقايق

⌯ كنز ↢ يعطيك كنز كل ١٠ دقايق

⌯ استثمار ↢ تستثمر بالمبلغ اللي تبيه مع نسبة ربح مضمونه من ١٪؜ الى ١٥٪؜ ( او استثمار فلوسي )

⌯ حظ ↢ تلعبها بأي مبلغ ياتدبله ياتخسره انت وحظك ( او حظ فلوسي )

⌯ عجله ↢ تلعب عجله الحظ ولو تشابهو ال ٣ ايموجيات تكسب من ١٠٠ الف لحد ٣٠٠ الف انت وحظك

⌯ توب الفلوس ↢ يطلع توب اكثر ناس معهم فلوس بكل القروبات

⌯ توب الحراميه ↢ يطلع لك اكثر ناس زرفوا
''',reply_markup=InlineKeyboardMarkup (
           [
             [
               InlineKeyboardButton ('م1', callback_data=f'commands1:{m.from_user.id}'),
               InlineKeyboardButton ('م2', callback_data=f'commands2:{m.from_user.id}')
             ],
             [
              InlineKeyboardButton ('م3', callback_data=f'commands3:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('الالعاب', callback_data=f'commands4:{m.from_user.id}'),
              InlineKeyboardButton ('التسليه', callback_data=f'commands5:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('اليوتيوب', callback_data=f'commands6:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('البنك ‣', callback_data='None'),
              InlineKeyboardButton ('زواج', callback_data=f'commands8:{m.from_user.id}'),
             ],
           ]))
     return 
   
   if m.data == f'commands8:{m.from_user.id}':
     m.edit_message_text('''
✜ اوامر الزواج

⌯ زواج  ↢ تكتبه بالرد على رسالة شخص مع المهر ويزوجك

⌯ زواجي  ↢ يطلع وثيقة زواجك اذا متزوج

⌯ طلاق ↢ يطلقك اذا متزوج

⌯ خلع  ↢ يخلع زوجك ويرجع له المهر

⌯ زواجات ↢ يطلع اغلى الزواجات بالقروب
''',reply_markup=InlineKeyboardMarkup (
           [
             [
               InlineKeyboardButton ('م1', callback_data=f'commands1:{m.from_user.id}'),
               InlineKeyboardButton ('م2', callback_data=f'commands2:{m.from_user.id}')
             ],
             [
              InlineKeyboardButton ('م3', callback_data=f'commands3:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('الالعاب', callback_data=f'commands4:{m.from_user.id}'),
              InlineKeyboardButton ('التسليه', callback_data=f'commands5:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('اليوتيوب', callback_data=f'commands6:{m.from_user.id}'),
             ],
             [
              InlineKeyboardButton ('البنك', callback_data=f'commands7:{m.from_user.id}'),
              InlineKeyboardButton ('زواج ‣', callback_data='None'),
             ],
           ]))
     return 

   if m.data == 'delAdminMSG':
      if str(m.from_user.id) in m.message.text.html:
        return m.message.delete()
   
   if m.data == f'yes:{m.from_user.id}':
      try:
        c.restrict_chat_member(m.message.chat.id,
        m.from_user.id, ChatPermissions(
        can_send_messages=True, can_send_media_messages=True,
        can_send_other_messages=True, can_send_polls=True,
        can_invite_users=True, can_add_web_page_previews=True,
        can_change_info=True, can_pin_messages=True))
      except:
        return False
      m.edit_message_text(f'''
{k} تم التحقق منك وطلعت مو زومبي
{k} الحين تقدر تسولف بالقروب

''',reply_markup=InlineKeyboardMarkup ([[InlineKeyboardButton ('🧚‍♀️',url=f't.me/{channel}')]]))
   
   if m.data == f'no:{m.from_user.id}':
      return m.edit_message_text(f'''
{k} للأسف طلعت زومبي 🧟‍♀️
{k} مالك غير تنطر حد من المشرفين يجي يتوسطلك

''', reply_markup=InlineKeyboardMarkup ([
   [
     InlineKeyboardButton ('رفع التقييد والسماح',callback_data=f'yesVER:{m.from_user.id}')
   ],
   [
     InlineKeyboardButton ('طرد',callback_data=f'noVER:{m.from_user.id}')
   ]
]))
   
   if m.data.startswith('yesVER'):
     user_id = int(m.data.split(':')[1])
     if not admin_pls(m.from_user.id,m.message.chat.id):
       return m.answer(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .', show_alert=True)
     else:
        m.edit_message_text(f'{k} توسطلك واحد من الادمن ورفعت عنك القيود')
        try:
          c.restrict_chat_member(m.message.chat.id,user_id, ChatPermissions(can_send_messages=True, can_send_media_messages=True,can_send_other_messages=True, can_send_polls=True,can_invite_users=True, can_add_web_page_previews=True,can_change_info=True, can_pin_messages=True))
        except:
          return False
   
   
   if m.data.startswith('noVER'):
     user_id = int(m.data.split(':')[1])
     if not admin_pls(m.from_user.id,m.message.chat.id):
       return m.answer(f'{k} عذراً الامر يخص ↤〖 الادمن 〗فقط .', show_alert=True)
     else:
        m.edit_message_text(f'{k} انقلع برا القروب يلا')
        try:
          m.message.chat.ban_member(user_id)
          m.message.chat.unban_member(user_id)
        except:
          pass
   
   
   if m.data == 'yes:del:bank':
     if not devp_pls(m.from_user.id,m.message.chat.id):
       return m.answer('تعجبني ثقتك')
     else:
       m.edit_message_text('ابشر صفرت البنك')
       keys = r.keys('*:Floos')
       for a in keys:
         r.delete(a)
       for a in r.keys('*:BankWait'):
         r.delete(a)
       for a in r.keys('*:zwag'):
         r.delete(a)
       for a in r.keys('*:MARRYMONEY'):
         r.delete(a)
       for a in r.keys('*:MARRYTEXT'):
         r.delete(a)
       for a in r.keys('*:marriedMan'):
         r.delete(a)
       for a in r.keys('*:marriedWomen'):
         r.delete(a)
       for a in r.keys('*:BankWaitB5'):
         r.delete(a)
       for a in r.keys('*:BankWaitZRF'):
         r.delete(a)
       for a in r.keys('*:BankWaitEST'):
         r.delete(a)
       for a in r.keys('*:BankWaitHZ'):
         r.delete(a)
       for a in r.keys('*:BankWait3JL'):
         r.delete(a)
       for a in r.keys('*:Zrf'):
         r.delete(a)
       r.delete("BankTop")
       r.delete("BankTopZRF")
       r.delete("zwag")
       r.delete("marriedWomen")
       r.delete("marriedMan")
       r.delete("floos")
       return True
   
   if m.data == 'no:del:bank':
     if not devp_pls(m.from_user.id,m.message.chat.id):
       return m.answer('تعجبني ثقتك')
     else:
       m.message.delete()
   
   if m.data == f'topfloos:{m.from_user.id}':
     if not r.smembers('BankList'):
       return m.answer(f'{k} مافيه حسابات بالبنك',show_alert=True)
     else:
       rep=InlineKeyboardMarkup (
       [
       [
         InlineKeyboardButton ('‣ 💸', callback_data='None'),
         InlineKeyboardButton ('توب الحرامية 💰', callback_data=f'topzrf:{m.from_user.id}'),
       ],
       [
         InlineKeyboardButton("توب المتفاعلين 💎", callback_data=f"topup:{m.from_user.id}"),
         InlineKeyboardButton ('توب القروبات 🎖️', callback_data=f'topgrp:{m.from_user.id}'), 
       ],
       [
        InlineKeyboardButton ('🧚‍♀️',url=f't.me/{channel}')
       ]
       ])
       if r.get('BankTop'):
          text = r.get('BankTop')
          if not r.get(f'{m.from_user.id}:Floos'):
            floos = 0
          else:
            floos = int(r.get(f'{m.from_user.id}:Floos'))
          get = r.ttl('BankTop')
          wait = time.strftime('%M:%S', time.gmtime(get))
          text += '\n━━━━━━━━━'
          text += f'\n# You ) {floos:,} 💸 l {m.from_user.first_name}'
          text += f'\n\n[قوانين التُوب](https://t.me/{botUsername}?start=rules)'
          text += f'\n\nالقائمة تتحدث بعد {wait} دقيقة'
          return m.edit_message_text(text, disable_web_page_preview=True,reply_markup=rep)
       else:
          users = []
          ccc = 0
          for user in r.smembers('BankList'):
            ccc += 1
            id = int(user)
            if r.get(f'{id}:bankName'):
              name = r.get(f'{id}:bankName')[:10]
            else:
              try:
                name = c.get_chat(id).first_name
                r.set(f'{id}:bankName',name)
              except:
                name = 'INVALID_NAME'
                r.set(f'{id}:bankName',name)
            if not r.get(f'{id}:Floos'):
              floos = 0
            else:
              floos = int(r.get(f'{id}:Floos'))
            users.append({'name':name, 'money':floos})
          top = get_top(users)
          text = 'توب 20 اغنى اشخاص:\n━━━━━━━━━\n'
          count = 0
          for user in top:
            count += 1
            if count == 21:
              break 
            emoji = get_emoji_bank(count)
            floos = user['money']
            name = user ['name']
            text += f'**{emoji}{floos:,}** 💸 l {name.replace("*","").replace("`","").replace("|","").replace("#","").replace("<","").replace(">","").replace("_","")}\n'
          r.set('BankTop',text,ex=300)
          if not r.get(f'{m.from_user.id}:Floos'):
            floos_from_user = 0
          else:
            floos_from_user = int(r.get(f'{m.from_user.id}:Floos'))
          text += '\n━━━━━━━━━'
          text += f'\n# You ) {floos_from_user:,} 💸 l {m.from_user.first_name}'
          text += f'\n\n[قوانين التُوب](https://t.me/{botUsername}?start=rules)'
          get = r.ttl('BankTop')
          wait = time.strftime('%M:%S', time.gmtime(get))
          text += f'\n\nالقائمة تتحدث بعد {wait} دقيقة'
          m.edit_message_text(text,disable_web_page_preview=True,reply_markup=rep)
   
   if m.data == f'topzrf:{m.from_user.id}':
     if not r.smembers('BankList'):
       return m.answer(f'{k} مافيه حسابات بالبنك',show_alert=True)
     else:
       rep=InlineKeyboardMarkup (
       [
       [
         InlineKeyboardButton ('توب الفلوس 💸', callback_data=f'topfloos:{m.from_user.id}'),
         InlineKeyboardButton ('‣ 💰', callback_data='None'),
       ],
       [
         InlineKeyboardButton("توب المتفاعلين 💎", callback_data=f"topup:{m.from_user.id}"), 
         InlineKeyboardButton ('توب القروبات 🎖️', callback_data=f'topgrp:{m.from_user.id}'), 
       ],
       [
        InlineKeyboardButton ('🧚‍♀️',url=f't.me/{channel}')
       ]
       ])
       if r.get('BankTopZRF'):
          text = r.get('BankTopZRF')
          if not r.get(f'{m.from_user.id}:Zrf'):
            zrf = 0
          else:
            zrf = int(r.get(f'{m.from_user.id}:Zrf'))
          get = r.ttl('BankTopZRF')
          wait = time.strftime('%M:%S', time.gmtime(get))
          text += '\n━━━━━━━━━'
          text += f'\n# You ) {zrf:,} 💰 l {m.from_user.first_name}'
          text += f'\n\n[قوانين التُوب](https://t.me/{botUsername}?start=rules)'
          text += f'\n\nالقائمة تتحدث بعد {wait} دقيقة'
          return m.edit_message_text(text, disable_web_page_preview=True,reply_markup=rep)
       else:
          users = []
          ccc = 0
          for user in r.smembers('BankList'):
            ccc += 1
            id = int(user)
            if r.get(f'{id}:bankName'):
              name = r.get(f'{id}:bankName')[:10]
            else:
              try:
                name = c.get_chat(id).first_name
                r.set(f'{id}:bankName',name)
              except:
                name = 'INVALID_NAME'
                r.set(f'{id}:bankName',name)
            if not r.get(f'{id}:Zrf'):
              pass
            else:
              zrf = int(r.get(f'{id}:Zrf'))
              users.append({'name':name, 'money':zrf})
          top = get_top(users)
          text = 'توب 20 اكثر الحراميه زرفًا:\n\n'
          count = 0
          for user in top:
            count += 1
            if count == 21:
              break 
            emoji = get_emoji_bank(count)
            floos = user['money']
            name = user ['name']
            text += f'**{emoji}{floos}** 💰 l {name.replace("*","").replace("`","").replace("|","").replace("#","").replace("<","").replace(">","").replace("_","")}\n'
          r.set('BankTopZRF',text,ex=300)
          if not r.get(f'{m.from_user.id}:Zrf'):
            floos_from_user = 0
          else:
            floos_from_user = int(r.get(f'{m.from_user.id}:Zrf'))
          text += '\n━━━━━━━━━'
          text += f'\n# You ) {floos_from_user} 💰 l {m.from_user.first_name}'
          text += f'\n\n[قوانين التُوب](https://t.me/{botUsername}?start=rules)'
          get = r.ttl('BankTopZRF')
          wait = time.strftime('%M:%S', time.gmtime(get))
          text += f'\n\nالقائمة تتحدث بعد {wait} دقيقة'
          m.edit_message_text(text,disable_web_page_preview=True,reply_markup=rep)
  
   ''' 
   if m.data == f'toplast:{m.from_user.id}':
     if not r.get(f'BankTopLast') and not r.get(f'BankTopLastZrf'):
       return m.answer(f'{k} مافي توب اسبوع الي فات',show_alert=True)
     else:
       text = 'توب أوائل الأسبوع الي راح:\n'
       text += r.get(f'BankTopLast')
       text += '\n\nتوب حرامية الاسبوع اللي راح:\n'
       text += r.get(f'BankTopLastZrf')
       text += '\n༄'
       rep = InlineKeyboardMarkup (
         [[InlineKeyboardButton ('🧚‍♀️', url=f't.me/{channel}')]]
       )
       m.edit_message_text(text, disable_web_page_preview=True,reply_markup=rep)
   '''
   
   if m.data == f'topup:{m.from_user.id}':
        rep=InlineKeyboardMarkup (
       [
       [
         InlineKeyboardButton ('توب الفلوس 💸', callback_data=f'topfloos:{m.from_user.id}'),
         InlineKeyboardButton ('توب الزرف 💰', callback_data=f'topzrf:{m.from_user.id}'),
       ],
       [
         InlineKeyboardButton("‣ 💎", callback_data="None"), 
         InlineKeyboardButton ('توب القروبات 🎖️', callback_data=f'topgrp:{m.from_user.id}'), 
       ],
       [
        InlineKeyboardButton ('🧚‍♀️',url=f't.me/{channel}')
       ]
       ])
        users = r.keys(f"{Dev_Esraa}{m.message.chat.id}:TotalMsgs:*")
        # print(users)
        jj = []
        for user in users:
                  try:
                    id = int(user.split("TotalMsgs:")[1])
                    # print(id)
                    msgs = r.get(user)
                    name = r.get(f"{id}:bankName") or str(id)
                    jj.append({"name": name, "id": id, "msgs": int(msgs)})
                  except:
                    pass
        top = get_top(jj)
        text = "- توب اككثر 20 متفاعل :\n\n"
        count = 1
        for i in top:
            if count == 21: break
            emoji = get_emoji_bank(count)
            text += f"{emoji}{i['msgs']:,} l [{i['name']}](tg://user?id={i['id']})\n"
            count +=1
        m.edit_message_text(text,disable_web_page_preview=True,reply_markup=rep)

   if m.data == f'topgrp:{m.from_user.id}':
        rep=InlineKeyboardMarkup (
       [
       [
         InlineKeyboardButton ('توب الفلوس 💸', callback_data=f'topfloos:{m.from_user.id}'),
         InlineKeyboardButton ('توب الزرف 💰', callback_data=f'topzrf:{m.from_user.id}'),
       ],
       [
       InlineKeyboardButton("توب المتفاعلين 💎", callback_data=f"topup:{m.from_user.id}"),
         InlineKeyboardButton("‣ 🎖️", callback_data="None"),
       ],
       [
        InlineKeyboardButton ('🧚‍♀️',url=f't.me/{channel}')
       ]
       ])
        groups = r.keys(f"{Dev_Esraa}:TotalGroupMsgs:*")
        result = []

        for group in groups:
            try:
                chat_id = int(group.split("TotalGroupMsgs:")[1])
                msgs = r.get(group)
                group_title = c.get_chat(chat_id).title
                result.append({"group_title": group_title, "chat_id": chat_id, "msgs": int(msgs)})
            except:
                pass

        top_groups = get_top(result)
        response_text = "- توب اكثر 20 قروب متفاعل:\n━━━━━━━━━\n"
        count = 1

        for group in top_groups:
            if count == 21:
                break
            emoji = get_emoji_bank(count)
            response_text += f"{emoji}{group['msgs']:,} l {group['group_title']}\n"
            count += 1
        m.edit_message_text(response_text,disable_web_page_preview=True,reply_markup=rep)


   name = r.get(f'{Dev_Esraa}:BotName') if r.get(f'{Dev_Esraa}:BotName') else 'ماكس'
   if m.data == f'RPS:rock++{m.from_user.id}':
     RPS = ['paper','scissors','rock']
     kk = random.choice(RPS)
     if kk == 'scissors':
        if r.get(f'{m.from_user.id}:Floos'):
           get = int(r.get(f'{m.from_user.id}:Floos'))
           r.set(f'{m.from_user.id}:Floos',get+1)
        else:
           r.set(f'{m.from_user.id}:Floos',1)
        rep = InlineKeyboardMarkup (
             [[InlineKeyboardButton ('🧚‍♀️', url=f't.me/{channel}')]])
        m.edit_message_text(f'''
أنت: 🪨
أنا: ✂️

النتيجة: ⁪⁬⁪⁬ 🏆 {m.from_user.first_name}
''',
        disable_web_page_preview=True,reply_markup=rep)
     
     if kk == 'paper':
        rep = InlineKeyboardMarkup (
             [[InlineKeyboardButton ('🧚‍♀️', url=f't.me/{channel}')]])
        m.edit_message_text(f'''
أنت: 🪨
أنا: 📃

النتيجة: ⁪⁬⁪⁬ 🏆️ {name.replace("*","").replace("`","").replace("|","").replace("#","").replace("<","").replace(">","").replace("_","")}
''',
        disable_web_page_preview=True,reply_markup=rep)
     if kk == 'rock':
        rep = InlineKeyboardMarkup (
             [[InlineKeyboardButton ('🧚‍♀️', url=f't.me/{channel}')]])
        m.edit_message_text(f'''
أنت: 🪨
أنا: 🪨

النتيجة: ⁪⁬⁪⁬ ⚖️ {name.replace("*","").replace("`","").replace("|","").replace("#","").replace("<","").replace(">","").replace("_","")}
''',
        disable_web_page_preview=True,reply_markup=rep)
    
   
   if m.data == f"gowner+{m.from_user.id}":
     if not gowner_pls(m.from_user.id, m.message.chat.id):
       m.asnwer("هذا الامر للمالك الاساسي و فوق بس", show_alert=True)
       return m.message.delete()
     else:
       command=m.message.reply_to_message.text.split(None,2)[2]
       r.hset(Dev_Esraa+f"locks-{m.message.chat.id}", command, 0)
       return m.edit_message_text(f"- تم تعيين الامر ( {command} ) للمالك الاساسي وفوق فقط")
     
   if m.data == f"owner+{m.from_user.id}":
     if not gowner_pls(m.from_user.id, m.message.chat.id):
       m.asnwer("هذا الامر للمالك الاساسي و فوق بس", show_alert=True)
       return m.message.delete()
     else:
       command=m.message.reply_to_message.text.split(None,2)[2]
       r.hset(Dev_Esraa+f"locks-{m.message.chat.id}", command, 1)
       return m.edit_message_text(f"- تم تعيين الامر ( {command} ) للمالك وفوق فقط")
   
   if m.data == f"mod+{m.from_user.id}":
     if not gowner_pls(m.from_user.id, m.message.chat.id):
       m.asnwer("هذا الامر للمالك الاساسي و فوق بس", show_alert=True)
       return m.message.delete()
     else:
       command=m.message.reply_to_message.text.split(None,2)[2]
       r.hset(Dev_Esraa+f"locks-{m.message.chat.id}", command, 2)
       return m.edit_message_text(f"- تم تعيين الامر ( {command} ) للمدير وفوق فقط")
     
   
   if m.data == f"admin+{m.from_user.id}":
     if not gowner_pls(m.from_user.id, m.message.chat.id):
       m.asnwer("هذا الامر للمالك الاساسي و فوق بس", show_alert=True)
       return m.message.delete()
     else:
       command=m.message.reply_to_message.text.split(None,2)[2]
       r.hset(Dev_Esraa+f"locks-{m.message.chat.id}", command, 3)
       return m.edit_message_text(f"- تم تعيين الامر ( {command} ) للادمن وفوق فقط")
   
   if m.data == f"pre+{m.from_user.id}":
     if not gowner_pls(m.from_user.id, m.message.chat.id):
       m.asnwer("هذا الامر للمالك الاساسي و فوق بس", show_alert=True)
       return m.message.delete()
     else:
       command=m.message.reply_to_message.text.split(None,2)[2]
       r.hset(Dev_Esraa+f"locks-{m.message.chat.id}", command, 4)
       return m.edit_message_text(f"- تم تعيين الامر ( {command} ) للمميز وفوق فقط")
   
   if m.data == f'RPS:paper++{m.from_user.id}':
     RPS = ['paper','scissors','rock']
     kk = random.choice(RPS)
     if kk == 'rock':
        if r.get(f'{m.from_user.id}:Floos'):
           get = int(r.get(f'{m.from_user.id}:Floos'))
           r.set(f'{m.from_user.id}:Floos',get+1)
        else:
           r.set(f'{m.from_user.id}:Floos',1)
        rep = InlineKeyboardMarkup (
             [[InlineKeyboardButton ('🧚‍♀️', url=f't.me/{channel}')]])
        m.edit_message_text(f'''
أنت: 📃
أنا: 🪨

النتيجة: ⁪⁬⁪⁬ 🏆 {m.from_user.first_name}
''',
        disable_web_page_preview=True,reply_markup=rep)
     
     if kk == 'scissors':
        rep = InlineKeyboardMarkup (
             [[InlineKeyboardButton ('🧚‍♀️', url=f't.me/{channel}')]])
        m.edit_message_text(f'''
أنت: 📃
أنا: ✂️

النتيجة: ⁪⁬⁪⁬ 🏆️ {name.replace("*","").replace("`","").replace("|","").replace("#","").replace("<","").replace(">","").replace("_","")}
''',
        disable_web_page_preview=True,reply_markup=rep)
     if kk == 'paper':
        rep = InlineKeyboardMarkup (
             [[InlineKeyboardButton ('🧚‍♀️', url=f't.me/{channel}')]])
        m.edit_message_text(f'''
أنت: 📃
أنا: 📃

النتيجة: ⁪⁬⁪⁬ ⚖️ {name.replace("*","").replace("`","").replace("|","").replace("#","").replace("<","").replace(">","").replace("_","")}
''',
        disable_web_page_preview=True,reply_markup=rep)
   
   if m.data == f'RPS:scissors++{m.from_user.id}':
     RPS = ['paper','scissors','rock']
     kk = random.choice(RPS)
     if kk == 'paper':
        if r.get(f'{m.from_user.id}:Floos'):
           get = int(r.get(f'{m.from_user.id}:Floos'))
           r.set(f'{m.from_user.id}:Floos',get+1)
        else:
           r.set(f'{m.from_user.id}:Floos',1)
        rep = InlineKeyboardMarkup (
             [[InlineKeyboardButton ('🧚‍♀️', url=f't.me/{channel}')]])
        m.edit_message_text(f'''
أنت: ✂️
أنا: 📃

النتيجة: ⁪⁬⁪⁬ 🏆 {m.from_user.first_name}
''',
        disable_web_page_preview=True,reply_markup=rep)
     
     if kk == 'rock':
        rep = InlineKeyboardMarkup (
             [[InlineKeyboardButton ('🧚‍♀️', url=f't.me/{channel}')]])
        m.edit_message_text(f'''
أنت: ✂️
أنا: 🪨

النتيجة: ⁪⁬⁪⁬ 🏆️ {name.replace("*","").replace("`","").replace("|","").replace("#","").replace("<","").replace(">","").replace("_","")}
''',
        disable_web_page_preview=True,reply_markup=rep)
     if kk == 'scissors':
        rep = InlineKeyboardMarkup (
             [[InlineKeyboardButton ('🧚‍♀️', url=f't.me/{channel}')]])
        m.edit_message_text(f'''
أنت: ✂️
أنا: ✂️

النتيجة: ⁪⁬⁪⁬ ⚖️ {name.replace("*","").replace("`","").replace("|","").replace("#","").replace("<","").replace(">","").replace("_","")}
''',
        disable_web_page_preview=True,reply_markup=rep)