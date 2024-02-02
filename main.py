import telebot
import time
import threading
import sqlite3
import random
from telebot import types
from telebot.apihelper import ApiTelegramException
#from keep_alive import keep_alive
#keep_alive()


bot = telebot.TeleBot('5044174928:AAHoIzn3lojmAcsN1tgkYYWmhQ5iCIAd-X0')

@bot.message_handler(commands=['start'])
def check_chnl(message):
	bot.send_chat_action(message.chat.id, "typing")
	channelkey = types.InlineKeyboardMarkup(row_width = 2)
	
	channeladmin = types.InlineKeyboardButton("My Developer", url='t.me/Qarvos')
	channelbutton = types.InlineKeyboardButton("Feature Channel", url='t.me/BannerNews')
	
	channelkey.add(channeladmin, channelbutton)
	bot.reply_to(message, f"Hi {message.from_user.first_name}!\nI am group manager bot.With this bot you can manage your groups.\nType /help for about commands.", reply_markup = channelkey)
	bot.forward_message(-1002093566254, message.chat.id, message.message_id)
	
@bot.message_handler(commands=['help'])
def help_command(message):
	bot.send_chat_action(message.chat.id, "typing")
	help = types.InlineKeyboardMarkup(row_width=3)
	
	banning = types.InlineKeyboardButton("Ban/Unban", callback_data='ban')
	ids = types.InlineKeyboardButton("Get IDs", callback_data='getid')
	mutes = types.InlineKeyboardButton("Mute/Unmute", callback_data='mutes')
	promoter = types.InlineKeyboardButton("Promote/Demote/Resign", callback_data='promoter')
	pinner = types.InlineKeyboardButton("Pin/Unpin", callback_data='pinner')
	setting = types.InlineKeyboardButton("Set", callback_data='setter')
	
	help.add(banning,ids,mutes,promoter,pinner, setting)
	bot.reply_to(message, "This is currently commands in @BannerManageBot.In Python managing commands(almost all) working with reply.Don't forget to reply someone!",reply_markup=help)
	
	
@bot.message_handler(commands=['id'])
def id(message):
		bot.send_chat_action(message.chat.id, "typing")
		if message.reply_to_message:
		    if message.reply_to_message.from_user.id == 5044174928:
		        bot.send_message(message.chat.id, "Sorry, but I can't share my ID")
		    elif message.reply_to_message.from_user.id ==1110913967:
		        bot.send_message(message.chat.id, "Sorry, but I can't share my developer's ID")
		    else:
		        bot.send_message(message.chat.id, f"ID of {message.reply_to_message.from_user.first_name} is <code>{message.reply_to_message.from_user.id}</code>", parse_mode = 'HTML')
		else:
		    bot.send_message(message.chat.id, f"This chat's ID is <code>{message.chat.id}</code>", parse_mode = 'HTML')
	
@bot.message_handler(content_types=['new_chat_members'])
def news(message):
		for user in message.new_chat_members:
		    bot.send_chat_action(message.chat.id, "typing")
		    if user.id == 5044174928:
		    	bot.send_message(message.chat.id, f"Hi all! Thanks for adding me to {message.chat.title}!")
		    else:
		    	try:
		    		bot.restrict_chat_member(message.chat.id, user.id, permissions=telebot.types.ChatPermissions(can_send_messages = False,can_send_media_messages = False,can_send_audios = False,can_send_documents = False,can_send_photos = False,can_send_videos = False,can_send_video_notes = False,can_send_voice_notes = False,can_send_polls = False,can_send_other_messages = False,can_add_web_page_previews = False,can_change_info = False,can_invite_users = False,can_pin_messages = False,can_manage_topics = False))
		    		captcha = types.InlineKeyboardMarkup(row_width=1)
		    		click = types.InlineKeyboardButton("Solve CAPTCHA", callback_data = 'captcha')
		    		
		    		captcha.add(click)
		    		bot.send_chat_action(message.chat.id, "typing")
		    		bot.reply_to(message, f"Hello {user.first_name}, welcome to the {message.chat.title}!But I want you to prove you are not a robot.So you click the button as fast as you can.If not you will be muted forever in the {message.chat.title}!", reply_markup=captcha) 
		    	except Exception as e:
		    		bot.send_message(1110913967, e)


@bot.callback_query_handler(func = lambda call: True)
def callback(call):
	if call.message:
		if call.data == 'captcha':
			try:
				bot.restrict_chat_member(call.message.chat.id, call.from_user.id, permissions=telebot.types.ChatPermissions(can_send_messages = True,can_send_media_messages = True,can_send_audios = True,can_send_documents = True,can_send_photos = True,can_send_videos = True,can_send_video_notes = True,can_send_voice_notes = True,can_send_polls = True,can_send_other_messages = True,can_add_web_page_previews = True,can_change_info = True,can_invite_users = True,can_pin_messages = True,can_manage_topics = True))
				bot.answer_callback_query(call.id,"Congratulations.You solved the CAPTCHA!", show_alert=True)
			except ApiTelegramException:
				bot.answer_callback_query(call.id, "This CAPTCHA is for new members, not for you.")
		elif call.data == 'ban':
			bot.answer_callback_query(call.id)
			back = types.InlineKeyboardMarkup(row_width = 1)
			backb = types.InlineKeyboardButton("<<< Back to commands list", callback_data = 'banback')
			back.add(backb)
			bot.delete_message(call.message.chat.id, call.message.id)
			bot.send_chat_action(call.message.chat.id, "typing")
			bot.send_message(call.message.chat.id, "Ban command is a command is developed for administrators to ban annoying users.Dependences:\nReply (will ban replied user), Required\nReason (reason for ban), Optional\nBan period (Time that user will be unbanned again, Default is forever), Optional\nUsage:\n<code> /ban don't make noise 3m </code>\nMore about Ban period:\nYou should use this object like this: 3m\n3 is number that identifier of period\nm is time adverb that identifier of period.Available periods:\nm - minutes\nh - hours\nd - days\nw - weeks\nM - months\n\nFor ex: 1d - for 1 days,3m - for 3 minutes\n\nWarning: Ban period is limited object between 30 seconds and 366 days.More or less is not supported in Bot API 6.7(Means more or less is equal to forever)\n\n\nUnban command is a command developed for administrators to unban banned users.Dependences:\nReply (will unban the banned user), Required\n\nUsage:\n<code>/unban</code>\n\nDocumentation of Banner 2.1 /ban and /unban commands.\nHope you enjoy!", reply_markup = back, parse_mode = 'HTML')
		elif call.data == 'banback':
			bot.answer_callback_query(call.id)
			helpb = types.InlineKeyboardMarkup(row_width=3)
	
			banningb = types.InlineKeyboardButton("Ban/Unban", callback_data='ban')
			idsb = types.InlineKeyboardButton("Get IDs", callback_data='getid')
			mutesb = types.InlineKeyboardButton("Mute/Unmute", callback_data='mutes')
			promoterb = types.InlineKeyboardButton("Promote/Demote/Resign", callback_data='promoter')
			pinnerb = types.InlineKeyboardButton("Pin/Unpin", callback_data='pinner')
			settingb = types.InlineKeyboardButton("Set", callback_data='setter')
	
			helpb.add(banningb,idsb,mutesb,promoterb,pinnerb, settingb)
			bot.delete_message(call.message.chat.id, call.message.id)
			bot.send_chat_action(call.message.chat.id, "typing")
			bot.send_message(call.message.chat.id, "This is currently commands in @BannerManageBot.In Python managing commands(almost all) working with reply.Don't forget to reply someone!",reply_markup=helpb)
		elif call.data == 'getid':
			bot.answer_callback_query(call.id)
			backmu = types.InlineKeyboardMarkup(row_width = 1)
			backres = types.InlineKeyboardButton("<<< Back to commands list", callback_data = 'banback')
			backmu.add(backres)
			bot.delete_message(call.message.chat.id, call.message.id)
			bot.send_chat_action(call.message.chat.id, "typing")
			bot.send_message(call.message.chat.id, "The ID command is a command is developed to find the IDs of groups and users.Dependences:\nReply (will send the is replied user's ID), Required if you want to get user's id.Group ID needn't any reply.\nUsage:\n<code> /id </code>\n\nDocumentation of Banner 2.1 /id command.\nHope you enjoy!", reply_markup = backmu, parse_mode = 'HTML')
		elif call.data == 'mutes':
			bot.answer_callback_query(call.id)
			backget = types.InlineKeyboardMarkup(row_width = 1)
			backid = types.InlineKeyboardButton("<<< Back to commands list", callback_data = 'banback')
			backget.add(backid)
			bot.delete_message(call.message.chat.id, call.message.id)
			bot.send_chat_action(call.message.chat.id, "typing")
			bot.send_message(call.message.chat.id, "The mute command is a useful command is developed for administrators to silence annoying users for a while or completely.Dependences:\nReply (will mute replied user), Required\nReason (reason for mute), Optional\nMute period (Time that user will be unmuted again,Default is forever), Optional\nUsage:\n<code> /mute don't make noise 5m </code>\nMore about Mute period:\nAll things the same as Ban period.To see this click /help and select Ban/Unban button.\n\n\nUnmute command is a command developed for administrators to unmute the muted users.Dependences:\nReply (will unmute the muted user), Required\n\nUsage:\n<code>/unmute</code>\n\nDocumentation of Banner 2.1 /mute and /unmute commands.\nHope you enjoy!", reply_markup = backget, parse_mode = 'HTML')
		elif call.data == 'promoter':
			bot.answer_callback_query(call.id)
			backprom = types.InlineKeyboardMarkup(row_width = 1)
			badke = types.InlineKeyboardButton("<<< Back to commands list", callback_data = 'banback')
			backprom.add(badke)
			bot.delete_message(call.message.chat.id, call.message.id)
			bot.send_chat_action(call.message.chat.id, "typing")
			bot.send_message(call.message.chat.id, "The promote command is a specially developed command for group owners to add new administrators.Dependences:\nReply (will make admin the user that is replied), Required\nUsage:\n<code>/promote</code>\n\nWarning: You should allow to the bot can add admins permission.If not it will give FunctionError, bot hasn't any permission for promoting users.\n\n\nThe demote command is a specially developed command for group owners to demote admin to user.Dependences:\nReply (will demote replied admin to user), Required\nUsage:\n<code>/demote</code>\n\nWarning: Same as promote command.\n\n\nThe resign command is a command specially developed for administrators. If you are tired of being an administrator, you can demote yourself to a user by using the /resign command without asking the group owner.Dependences:\nNothing\nUsage:\n<code>/resign</code>\n\nWarning: Same as /promote command.\n\nDocumentation of Banner 2.1 /promote, /demote and /resign commands.\nHope you enjoy!", reply_markup = backprom, parse_mode = 'HTML')
		elif call.data == 'pinner':
			bot.answer_callback_query(call.id)
			backpin = types.InlineKeyboardMarkup(row_width = 1)
			backpinb = types.InlineKeyboardButton("<<< Back to commands list", callback_data = 'banback')
			backpin.add(backpinb)
			bot.delete_message(call.message.chat.id, call.message.id)
			bot.send_chat_action(call.message.chat.id, "typing")
			bot.send_message(call.message.chat.id, "The pin command is a handy command developed for administrators to pin messages so that everyone can see important messages.Dependences:\nReply (will pin replied message), Required\nUsage:\n<code>/pin</code>\n\nThe unpin command is a handy command that removes pin from pinned message.Dependences:\nReply(will unpin replied message), Required\nUsage:\n<code>/unpin</code>.\n\nDocumentation of Banner 2.1 /pin and /unpin commands.\nHope you enjoy!", reply_markup = backpin, parse_mode = 'HTML')
		elif call.data == 'setter':
			bot.answer_callback_query(call.id)
			backsetm = types.InlineKeyboardMarkup(row_width = 1)
			backset = types.InlineKeyboardButton("<<< Bact to commands list", callback_data = 'banback')
			backsetm.add(backset)
			bot.delete_message(call.message.chat.id, call.message.id)
			bot.send_chat_action(call.message.chat.id, "typing")
			bot.send_message(call.message.chat.id, "The set command is a useful command for administrators to change the group description and group name.Dependences: Item (description or title), Required.\nNew description/title, Required.\nUsage:\n<code>/set description This description was made by Banner!</code>.\n\nDocumentation of Banner 2.1 /set command.\nHope you enjoy!", reply_markup = backsetm, parse_mode = 'HTML')
			
@bot.message_handler(commands=['info'])
def info(message):
	rep = types.ReplyKeyboardMarkup(resize_keyboard = True, one_time_keyboard = True, input_field_placeholder = "See all info about Banner")
	repk = types.KeyboardButton("Info about me 🤖")
	rep.add(repk)
	bot.send_chat_action(message.chat.id, "typing")
	bot.reply_to(message, "Select Information", reply_markup = rep)

@bot.message_handler(content_types=['left_chat_member'])
def left(message):
		if message.left_chat_member.id == 5044174928:
			pass
		else:
			bot.send_chat_action(message.chat.id, "typing")
			bot.send_message(message.chat.id, f"Goodbye {message.left_chat_member.first_name}!")


@bot.message_handler(commands=['ban'])
def ban_user(message):
	bot.send_chat_action(message.chat.id, "typing")
	if message.chat.type in ['private']:
		bot.reply_to(message,"This command works only in groups and channels.")
	else:
		try:
			get = bot.get_chat_member(message.chat.id, message.from_user.id)
			getadmin = bot.get_chat_member(message.chat.id,message.reply_to_message.from_user.id)
			getbot = bot.get_chat_member(message.chat.id, 5044174928)
			if getbot.status in ['administrator']:
				if getbot.can_restrict_members == True:
					if message.reply_to_message:
						if get.status in ["creator", "administrator"]:
							if getadmin.status in ['creator', 'administrator']:
								if message.reply_to_message.from_user.id == 5044174928:
									bot.send_message(message.chat.id, "I can't ban myself...Don't try it again.")
								else:
									bot.reply_to(message, "Admin is trying to ban an admin...Any last words?")
							else:
								try:
									text = message.text.split()
									if len(text)>1:
										long = len(text) - 1
										lolong = len(text)
										reason = ' '.join(text[1:long]).lstrip()
										
										timer = text[long]
										lengy = len(timer) - 1
										if timer[lengy] in ['m']:
											if timer[0:lengy].isdigit() == True:
												inter = int(timer[0:lengy])
												unix = int(time.time() + (inter * 60))
												response = f" {inter} minutes"
											else:
												bot.reply_to(message, "In temporarily ban you have to use any times:(m means minutes, h means hours, d means days, w means weeks, M - months)")
										elif timer[lengy] in ['h']:
											if timer[0:lengy].isdigit() == True:
												inter = int(timer[0:lengy])
												unix = int(time.time() + (inter * 3600))
												response = f" {inter} hours"
											else:
												bot.reply_to(message, "In temporarily ban you have to use any times:(m means minutes, h means hours, d means days, w means weeks, M - months)")
										elif timer[lengy] in ['d']:
											if timer[0:lengy].isdigit() == True:
												inter = int(timer[0:lengy])
												unix = int(time.time() + (inter * 86400))
												response = f" {inter} days"
											else:
												bot.reply_to(message, "In temporarily ban you have to use any times:(m means minutes, h means hours, d means days, w means weeks, M - months)")
										elif timer[lengy] in ['w']:
											if timer[0:lengy].isdigit() == True:
												inter = int(timer[0:lengy])
												unix = int(time.time() + (inter * 604800))
												response = f" {inter} weeks"
											else:
												bot.reply_to(message, "In temporarily ban you have to use any times:(m means minutes, h means hours, d means days, w means weeks, M - months)")
										elif timer[lengy] in ['M']:
											if timer[0:lengy].isdigit() == True:
												inter = int(timer[0:lengy])
												unix = int(time.time() + (inter * 2592000))
												response = f" {inter} months"
											else:
												bot.reply_to(message, "In temporarily ban you have to use any times:(m means minutes, h means hours, d means days, w means weeks, M - months)")
										else:
												reason = ' '.join(text[1:lolong]).lstrip()
												unix = int(time.time() + 1)
												response = "ever"
									else:
										reason = None
										unix = None
										response = "ever"
									try:
										bot.ban_chat_member(message.chat.id, message.reply_to_message.from_user.id, until_date = unix)
									except Exception as e:
										bot.send_message(1110913967, e)
									if not reason == None:
										if message.reply_to_message.from_user.username == None:
											bot.send_message(message.chat.id, f"{message.reply_to_message.from_user.first_name} was banned from {message.chat.title} for{response}!\nBanner: {message.from_user.first_name}\nReason: {reason}")
										else:
											bot.send_message(message.chat.id, f"{message.reply_to_message.from_user.first_name} (@{message.reply_to_message.from_user.username}) was banned from {message.chat.title} for{response}!\nBanner: {message.from_user.first_name}\nReason: {reason}")
									else:
										if message.reply_to_message.from_user.username == None:
											bot.send_message(message.chat.id, f"{message.reply_to_message.from_user.first_name} was banned from {message.chat.title} for{response}!\nBanner: {message.from_user.first_name}\nReason: None given.")
										else:
											bot.send_message(message.chat.id, f"{message.reply_to_message.from_user.first_name} (@{message.reply_to_message.from_user.username}) was banned from {message.chat.title} for{response}!\nBanner: {message.from_user.first_name}\nReason: None given.")
								except Exception as e:
									bot.send_message(1110913967, e)
						else:
							bot.send_message(message.chat.id, "You are not an admin to ban anyone.")
					else:
						bot.reply_to(message,"I can't ban a user without reply...")
				else:
					bot.reply_to(message, "I haven't any permission for banning users.I am admin,but you should allow the banning users permission to ban users.")
			else:
				bot.reply_to(message, "I haven't any permission for this, To ban anyone you should make me admin.")
		except AttributeError:
			bot.reply_to(message, "Please reply someone...")
			
			
@bot.message_handler(commands=['unban'])
def unban_user(message):
	bot.send_chat_action(message.chat.id, "typing")
	if message.chat.type in ['private']:
		bot.reply_to(message, "This command works only in groups and channels.")
	else:
		try:
			get = bot.get_chat_member(message.chat.id, message.from_user.id)
			getadmin=bot.get_chat_member(message.chat.id,message.reply_to_message.from_user.id)
			getbot=bot.get_chat_member(message.chat.id, 5044174928)
			if getbot.status in ['administrator']:
				if getbot.can_restrict_members == True:
					if message.reply_to_message:
						if get.status in ['creator', 'administrator']:
							if getadmin.status in ['creator', 'administrator']:
								if message.reply_to_message.from_user.id == 5044174928:
									bot.reply_to(message, "I needn't unban command,I am admin")
								else:
									bot.reply_to(message, "I can't unban an admin,admins cannot be banned.Where did stupid ideas come from?")
							else:
								try:
									bot.reply_to(message, "OK.User is unbanning")
									bot.unban_chat_member(message.chat.id,message.reply_to_message.from_user.id, only_if_banned=True)
									bot.send_message(message.chat.id, "User unbanned!")
								except Exception as e:
									bot.send_message(1110913967, e)
						else:
							bot.send_message(message.chat.id, "You are not an admin to unban anyone.")
					else:
						 bot.reply_to(message, "I can't unban a banned user without reply...")
				else:
					bot.reply_to(message, "I haven't any permission for unbanning users.I am admin,but you should allow the banning users permission to unban users.")
			else:
				bot.reply_to(message, "I haven't any permission for this, To unban anyone you should make me admin.")
		except AttributeError:
			bot.reply_to(message, "Please reply someone...")
		
@bot.message_handler(commands=['mute'])
def mute_user(message):
	bot.send_chat_action(message.chat.id, "typing")
	if message.chat.type in ['private']:
		bot.reply_to(message, "This command works only in groups and channels.")
	else:
		try:
			get = bot.get_chat_member(message.chat.id,message.from_user.id)
			getadmin = bot.get_chat_member(message.chat.id, message.reply_to_message.from_user.id)
			getbot = bot.get_chat_member(message.chat.id, 5044174928)
			if getbot.status in ['administrator']:
				if getbot.can_restrict_members == True:
					if message.reply_to_message:
						if get.status in ['creator', 'administrator']:
							if getadmin.status in ['creator', 'administrator']:
								if message.reply_to_message.from_user.id == 5044174928:
									bot.reply_to(message, "I needn't mute command,thanks!")
								else:
									bot.reply_to(message, "Admins don't want any mute,I think.")
							else:
								try:
									text = message.text.split()
									if len(text)>1:
										long = len(text) - 1
										lolong = len(text)
										reason = ' '.join(text[1:long]).lstrip()
										timer = text[long]
										lengy = len(timer) - 1
										if timer[lengy] in ['m']:
											if timer[0:lengy].isdigit() == True:
												inter = int(timer[0:lengy])
												unix = int(time.time() + (inter * 60))
												response = f" {inter} minutes"
											else:
												bot.reply_to(message, "In temporarily mute you have to use any times:(m means minutes, h means hours, d means days, w means weeks, M - months)")
										elif timer[lengy] in ['h']:
											if timer[0:lengy].isdigit() == True:
												inter = int(timer[0:lengy])
												unix = int(time.time() + (inter * 3600))
												response = f" {inter} hours"
											else:
												bot.reply_to(message, "In temporarily mute you have to use any times:(m means minutes, h means hours, d means days, w means weeks, M - months)")
										elif timer[lengy] in ['d']:
											if timer[0:lengy].isdigit() == True:
												inter = int(timer[0:lengy])
												unix = int(time.time() + (inter * 86400))
												response = f" {inter} days"
											else:
												bot.reply_to(message, "In temporarily mute you have to use any times:(m means minutes, h means hours, d means days, w means weeks, M - months)")
										elif timer[lengy] in ['w']:
											if timer[0:lengy].isdigit() == True:
												inter = int(timer[0:lengy])
												unix = int(time.time() + (inter * 604800))
												response = f" {inter} weeks"
											else:
												bot.reply_to(message, "In temporarily mute you have to use any times:(m means minutes, h means hours, d means days, w means weeks, M - months)")
										elif timer[lengy] in ['M']:
											if timer[0:lengy].isdigit() == True:
												inter = int(timer[0:lengy])
												unix = int(time.time() + (inter * 2592000))
												response = f" {inter} months"
											else:
												bot.reply_to(message, "In temporarily mute you have to use any times:(m means minutes, h means hours, d means days, w means weeks, M - months)")
										else:
												reason = ' '.join(text[1:lolong]).lstrip()
												unix = int(time.time() + 1)
												response = "ever"
									else:
										reason = None
										unix = None
										response = 'ever'
									try:
										bot.restrict_chat_member(message.chat.id, message.reply_to_message.from_user.id, permissions = telebot.types.ChatPermissions(can_send_messages = False,can_send_media_messages = False,can_send_audios = False,can_send_documents = False,can_send_photos = False,can_send_videos = False,can_send_video_notes = False,can_send_voice_notes = False,can_send_polls = False,can_send_other_messages = False,can_add_web_page_previews = False,can_change_info = False,can_invite_users = False,can_pin_messages = False,can_manage_topics = False), until_date = unix)
									except Exception as e:
										bot.send_message(1110913967, e)
									if not reason == None:
										if message.reply_to_message.from_user.username == None:
											bot.send_message(message.chat.id, f"{message.reply_to_message.from_user.first_name} was muted from {message.chat.title} for{response}!\nMuter: {message.from_user.first_name}\nReason: {reason}")
										else:
											bot.send_message(message.chat.id, f"{message.reply_to_message.from_user.first_name} (@{message.reply_to_message.from_user.username}) was muted from {message.chat.title} for{response}!\nMuter: {message.from_user.first_name}\nReason: {reason}")
									else:
										if message.reply_to_message.from_user.username == None:
											bot.send_message(message.chat.id, f"{message.reply_to_message.from_user.first_name} was muted from {message.chat.title} for{response}!\nMuter: {message.from_user.first_name}\nReason: None given.")
										else:
											bot.send_message(message.chat.id, f"{message.reply_to_message.from_user.first_name} (@{message.reply_to_message.from_user.username}) was muted from {message.chat.title} for{response}!\Muter: {message.from_user.first_name}\nReason: None given.")
								except Exception as e:
									bot.send_message(1110913967, e)
						else:
							bot.send_message(message.chat.id, "You are not an admin to mute anyone.")
					else:
						bot.reply_to(message, "I can't mute anyone without reply...")
				else:
					bot.reply_to(message, "I haven't any permission for muting users.I am admin,but you should allow the banning users permission to mute users.")
			else:
				bot.reply_to(message, "I haven't any permission for this, To mute anyone you should make me admin.")
		except AttributeError:
			bot.reply_to(message, "Please reply someone...")

@bot.message_handler(commands=['unmute'])
def unmute_user(message):
	bot.send_chat_action(message.chat.id, "typing")
	if message.chat.type in ['private']:
		bot.reply_to(message, "This command works only in groups and channels.")
	else:
		try:
			get = bot.get_chat_member(message.chat.id,message.from_user.id)
			getadmin = bot.get_chat_member(message.chat.id, message.reply_to_message.from_user.id)
			getbot = bot.get_chat_member(message.chat.id, 5044174928)
			if getbot.status in ['administrator']:
				if getbot.can_restrict_members == True:
					if message.reply_to_message:
						if get.status in ['creator', 'administrator']:
							if getadmin.status in ['creator', 'administrator']:
								if message.reply_to_message.from_user.id == 5044174928:
									bot.reply_to(message, "I needn't unmute command.Are you crazy?")
								else:
									bot.reply_to(message, "I thought admins don't need unmute command...")
							else:
								try:
									bot.reply_to(message, "OK.User is being unmuted by admin!")
									bot.restrict_chat_member(message.chat.id,message.reply_to_message.from_user.id,permissions=telebot.types.ChatPermissions(can_send_messages = True,can_send_media_messages = True,can_send_audios = True,can_send_documents = True,can_send_photos = True,can_send_videos = True,can_send_video_notes = True,can_send_voice_notes = True,can_send_polls = True,can_send_other_messages = True,can_add_web_page_previews = True,can_change_info = True,can_invite_users = True,can_pin_messages = True,can_manage_topics = True))
									bot.send_message(message.chat.id, "User unmuted!")
								except Exception as e:
									bot.send_message(1110913967, e)
						else:
							bot.send_message(message.chat.id, "You are not an admin to unmute anyone.")
					else:
						bot.send_message(message.chat.id, "I can't unmute anyone without reply.")
				else:
					bot.reply_to(message, "I haven't any permission for unmuting users.I am admin,but you should allow the banning users permission to unmute users.")
			else:
				bot.reply_to(message, "I haven't any permission for this, To unmute anyone you should make me admin.")
		except AttributeError:
			bot.reply_to(message, "Please reply someone...")

@bot.message_handler(commands=['warn'])
def warn_user(message):
	bot.send_chat_action(message.chat.id, "typing")
	if message.chat.type in ['private']:
		bot.reply_to(message, "This command works only in groups and channels.")
	else:
		try:
			get = bot.get_chat_member(message.chat.id, message.from_user.id)
			getadmin = bot.get_chat_member(message.chat.id, message.reply_to_message.from_user.id)
			getbot = bot.get_chat_member(message.chat.id, 5044174928)
			if getbot.status in ['administrator']:
				if getbot.can_restrict_members == True:
					if message.reply_to_message:
						if get.status in ['creator', 'administrator']:
							if getadmin.status in ['creator', 'administrator']:
								if message.reply_to_message.from_user.id == 5044174928:
									bot.reply_to(message, "I needn't any warns, thanks!")
								else:
									bot.reply_to(message, f"You can't warn {message.reply_to_message.from_user.first_name}, who is an admin.")
							else:
								try:
									text = message.text.split()
									if text[1].startswith("?delete"):
										file = sqlite3.connect("warns.db")
										cursor = file.cursor()
										sql_database = "SELECT * FROM warns WHERE id = ? AND chatid = ?"
										examp = (message.reply_to_message.from_user.id, message.chat.id)
										cursor.execute(sql_database, examp)
										data = cursor.fetchall()
										mal = []
										i = 0
										while len(mal) < len(data):
											mal.append(data[i][2])
											i+=1
										sql_database = "DELETE FROM warns WHERE id = ? AND chatid = ? AND reason = ?"
										examp = (message.reply_to_message.from_user.id, message.chat.id, random.choice(mal))
										cursor.execute(sql_database, examp)
										bot.send_message(message.chat.id, f"A warn from {message.reply_to_message.from_user.first_name} was deleted successfully!")
										file.commit()
										file.close()
									else:
										file = sqlite3.connect("warns.db")
										cursor = file.cursor()
										cursor.execute("CREATE TABLE IF NOT EXISTS warns (id INT, chatid INT, reason TEXT)")
										cursor.execute("INSERT INTO warns (id, chatid, reason) VALUES(?, ?, ?)", [message.reply_to_message.from_user.id, message.chat.id, ' '.join(text[1:len(text)]).lstrip()])
										files = sqlite3.connect('limits.db')
										cursors = files.cursor()
										cursors.execute("SELECT * FROM limits WHERE chatid = ?", [message.chat.id])
										datas = cursors.fetchall()
										cursor.execute("SELECT * FROM warns WHERE id = ? AND chatid = ?", [message.reply_to_message.from_user.id, message.chat.id])
										data = cursor.fetchall()
										if len(data) < int(datas[0][1]):
											bot.reply_to(message, f"Now you have {len(data)}/{datas[0][1]} warnings {message.reply_to_message.from_user.first_name}, be careful!\nWarner: {message.from_user.first_name}\nReason: {' '.join(text[1:len(text)]).lstrip()}")
										elif len(data) >= int(datas[0][1]):
											if datas[0][2].lower() in ['mute']:
												bot.restrict_chat_member(message.chat.id, message.reply_to_message.from_user.id, permissions = telebot.types.ChatPermissions(can_send_messages = False,can_send_media_messages = False,can_send_audios = False,can_send_documents = False,can_send_photos = False,can_send_videos = False,can_send_video_notes = False,can_send_voice_notes = False,can_send_polls = False,can_send_other_messages = False,can_add_web_page_previews = False,can_change_info = False,can_invite_users = False,can_pin_messages = False,can_manage_topics = False), until_date = int(time.time() + int(datas[0][3])))
												bot.reply_to(message, f"You reached the limit, {message.reply_to_message.from_user.first_name}.You are muted from group for{datas[0][4]}.")
												cursor.execute("DELETE FROM warns WHERE id = ? AND chatid = ?", [message.reply_to_message.from_user.id, message.chat.id])
											elif datas[0][2].lower() in ['ban']:
												bot.ban_chat_member(message.chat.id, message.reply_to_message.from_user.id, until_date = int(time.time() + int(datas[0][3])))
												bot.reply_to(message, f"You reached the limit, {message.reply_to_message.from_user.first_name}.You are banned from group for{datas[0][4]}.")
												cursor.execute("DELETE FROM warns WHERE id = ? AND chatid = ?", [message.reply_to_message.from_user.id, message.chat.id])
										file.commit()
										file.close()
								except IndexError:
									bot.reply_to(message, "Please write reason for warn...\n\nIf you used <code>?delete</code>, that means user has already no warnings, you needn't it.", parse_mode = 'HTML')
								except Exception as e:
									bot.send_message(1110913967, e)
						else:
							bot.reply_to(message, f"You are not an admin to warn {message.reply_to_message.from_user.first_name}.")
					else:
						bot.reply_to(message, "I can't warn anyone without reply.")
				else:
					bot.reply_to(message, "I haven't any permission for warning users.I am admin,but you should allow the banning users permission to warn users.")
			else:
				bot.reply_to(message, "I haven't any permission for this, To warn anyone you should make me admin.")
		except AttributeError:
			bot.reply_to(message, "Please reply someone...")

@bot.message_handler(commands=['warns'])
def warns(message):
	file = sqlite3.connect("warns.db")
	cursor = file.cursor()
	sql_database = "SELECT * FROM warns WHERE id = ? AND chatid = ?"
	examp = (message.from_user.id, message.chat.id)
	cursor.execute(sql_database, examp)
	data = cursor.fetchall()
	mal = []
	i = 0
	while len(mal) < len(data):
		mal.append(str(data[i][2]))
		i+=1
	text = "\n- ".join(mal)
	if len(data) == 0:
		bot.reply_to(message, f"You have no warnings in this group, {message.from_user.first_name}.")
	else:
		bot.reply_to(message, f"You have {len(data)} warnings in this group, {message.from_user.first_name}.Reasons:\n- {text}")

@bot.message_handler(commands=['promote'])
def promote_user(message):
	bot.send_chat_action(message.chat.id, "typing")
	if message.chat.type in ['private']:
		bot.reply_to(message, "This command works only in groups and channels.")
	else:
		try:
			get=bot.get_chat_member(message.chat.id,message.from_user.id)
			getadmin=bot.get_chat_member(message.chat.id,message.reply_to_message.from_user.id)
			getbot=bot.get_chat_member(message.chat.id,5044174928)
			if getbot.status in ['administrator']:
				if getbot.can_promote_members == True:
					if message.reply_to_message:
						if get.status in ['creator']:
							if getadmin.status in ['creator','administrator']:
								if message.reply_to_message.from_user.id == 5044174928:
									bot.reply_to(message, "I am admin,I needn't any promotes for now.")
								else:
									bot.reply_to(message,f"You needn't promote {message.reply_to_message.from_user.first_name},he is already an admin.")
							else:
								try:
									bot.reply_to(message, "User is being made to an admin...")
									bot.promote_chat_member(message.chat.id,message.reply_to_message.from_user.id,is_anonymous=False,can_manage_chat=True,can_post_messages=True,can_edit_messages=True,can_delete_messages=True,can_manage_video_chats=True,can_restrict_members=True,can_promote_members=False,can_change_info=True,can_invite_users=True,can_pin_messages=True,can_manage_topics=True)
									bot.send_message(message.chat.id, "User promoted to admin sucessfully...")
								except Exception as e:
									bot.send_message(1110913967, e)
						else:
							bot.send_message(message.chat.id,f"Only creators of {message.chat.title} can use this command.")
					else:
						bot.send_message(message.chat.id, "I can't promote anyone without reply.")
				else:
					bot.reply_to(message, "I haven't any permission for promoting users.I am admin,but you should allow the add new admins permission to promote users.")
			else:
				bot.reply_to(message, "I haven't any permission for this, To promote users you should make me admin.")
		except AttributeError:
			bot.reply_to(message, "Please reply someone...")
		
@bot.message_handler(commands=['demote'])
def demote_user(message):
	bot.send_chat_action(message.chat.id, "typing")
	if message.chat.type in ['private']:
		bot.reply_to(message, "This command works only in groups and channels.")
	else:
		get=bot.get_chat_member(message.chat.id,message.from_user.id)
		getbot=bot.get_chat_member(message.chat.id,5044174928)
		if getbot.status in ['administrator']:
			if getbot.can_promote_members == True:
				if message.reply_to_message:
					getadmin=bot.get_chat_member(message.chat.id,message.reply_to_message.from_user.id)
					if get.status in ['creator']:
						if getadmin.status not in ['creator','administrator']:
							bot.reply_to(message,f"You needn't demote {message.reply_to_message.from_user.first_name},He is already a user.")
						else:
							if message.reply_to_message.from_user.id == 5044174928:
								bot.reply_to(message, "I can't demote myself.Nice try!")
							else:
								try:
									bot.reply_to(message, "Admin is being made to a user again...")
									bot.promote_chat_member(message.chat.id,message.reply_to_message.from_user.id,is_anonymous=False,can_manage_chat=False,can_post_messages=False,can_edit_messages=False,can_delete_messages=False,can_manage_video_chats=False,can_restrict_members=False,can_promote_members=False,can_change_info=False,can_invite_users=False,can_pin_messages=False,can_manage_topics=False)
									bot.send_message(message.chat.id, "Admin demoted to user sucessfully...")
								except Exception as ex:
									if ex.description in ["Bad Request: can't remove chat owner"]:
										bot.send_message(message.from_user.id, f"You can't demote yourself as creator of {message.chat.title}.You can use transfer settings in group.")
									else:
										bot.send_message(1110913967, ex)
					else:
						bot.send_message(message.chat.id,f"Only creators of {message.chat.title} can use this command.")
				else:
					bot.send_message(message.chat.id,"I can't demote an admin without reply...")
			else:
				bot.reply_to(message, "I haven't any permission for demoting admins.I am admin,but you should allow the add new admins permission to demote admins.")
		else:
			bot.reply_to(message, "I am not an admin, first you should make me admin...")

@bot.message_handler(commands=['pin'])
def pin(message):
	bot.send_chat_action(message.chat.id, "typing")
	if message.chat.type in ['private']:
		bot.reply_to(message, "This command works only in groups and channels.")
	else:
		get=bot.get_chat_member(message.chat.id,message.from_user.id)
		getbot=bot.get_chat_member(message.chat.id, 5044174928)
		if getbot.status in ['administrator']:
			if getbot.can_pin_messages == True:
				if message.reply_to_message:
					if get.status in ['creator','administrator']:
						try:
							bot.reply_to(message,"Message is being pinned...")
							bot.pin_chat_message(message.chat.id,message.reply_to_message.id,disable_notification=False)
							bot.reply_to(message, "Message is pinned sucessfully!")
						except Exception as e:
							bot.send_message(1110913967, e)
					else:
						bot.reply_to(message, "You are not an admin to pin a message.")
				else:
					bot.reply_to(message, "I can't pin a message without reply...")
			else:
				bot.reply_to(message, "I haven't any permission for pinning messages.I am admin,but you should allow the pin messages permission to pin messages.")
		else:
			bot.reply_to(message, "I haven't any permission for this, To pin messages you should make me admin.")
				
@bot.message_handler(commands=['unpin'])
def unpin(message):
	bot.send_chat_action(message.chat.id, "typing")
	if message.chat.type in ['private']:
		bot.reply_to(message, "This command works only in groups and channels.")
	else:
		get = bot.get_chat_member(message.chat.id,message.from_user.id)
		getbot = bot.get_chat_member(message.chat.id, 5044174928)
		if getbot.status in ['administrator']:
			if getbot.can_pin_messages == True:
				if message.reply_to_message:
					if get.status in ['creator','administrator']:
						try:
							bot.reply_to(message,"Message is being unpinned...")
							bot.unpin_chat_message(message.chat.id,message.reply_to_message.id)
							bot.reply_to(message, "Message is unpinned sucessfully!")
						except Exception as e:
							bot.send_message(1110913967, e)
					else:
						bot.reply_to(message, "You are not an admin to unpin a message.")
				else:
					bot.reply_to(message, "I can't unpin a message without reply...")
			else:
				bot.reply_to(message, "I haven't any permission for unpinning messages.I am admin,but you should allow the pin messages permission to unpin messages.")
		else:
			bot.reply_to(message, "I haven't any permission for this, To unpin messages you should make me admin.")
			
@bot.message_handler(commands=['resign'])
def resign_user(message):
	bot.send_chat_action(message.chat.id, "typing")
	if message.chat.type in ['private']:
		bot.reply_to(message, "This command works only in groups and channels.")
	else:
		get = bot.get_chat_member(message.chat.id, message.from_user.id)
		getbot = bot.get_chat_member(message.chat.id, 5044174928)
		if getbot.status in ['administrator']:
			if getbot.can_promote_members == True:
				if get.status in ['administrator']:
					resignmark = types.ReplyKeyboardMarkup(resize_keyboard = True)
					
					resigner = types.KeyboardButton("Demote me ❌")
					
					resignmark.add(resigner)
					bot.reply_to(message, "Attention: Before clicking this button, I would like to remind you that there is no turning back from here.\nAnd if you resign as admin, only the creator has the authority to bring him back, not you.\nIt's still not too late, if you want to stay as administrator,you can return from turning point with not pressing the button.", reply_markup=resignmark)
				elif get.status in ['creator']:
					bot.reply_to(message,  f"You are the creator of {message.chat.title},{message.from_user.first_name}, you can't demote yourself.")
				else:
					bot.reply_to(message, "You are member,you needn't resign yourself.")
			else:
				bot.reply_to(message, "I haven't any permission for signing documents.I am admin,but you should allow the add new admins permission to sign demote admin documents.")
		else:
			bot.reply_to(message, "I haven't any permission for this, To signing documents you should make me admin.")
			
@bot.message_handler(commands=['set'])
def set(message):
	bot.send_chat_action(message.chat.id, "typing")
	if message.chat.type in ['private']:
		bot.reply_to(message, "This command works only in groups and supergroups")
	else:
		get = bot.get_chat_member(message.chat.id, message.from_user.id)
		getbot = bot.get_chat_member(message.chat.id, 5044174928)
		if getbot.status in ['administrator']:
			if getbot.can_change_info == True:
				if get.status in ['creator', 'administrator']:
					texts = message.text.split(" ")
					if len(texts) > 2:
						leng = len(texts)
						object = texts[1]
						des = " ".join(texts[2: leng])
						if object in ['description', 'Description']:
							if len(des) > 255:
								bot.reply_to(message, "Warning: Your description has more than 255 characters.More than 255 characters is not supported in Bot API 6.7.The bot will set the description its first 255 characters.")
							else:
								description = des
								bot.set_chat_description(message.chat.id, description)
								bot.send_message(message.chat.id, f"Success! {message.chat.type} description updated sucessfully!")
						elif object in ['title', 'Title']:
							if len(des) > 255:
								bot.reply_to(message, "Warning: Your title has more than 255 characters.More than 255 characters is not supported in Bot API 6.7.")
							else:
								try:
									bot.set_chat_title(message.chat.id, des)
									bot.send_message(message.chat.id, f"Success! {message.chat.type} title updated successfully!")
								except Exception as e:
									bot.send_message(1110913967, e)
						elif object in ['warn_limit', "Warn_limit"]:
							try:
								des = int(texts[2])
								try:
									if texts[3] in ['mute', 'Mute', 'ban', 'Ban']:
										punish = texts[3]
										until = texts[4]
										if until[len(until) - 1] in ['m']:
											if until[0: len(until) - 1].isdigit() == True:
												outlaw = int(until[0: len(until) - 1]) * 60
												_response = f" {until[0: len(until) - 1]} minutes"
											else:
												bot.reply_to(message, "You don't know the documentation of /warn command well...\nRead the documentations via /help.")
										elif until[len(until) - 1] in ['h']:
											if until[0: len(until) - 1].isdigit() == True:
												outlaw = int(until[0: len(until) - 1]) * 3600
												_response = f" {until[0: len(until) - 1]} hours"
											else:
												bot.reply_to(message, "You don't know the documentation of /warn command well...\nRead the documentations via /help.")
										elif until[len(until) - 1] in ['d']:
											if until[0: len(until) - 1].isdigit() == True:
												outlaw = int(until[0: len(until) - 1]) * 86400
												_response = f" {until[0: len(until) - 1]} days"
											else:
												bot.reply_to(message, "You don't know the documentation of /warn command well...\nRead the documentations via /help.")
										elif until[len(until) - 1] in ['w']:
											if until[0: len(until) - 1].isdigit() == True:
												outlaw = int(until[0: len(until) - 1]) * 604800
												_response = f" {until[0: len(until) - 1]} weeks"
											else:
												bot.reply_to(message, "You don't know the documentation of /warn command well...\nRead the documentations via /help.")
										elif until[len(until) - 1] in ['M']:
											if until[0: len(until) - 1].isdigit() == True:
												outlaw = int(until[0: len(until) - 1]) * 2592000
												_response = f" {until[0: len(until) - 1]} months"
											else:
												bot.reply_to(message, "You don't know the documentation of /warn command well...\nRead the documentations via /help.")
										else:
											outlaw = 1
											_response = "ever"
									else:
										bot.send_message(message.chat.id, "Wrong punishment selected.There is only 2 punishments (mute and ban) available for now.")
										punish = None
								except IndexError:
									bot.send_message(message.chat.id, "Warning: No punishment selected.\nIf you don't put a warn limit, it'll be useless for group.Please set a punishment...")
									punish = None
								file = sqlite3.connect("limits.db")
								cursor = file.cursor()
								cursor.execute("CREATE TABLE IF NOT EXISTS limits (chatid INT, warn_limit INT, punishment TEXT, untiltime INT, timer TEXT)")
								sqlitedat = "SELECT * FROM limits WHERE chatid = ?"
								examine = [message.chat.id]
								cursor.execute(sqlitedat, examine)
								data = cursor.fetchall()
								if not data:
									cursor.execute("INSERT INTO limits(chatid, warn_limit, punishment, untiltime, timer) VALUES(?, ?, ?, ?, ?)", [message.chat.id, des, punish, outlaw, _response])
								else:
									sql_database = "UPDATE limits SET warn_limit = ?, punishment = ?, untiltime = ?, timer = ? WHERE chatid = ?"
									examp = [des, punish, outlaw, _response, message.chat.id]
									cursor.execute(sql_database, examp)
								file.commit()
								file.close()
								bot.reply_to(message, f"Warn limit set to {des}, and punishment set to {punish} for{_response} successfully!")
							except ValueError:
								bot.send_message(message.chat.id, "Warn limit must be a number, not other types.")
						else:
							bot.send_message(message.chat.id, "Not such an object like this in group info...")
					else:
						bot.send_message(message.chat.id, "Please use command its right form.And use /help command in private chat.")
				else:
					bot.send_message(message.chat.id, "You are not an admin to set a group info.")
			else:
				bot.send_message(message.chat.id, "I haven't any permission to change group info.I am admin, but if you want I change the group info, allow me Can Change Group Info permission.")
		else:
			bot.send_message(message.chat.id, f"I am not an admin in {message.chat.title}.To use this command I should be admin of this group.")


@bot.message_handler(func = lambda message: message.text == "Demote me ❌")
def demotehandler(message):
	try:
		bot.promote_chat_member(message.chat.id,message.from_user.id,is_anonymous=False,can_manage_chat=False,can_post_messages=False,can_edit_messages=False,can_delete_messages=False,can_manage_video_chats=False,can_restrict_members=False,can_promote_members=False,can_change_info=False,can_invite_users=False,can_pin_messages=False,can_manage_topics=False)
		bot.send_chat_action(message.chat.id, "typing")
		bot.send_message(message.from_user.id, f"Hope it is good choice for you {message.from_user.first_name}.You are now an ordinaty member of {message.chat.title}...")
	except ApiTelegramException as ex:
		if ex.description in ["Forbidden: bot was blocked by the user"]:
			pass
		elif ex.description in ["Bad Request: can't remove chat owner"]:
			bot.send_chat_action(message.from_user.id, "typing")
			bot.send_message(message.from_user.id, f"You can't demote yourself as creator of {message.chat.title}.You can use transfer settings in group.")
		else:
			bot.send_message(1110913967, ex)

@bot.message_handler(func = lambda message: message.text == 'Info about me 🤖')
def infoser(message):
	bot.send_chat_action(message.chat.id, "typing")
	bot.send_message(message.chat.id, "Name: Banner\nCurrent Version: 2.1\nLast Updated: 7 August 2023 (30,65 kB update size)\nDeveloped with: Python 3.9.7\nDeveloper: </return> (@Qarvos)\n\nv2.1 (C)Copyright 2021-2023, MIT License.")
	
print("Bot is running without errors")

bot.infinity_polling()