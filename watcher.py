import discord
from better_profanity import profanity
import joblib
from BotToken import TOKEN


model_path = r"C:\Users\HP\Documents\Watcher\profanity_model.pkl"
model = joblib.load(model_path)

tfidf = model.named_steps['tfidf']

hate_speech_words = ["isaac", "manav",   
    "nigger", "nigga", "chink", "gook", "spic", "wetback", "kike", "paki", "raghead", "dothead",
    "sandnigger", "redskin", "coon", "beaner", "gypsy", "towelhead", "cholo", "honky", "cracker",
    "jap", "oriental", "slope", "pakki", "wog", "skid", "boong", "bantu", "mick", "paddy",

    
    "bitch", "cunt", "fag", "faggot", "dyke", "tranny", "queer", "slut", "whore", "homo", "pansy",
    "fruitcake", "sissy", "twat", "trollop", "cumslut", "cockslut", "dickwad",

    
    "retard", "retarded", "cripple", "lame", "spaz", "psycho", "schizo", "insane", "crazy", "dumbass",
    "idiot", "moron", "imbecile", "mental", "mongoloid", "autistic", "deaf", "dumb",

    
    "christ-killer", "mooslim", "jew", "shitskin", "towelhead", "camel jockey", "raghead", "kike",
    "papist", "heathen", "infidel", "muhammedan", "jewboy", "jewess", "goy", "goyim", "unbeliever",
    "heretic", "blasphemer", "pagan", "sectarian",

   
    "chutiya", "madarchod", "bhenchod", "gandu", "harami", "kothi", "bakchod", "kutta", "bhosdike",
    "lodu", "ghanta", "chut", "bhen", "gandu", "bhadwa", "saala", "behenji", "gaddar", "chakka",
    "bhains","mkccc","kallu", "gandu", "kamina", "nathuram", "chinki", "bhens", "mohar", "chacha","lassi","bc","mc","bkl","loda","gandwa","chudakkad","randi","rand",

    
    "dago", "wop", "guinea", "gook", "zebra", "spade", "gook", "paki", "chink", "slope", "skull",
    "coon", "greaseball", "limey", "dumbass" ,"on", "greaseball", "frog", "limey", "dumbass"
]


intents = discord.Intents.default()
intents.messages = True
intents.message_content = True  
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    
    if any(word in message.content.lower() for word in hate_speech_words):
        print(f"Offensive language detected in the message: {message.content}")
        try:
            await message.delete()
            warning_message = f"{message.author.mention}, your message contained inappropriate language and has been deleted."
            await message.channel.send(warning_message)
        except discord.Forbidden as e:
            print(f"Permission error: {e}")
        except discord.HTTPException as e:
            print(f"HTTP error: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")
        return

   
    try:
        prediction = model.predict([message.content])[0]  

        if prediction == 0: 
            print(f"Hate speech detected in the message: {message.content}")
            await message.delete()
            warning_message = f"{message.author.mention}, your message contained hate speech and has been deleted."
            await message.channel.send(warning_message)
        elif prediction == 1:  
            print(f"Offensive language detected in the message: {message.content}")
            await message.delete()
            warning_message = f"{message.author.mention}, your message contained offensive language and has been deleted."
            await message.channel.send(warning_message)
        else:
            print(f"Neither hate speech nor offensive language detected in the message: {message.content}")
    except Exception as e:
        print(f"An error occurred during prediction: {e}")


client.run(TOKEN)
