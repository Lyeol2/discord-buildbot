
import discord


# token register

tokenFile = open('token', 'r')

tokenKey = tokenFile.readline()
tokenKey = tokenKey.strip('\n')


intents = discord.Intents.all()

# discord bot
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')
        
print("Read Token : " + tokenKey)
client.run(tokenKey)
