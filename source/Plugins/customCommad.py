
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

@Client.on_message(filters.text & filters.group, group=999)
def customCummandHandler(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')
    Thread(target=addcommand,args=(c,m,k)).start()
   
   
def addcommand(c,m,k):
   if not r.get(f'{m.chat.id}:enable:{Dev_Esraa}'):  return
   if r.get(f'{m.from_user.id}:mute:{m.chat.id}{Dev_Esraa}'):  return 
   if r.get(f'{m.from_user.id}:mute:{Dev_Esraa}'):  return  
   if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and not admin_pls(m.from_user.id,m.chat.id):  return
   text = m.text
   name = r.get(f'{Dev_Esraa}:BotName') if r.get(f'{Dev_Esraa}:BotName') else 'ماكس'
   text = strip_botname(text, name)
   if r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}'):
       text = r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={text}')
   if r.get(f'Custom:{Dev_Esraa}&text={text}'):
       text = r.get(f'Custom:{Dev_Esraa}&text={text}')
   if isLockCommand(m.from_user.id, m.chat.id, text): return
   if r.get(f'{m.chat.id}:addCustom:{m.from_user.id}{Dev_Esraa}') and text == 'الغاء':
     r.delete(f'{m.chat.id}:addCustom:{m.from_user.id}{Dev_Esraa}')
     return m.reply(quote=True,text=f'{k} من عيوني لغيت اضافة امر ')
   
   if r.get(f'{m.chat.id}:addCustom2:{m.from_user.id}{Dev_Esraa}') and text == 'الغاء':
     r.delete(f'{m.chat.id}:addCustom2:{m.from_user.id}{Dev_Esraa}')
     return m.reply(quote=True,text=f'{k} من عيوني لغيت اضافة امر ')

   if text == 'الاوامر المضافه' or text == 'الاوامر المضافة':
      if not owner_pls(m.from_user.id, m.chat.id):
          return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
      else:
          if not r.smembers(f'{m.chat.id}:listCustom:{m.chat.id}{Dev_Esraa}'):
            return m.reply(quote=True,text=f'{k} مافيه اوامر مضافه')
          else:
              text = 'الاوامر المضافة:\n'
              count = 0
              for cmnd in r.smembers(f'{m.chat.id}:listCustom:{m.chat.id}{Dev_Esraa}'):
                 count += 1
                 command = cmnd
                 cc = r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={command}')
                 old_c = cc
                 text += f'{count}) {command} ~ ( {old_c} )\n'
              text += ''
              return m.reply(quote=True,text=text)
   
   if text == 'اضف امر' or text == 'تغيير امر':
     if not r.get(f'{m.chat.id}:addCustom:{m.from_user.id}{Dev_Esraa}'):
       if not owner_pls(m.from_user.id, m.chat.id):
          return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 المالك 〗فقط .')
       else:
          r.set(f'{m.chat.id}:addCustom:{m.from_user.id}{Dev_Esraa}',1)
          m.reply(quote=True,text=f'{k} تمام عيني ، ارسل الامر القديم عشان اغيره')
          return

   if r.get(f'{m.chat.id}:addCustom:{m.from_user.id}{Dev_Esraa}') and admin_pls(m.from_user.id, m.chat.id) and len(m.text) < 50:
      r.delete(f'{m.chat.id}:addCustom:{m.from_user.id}{Dev_Esraa}')
      r.set(f'{m.chat.id}:addCustom2:{m.from_user.id}{Dev_Esraa}', m.text)
      m.reply(quote=True,text=f'{k} حلو عشان تغيير امر ( {m.text} )\n{k} ارسل الامر الجديد الحين')
      return
   
   if r.get(f'{m.chat.id}:addCustom2:{m.from_user.id}{Dev_Esraa}') and admin_pls(m.from_user.id, m.chat.id) and len(m.text) < 50:
      command_o = r.get(f'{m.chat.id}:addCustom2:{m.from_user.id}{Dev_Esraa}')
      command_n = m.text
      r.delete(f'{m.chat.id}:addCustom2:{m.from_user.id}{Dev_Esraa}')
      r.set(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={command_n}', command_o)
      r.sadd(f'{m.chat.id}:listCustom:{m.chat.id}{Dev_Esraa}', command_n)
      m.reply(quote=True,text=f'{k} غيرت الامر القديم {command_o}\n{k} الى الامر الجديد ( {command_n} )')
      return 


@Client.on_message(filters.text & filters.group, group=1000)
def delCustomCommandHandler(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')
    Thread(target=delcommand,args=(c,m,k)).start()
   
   
def delcommand(c,m,k):
   if not r.get(f'{m.chat.id}:enable:{Dev_Esraa}'):  return
   if r.get(f'{m.from_user.id}:mute:{m.chat.id}{Dev_Esraa}'):  return 
   if r.get(f'{m.from_user.id}:mute:{Dev_Esraa}'):  return 
   if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and not admin_pls(m.from_user.id,m.chat.id):  return
   if r.get(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}'):  return
   text = m.text
   if r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={m.text}'):
       text = r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={m.text}')
   
   if r.get(f'Custom:{Dev_Esraa}&text={m.text}'):
       text = r.get(f'Custom:{Dev_Esraa}&text={m.text}')
   
   if isLockCommand(m.from_user.id, m.chat.id, text): return
   if r.get(f'{m.chat.id}:delCustom:{m.from_user.id}{Dev_Esraa}') and text == 'الغاء':
     r.delete(f'{m.chat.id}:delCustom:{m.from_user.id}{Dev_Esraa}')
     return m.reply(quote=True,text=f'{k} من عيوني لغيت مسح امر ')

   if text == 'مسح الاوامر' or text == 'مسح الاوامر المضافة':
     if not mod_pls(m.from_user.id, m.chat.id):
       return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .') 
     else:
       if not r.smembers(f'{m.chat.id}:listCustom:{m.chat.id}{Dev_Esraa}'):
         return m.reply(quote=True,text=f'{k} مافيه اوامر مضافه')
       else:
         count = 0
         for cmnd in r.smembers(f'{m.chat.id}:listCustom:{m.chat.id}{Dev_Esraa}'):
           command = cmnd
           r.delete(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={command}')
           r.srem(f'{m.chat.id}:listCustom:{m.chat.id}{Dev_Esraa}', command)
           count += 1
         text = f'{k} ابشر مسحت {count} أمر \n{k} بواسطة ↤ {m.from_user.mention}'
         return m.reply(quote=True,text=text)
       
   
   if text == 'مسح امر':
     if not r.get(f'{m.chat.id}:delCustom:{m.from_user.id}{Dev_Esraa}'):
       if not mod_pls(m.from_user.id, m.chat.id):
          return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 المدير 〗فقط .')
       else:
          r.set(f'{m.chat.id}:delCustom:{m.from_user.id}{Dev_Esraa}',1)
          m.reply(quote=True,text=f'{k} ارسل الامر الحين')
          return
      

   if r.get(f'{m.chat.id}:delCustom:{m.from_user.id}{Dev_Esraa}') and admin_pls(m.from_user.id, m.chat.id) and len(m.text) < 50:
      r.delete(f'{m.chat.id}:delCustom:{m.from_user.id}{Dev_Esraa}')
      if not r.get(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={m.text}'):
         return m.reply(quote=True,text=f'{k} هذا الأمر مو مضاف')
      r.srem(f'{m.chat.id}:listCustom:{m.chat.id}{Dev_Esraa}', m.text)
      r.delete(f'{m.chat.id}:Custom:{m.chat.id}{Dev_Esraa}&text={m.text}')
      m.reply(quote=True,text=f'{k} ابشر مسحت الأمر\n{k} بواسطة ↤ {m.from_user.mention}')
      return
   
   
      
      
############ global CustomCommand



@Client.on_message(filters.text, group=1001)
def customCummandGlobalHandler(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')
    Thread(target=addcommandg,args=(c,m,k)).start()
   
   
def addcommandg(c,m,k):
   if r.get(f'{m.from_user.id}:mute:{m.chat.id}{Dev_Esraa}'):  return 
   if r.get(f'{m.from_user.id}:mute:{Dev_Esraa}'):  return 
   if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and not admin_pls(m.from_user.id,m.chat.id):  return
   text = m.text
   if r.get(f'Custom:{Dev_Esraa}&text={m.text}'):
       text = r.get(f'Custom:{Dev_Esraa}&text={m.text}')
   
   if r.get(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}') and text == 'الغاء':
     r.delete(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}')
     return m.reply(quote=True,text=f'{k} من عيوني لغيت اضف امر عام')
   
   if r.get(f'{m.chat.id}:addCustom2G:{m.from_user.id}{Dev_Esraa}') and text == 'الغاء':
     r.delete(f'{m.chat.id}:addCustom2G:{m.from_user.id}{Dev_Esraa}')
     return m.reply(quote=True,text=f'{k} من عيوني لغيت اضف امر عام')

   if text == 'الاوامر العامه' or text == 'الاوامر المضافه العامه' and not m.chat.type == ChatType.PRIVATE:
      if not dev_pls(m.from_user.id, m.chat.id):
          return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 Dev²🎖 〗فقط .')
      else:
          if not r.smembers(f'listCustom:{Dev_Esraa}'):
            return m.reply(quote=True,text=f'{k} مافيه اوامر عامه مضافه')
          else:
              text = 'الاوامر العامه:\n'
              count = 0
              for cmnd in r.smembers(f'listCustom:{Dev_Esraa}'):
                 count += 1
                 command = cmnd
                 cc = r.get(f'Custom:{Dev_Esraa}&text={command}')
                 old_c = cc
                 text += f'{count}) {command} ~ ( {old_c} )\n'
              text += ''
              return m.reply(quote=True,text=text)
   
   if text == 'اضف امر عام' or text == 'تغيير امر عام':
     if not r.get(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}'):
       if not dev_pls(m.from_user.id, m.chat.id):
          return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 Dev²🎖 〗فقط .')
       else:
          r.set(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}',1)
          m.reply(quote=True,text=f'{k} تمام عيني ، ارسل الامر القديم عشان اغيره')
          return

   if r.get(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}') and dev_pls(m.from_user.id, m.chat.id) and len(m.text) < 50:
      r.delete(f'{m.chat.id}addCustomG:{m.from_user.id}{Dev_Esraa}')
      r.set(f'{m.chat.id}:addCustom2G:{m.from_user.id}{Dev_Esraa}', m.text)
      m.reply(quote=True,text=f'{k} حلو عشان تغيير امر ( {m.text} )\n{k} ارسل الامر الجديد الحين')
      return
   
   if r.get(f'{m.chat.id}:addCustom2G:{m.from_user.id}{Dev_Esraa}') and dev_pls(m.from_user.id, m.chat.id) and len(m.text) < 50:
      command_o = r.get(f'{m.chat.id}:addCustom2G:{m.from_user.id}{Dev_Esraa}')
      command_n = m.text
      r.delete(f'{m.chat.id}:addCustom2G:{m.from_user.id}{Dev_Esraa}')
      r.set(f'Custom:{Dev_Esraa}&text={command_n}', command_o)
      r.sadd(f'listCustom:{Dev_Esraa}', command_n)
      m.reply(quote=True,text=f'{k} غيرت الامر القديم {command_o}\n{k} الى الامر الجديد ( {command_n} )')
      return 


@Client.on_message(filters.text , group=1002)
def delCustomCommandGHandler(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')
    Thread(target=delcommandg,args=(c,m,k)).start()
   
   
def delcommandg(c,m,k):
   if r.get(f'{m.from_user.id}:mute:{m.chat.id}{Dev_Esraa}'):  return 
   if r.get(f'{m.chat.id}:mute:{Dev_Esraa}') and not admin_pls(m.from_user.id,m.chat.id):  return
   if r.get(f'{m.from_user.id}:mute:{Dev_Esraa}'):  return 
   text = m.text
   if r.get(f'Custom:{Dev_Esraa}&text={m.text}'):
       text = r.get(f'Custom:{Dev_Esraa}&text={m.text}')
   
   if r.get(f'{m.chat.id}:delCustomG:{m.from_user.id}{Dev_Esraa}') and text == 'الغاء':
     r.delete(f'{m.chat.id}:delCustomG:{m.from_user.id}{Dev_Esraa}')
     return m.reply(quote=True,text=f'{k} من عيوني لغيت مسح امر عام')

   if text == 'مسح الاوامر العامه':
     if not dev_pls(m.from_user.id, m.chat.id):
       return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 Dev²🎖 〗فقط .') 
     else:
       if not r.smembers(f'listCustom:{Dev_Esraa}'):
         return m.reply(quote=True,text=f'{k} مافيه اوامر عامه مضافه')
       else:
         count = 0
         for cmnd in r.smembers(f'listCustom:{Dev_Esraa}'):
           command = cmnd
           r.delete(f'Custom:{Dev_Esraa}&text={command}')
           r.srem(f'listCustom:{Dev_Esraa}', command)
           count += 1
         text = f'{k} ابشر مسحت {count} أمر عام\n{k} بواسطة ↤ {m.from_user.mention}'
         return m.reply(quote=True,text=text)
       
   
   if text == 'مسح امر عام':
     if not r.get(f'{m.chat.id}:delCustomG:{m.from_user.id}{Dev_Esraa}'):
       if not dev_pls(m.from_user.id, m.chat.id):
          return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 Dev²🎖 〗فقط .')
       else:
          r.set(f'{m.chat.id}:delCustomG:{m.from_user.id}{Dev_Esraa}',1)
          m.reply(quote=True,text=f'{k} ارسل الامر الحين')
          return
   
   if re.match("^فتح امر ",text):
     if not gowner_pls(m.from_user.id, m.chat.id):
       return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
     else:
       txt=text.split(None,2)[2]
       if not r.hget(Dev_Esraa+f"locks-{m.chat.id}", txt):
         return m.reply("الامر مو مقفول من قبل")
       r.hdel(Dev_Esraa+f"locks-{m.chat.id}", txt)
       return m.reply("تم فتح الامر بنجاح")
   
   if text == "الاوامر المقفوله":
      if not gowner_pls(m.from_user.id, m.chat.id):
       return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
      else:
        if not r.hgetall(Dev_Esraa+f"locks-{m.chat.id}"):
          return m.reply(f"{k} مافيه اوامر مقفولة")
        else:
          commands = r.hgetall(Dev_Esraa+f"locks-{m.chat.id}")
          txt = "الاوامر المقفوله:\n━━━━━━━━━\n"
          count = 1
          for command in commands:
            cc = int(commands[command])
            if cc == 0:
              rank = "مالك اساسي"
            elif cc == 1:
              rank = "مالك وفوق"
            elif cc == 2:
              rank = "مدير و فوق"
            elif cc == 3:
              rank = "ادمن وفوق"
            elif cc == 4:
              rank = "مميز و فوق"
            txt += f"{count} ) {command} - ( {rank} )\n"
            count += 1
          return m.reply(txt, disable_web_page_preview=True)
   
   if text == "مسح الاوامر المقفوله":
      if not gowner_pls(m.from_user.id, m.chat.id):
       return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
      else:
        if not r.hgetall(Dev_Esraa+f"locks-{m.chat.id}"):
          return m.reply(f"{k} مافيه اوامر مقفولة")
        else:
          count = len(list(r.hgetall(Dev_Esraa+f"locks-{m.chat.id}").keys()))
          r.delete(Dev_Esraa+f"locks-{m.chat.id}")
          return m.reply(f"{k} ابشر مسحت ( {count} )")
   
   if re.match("^قفل امر ",text):
     if not gowner_pls(m.from_user.id, m.chat.id):
       return m.reply(quote=True,text=f'{k} عذراً الامر يخص ↤〖 المالك الاساسي 〗فقط .')
     else:
       txt=text.split(None,2)[2]
       return m.reply(
          f"{k} حسناً عزيزي اختار نوع الرتبه :\n{k} سيتم وضع امر ↤︎( {txt} ) له فقط",
          reply_markup=InlineKeyboardMarkup(
            [
              [
                InlineKeyboardButton (
                   "مالك اساسي",
                   callback_data=f"gowner+{m.from_user.id}"
                )
              ],
              [
                InlineKeyboardButton (
                   "مالك",
                   callback_data=f"owner+{m.from_user.id}"
                )
              ],
              [
                InlineKeyboardButton (
                   "مدير",
                   callback_data=f"mod+{m.from_user.id}"
                )
              ],
              [
                InlineKeyboardButton (
                   "ادمن",
                   callback_data=f"admin+{m.from_user.id}"
                )
              ],
              [
                InlineKeyboardButton (
                   "مميز",
                   callback_data=f"pre+{m.from_user.id}"
                )
              ]
            ]
          )
       )

   if r.get(f'{m.chat.id}:delCustomG:{m.from_user.id}{Dev_Esraa}') and dev_pls(m.from_user.id, m.chat.id) and len(m.text) < 50:
      r.delete(f'{m.chat.id}:delCustomG:{m.from_user.id}{Dev_Esraa}')
      if not r.get(f'Custom:{Dev_Esraa}&text={m.text}'):
         return m.reply(quote=True,text=f'{k} هذا الأمر مو مضاف')
      r.srem(f'listCustom:{Dev_Esraa}', m.text)
      r.delete(f'Custom:{Dev_Esraa}&text={m.text}')
      m.reply(quote=True,text=f'{k} ابشر مسحت الأمر العام \n{k} بواسطة ↤ {m.from_user.mention}')
      return
   
   
      