import os 
import discord
from dotenv import load_dotenv
from google import genai

load_dotenv()
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
#load hidden keys from .env

ai_client = genai.Client(api_key=GEMINI_API_KEY)
#initialise gemini client

intents = discord.Intents.default()
intents.message_content =True
client = discord.Client(intents=intents)
#dc bot perms(intents)

@client.event
async def on_ready():
    print(f"bot online , logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return
#prevent self talk

    #respond on @mention
    if client.user in message.mentions:
        user_text = message.content.replace(f"<@{client.user.id}>", "").strip()
        #strip the mention from text so the ai on see actual question

    if user_text:
        try:
            #send the text to gemini 3.5 flash
            response = ai_client.models.generate_content(
                model="gemini-3.5-flash",
                contents=user_text
            )
            await message.reply(response.text)
        except Exception as e:
            await message.reply("whoop, ran into processing that")
            print(e)
            

client.run(DISCORD_TOKEN)
#wake the bot up





