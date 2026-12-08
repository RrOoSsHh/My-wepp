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
from helpers.gett import get_user_info
from helpers.Ranks import *
from helpers.Ranks import isLockCommand

@Client.on_message(filters.text & filters.group, group=12)
def getRanksHandler(c,m):
    k = r.get(f'{Dev_Esraa}:botkey')
    channel = r.get(f'{Dev_Esraa}:BotChannel') if r.get(f'{Dev_Esraa}:BotChannel') else 'maxbothere'
    Thread(target=get_ranks_func,args=(c,m,k,channel)).start()
    
def get_ranks_func(c,m,k,channel):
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
   if text == 'قائمه Dev':
      if not devp_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} هذا الامر يخص ( Dev🎖️) بس')
      else:
        if not r.smembers(f'{Dev_Esraa}DEV2'):
           return m.reply(f'{k} مافيه قائمة  Dev²🎖️')
        else:
          text = '- قائمة  Dev²🎖:\n\n'
          count = 1
          for dev2 in r.smembers(f'{Dev_Esraa}DEV2'):
             if count == 101: break
             try:
               user = c.get_users(int(dev2))
               mention = user.mention
               id = user.id
               username = get_user_info(id)
               if user.username:
                 text += f'{count} ➣ @{username} ࿓ ( `{id}` )\n'
               else:
                 text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
             except:
               mention = f'[@{channel}](tg://user?id={int(dev2)})'
               id = int(dev2)
               text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
          text += '\n☆'
          m.reply(text)
   
   if text == 'قائمه MY':
      if not dev2_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} هذا الامر يخص ( Dev²🎖️ وفوق ) بس')
      else:
        if not r.smembers(f'{Dev_Esraa}DEV'):
          return m.reply(f'{k}  مافيه Myth🎖️ ')
        else:
          text = '- قائمة Myth🎖️:\n\n'
          count = 1
          for dev in r.smembers(f'{Dev_Esraa}DEV'):
             if count == 101: break
             try:
               user = c.get_users(int(dev))
               mention = user.mention
               id = user.id
               username = get_user_info(id)
               if user.username:
                 text += f'{count} ➣ @{username} ࿓ ( `{id}` )\n'
               else:
                 text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
             except:
               mention = f'[@{channel}](tg://user?id={int(dev)})'
               id = int(dev)
               text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
          text += '\n☆'
          m.reply(text)
          
   cid = m.chat.id
   if text == 'المالكين الاساسيين':
      if not ggowner_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} هذا الامر يخص ( المالك الاساسي وفوق ) بس')
      else:
        if not r.smembers(f'{cid}:listGOWNER:{Dev_Esraa}'):
          return m.reply(f'{k} مافيه مالكين اساسيين ')
        else:
          text = '- المالكين الاساسيين:\n\n'
          count = 1
          for gowner in r.smembers(f'{cid}:listGOWNER:{Dev_Esraa}'):
             if count == 101: break
             try:
               user = c.get_users(int(gowner))
               mention = user.mention
               id = user.id
               username = get_user_info(id)
               if user.username:
                 text += f'{count} ➣ @{username} ࿓ ( `{id}` )\n'
               else:
                 text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
             except:
               mention = f'[@{channel}](tg://user?id={int(gowner)})'
               id = int(gowner)
               text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
          text += '\n☆'
          m.reply(text)
          
   if text == 'كشف المجموعة' or text == 'كشف المجموعه':
    if not ggowner_pls(m.from_user.id, m.chat.id):
        return m.reply(f'{k} هذا الامر يخص ( المالك الاساسي وفوق ) بس')
    else: 
        owners_basic = r.smembers(f'{cid}:listGOWNER:{Dev_Esraa}')
        text_owners_basic = '- قائمة المالكين الاساسيين\n━━━━━━━━━━━━\n'
        if owners_basic:
            count = 1
            for owner_basic in owners_basic:
                try:
                    user = c.get_users(int(owner_basic))
                    mention = user.mention
                    text_owners_basic += f'{count} - {mention}\n'
                    count += 1
                except:
                    mention = f'[{owner_basic}](tg://user?id={int(owner_basic)})'
                    text_owners_basic += f'{count} - {mention}\n'
                    count += 1
        else:
            text_owners_basic += '- لا يوجد المالكين الاساسيين حاليا\n'            

        owners = r.smembers(f'{cid}:listOWNER:{Dev_Esraa}')
        text_owners = '\n\n- قائمة المالكين\n━━━━━━━━━━━━\n'
        if owners:
            count = 1
            for owner in owners:
                try:
                    user = c.get_users(int(owner))
                    mention = user.mention
                    text_owners += f'{count} - {mention}\n'
                    count += 1
                except:
                    mention = f'[{owner}](tg://user?id={int(owner)})'
                    text_owners += f'{count} - {mention}\n'
                    count += 1
        else:
            text_owners += '- لا يوجد المالكين حاليا\n'

        mods = r.smembers(f'{cid}:listMOD:{Dev_Esraa}')
        text_mods = '\n\n- قائمة المدراء\n━━━━━━━━━━━━\n'
        if mods:
            count = 1
            for mod in mods:
                try:
                    user = c.get_users(int(mod))
                    mention = user.mention
                    text_mods += f'{count} - {mention}\n'
                    count += 1
                except:
                    mention = f'[{mod}](tg://user?id={int(mod)})'
                    text_mods += f'{count} - {mention}\n'
                    count += 1
        else:
            text_mods += '- لا يوجد مدراء حاليا\n'

        admins = r.smembers(f'{cid}:listADMIN:{Dev_Esraa}')
        text_admins = '\n\n- قائمة الادمنيه\n━━━━━━━━━━━━\n'
        if admins:
            count = 1
            for adm in admins:
                try:
                    user = c.get_users(int(adm))
                    mention = user.mention
                    text_admins += f'{count} - {mention}\n'
                    count += 1
                except:
                    mention = f'[{adm}](tg://user?id={int(adm)})'
                    text_admins += f'{count} - {mention}\n'
                    count += 1
        else:
            text_admins += '- لا يوجد ادمن حاليا\n'

        vip_members = r.smembers(f'{cid}:listPRE:{Dev_Esraa}')
        text_vip_members = '\n\n- المميزين\n━━━━━━━━━━━━\n'
        if vip_members:
            count = 1
            for vip_member in vip_members:
                try:
                    user = c.get_users(int(vip_member))
                    mention = user.mention
                    text_vip_members += f'{count} - {mention}\n'
                    count += 1
                except:
                    mention = f'[{vip_member}](tg://user?id={int(vip_member)})'
                    text_vip_members += f'{count} - {mention}\n'
                    count += 1
        else:
            text_vip_members += '- لا يوجد مميزين حاليا\n'

        final_text = text_owners_basic + text_owners + text_mods + text_admins + text_vip_members
        m.reply(final_text)
        
   if text == 'المالكين':
      if not gowner_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} هذا الامر يخص ( المالك الاساسي ) بس')
      else:
        if not r.smembers(f'{cid}:listOWNER:{Dev_Esraa}'):
          return m.reply(f'{k} مافيه مالكيين ')
        else:
          text = '- المالكيين:\n\n'
          count = 1
          for owner in r.smembers(f'{cid}:listOWNER:{Dev_Esraa}'):
             if count == 101: break
             try:
               user = c.get_users(int(owner))
               mention = user.mention
               id = user.id
               username = get_user_info(id)
               if user.username:
                 text += f'{count} ➣ @{username} ࿓ ( `{id}` )\n'
               else:
                 text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
             except:
               mention = f'[@{channel}](tg://user?id={int(owner)})'
               id = int(owner)
               text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
          text += '\n☆'
          m.reply(text)
   
   if text == 'المدراء':
      if not owner_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} هذا الامر يخص ( المالك وفوق ) بس')
      else:
        if not r.smembers(f'{cid}:listMOD:{Dev_Esraa}'):
          return m.reply(f'{k} مافيه مدراء ')
        else:
          text = '- المدراء:\n\n'
          count = 1
          for mod in r.smembers(f'{cid}:listMOD:{Dev_Esraa}'):
             if count == 101: break
             try:
               user = c.get_users(int(mod))
               mention = user.mention
               id = user.id
               username = get_user_info(id)
               if user.username:
                 text += f'{count} ➣ @{username} ࿓ ( `{id}` )\n'
               else:
                 text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
             except:
               mention = f'[@{channel}](tg://user?id={int(mod)})'
               id = int(mod)
               text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
          text += '\n☆'
          m.reply(text)
   
   if text == 'الادمنيه':
      if not mod_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} هذا الامر يخص ( المدير وفوق ) بس')
      else:
        if not r.smembers(f'{cid}:listADMIN:{Dev_Esraa}'):
          return m.reply(f'{k} مافيه ادمن ')
        else:
          text = '- الادمنيه:\n\n'
          count = 1
          for ADM in r.smembers(f'{cid}:listADMIN:{Dev_Esraa}'):
             if count == 101: break
             try:
               user = c.get_users(int(ADM))
               mention = user.mention
               id = user.id
               username = get_user_info(id)
               if user.username:
                 text += f'{count} ➣ @{username} ࿓ ( `{id}` )\n'
               else:
                 text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
             except:
               mention = f'[@{channel}](tg://user?id={int(ADM)})'
               id = int(ADM)
               text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
          text += '\n☆'
          m.reply(text)
   
   if text == 'المشرفين':
      if not owner_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} هذا الامر يخص ( المالك وفوق ) بس')
      else:
          text = '- المشرفين:\n\n'
          count = 1
          for mm in m.chat.get_members(filter=ChatMembersFilter.ADMINISTRATORS):
            if count == 101: break
            if not mm.user.is_deleted and not mm.user.is_bot:
               id = mm.user.id
               username = mm.user.username
               if mm.user.username:
                 text += f'{count} ➣ @{username} ࿓ ( `{id}` )\n'
               else:
                 text += f'{count} ➣ [@{channel}](tg://user?id={id}) ࿓ ( `{id}` )\n'
               count += 1
          text += '\n☆'
          m.reply(text)
   
   if text == 'المميزين':
      if not admin_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} هذا الامر يخص ( الادمن وفوق ) بس')
      else:
        if not r.smembers(f'{cid}:listPRE:{Dev_Esraa}'):
          return m.reply(f'{k} مافيه مميزين ')
        else:
          text = '- المميزين:\n\n'
          count = 1
          for PRE in r.smembers(f'{cid}:listPRE:{Dev_Esraa}'):
             if count == 101: break
             try:
               user = c.get_users(int(PRE))
               mention = user.mention
               id = user.id
               username = get_user_info(id)
               if user.username:
                 text += f'{count} ➣ @{username} ࿓ ( `{id}` )\n'
               else:
                 text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
             except:
               mention = f'[@{channel}](tg://user?id={int(PRE)})'
               id = int(PRE)
               text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
          text += '\n☆'
          m.reply(text)
   
   if text == 'المكتومين':
      if not mod_pls(m.from_user.id,m.chat.id):
        return m.reply(f'{k} هذا الامر يخص ( المدير وفوق ) بس')
      else:
        if not r.smembers(f'{cid}:listMUTE:{Dev_Esraa}'):
          return m.reply(f'{k} مافيه مكتومين ')
        else:
          text = '- المكتومين:\n\n'
          count = 1
          for PRE in r.smembers(f'{cid}:listMUTE:{Dev_Esraa}'):
             if count == 101: break
             try:
               user = c.get_users(int(PRE))
               mention = user.mention
               id = user.id
               username = get_user_info(id)
               if user.username:
                 text += f'{count} ➣ @{username} ࿓ ( `{id}` )\n'
               else:
                 text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
             except:
               mention = f'[@{channel}](tg://user?id={PRE})'
               id = PRE
               text += f'{count} ➣ {mention} ࿓ ( `{id}` )\n'
               count += 1
          text += '\n☆'
          m.reply(text)
   
   

             
        
        