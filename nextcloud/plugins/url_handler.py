from pyrogram import Client, filters
from pyrogram.types import Message
import requests
from help.adds import clean_name

# Detecta el tipo de archivo y lo envía al chat
@Client.on_message(filters.regex(r'https?://\S+') & filters.private)
async def handle_url(client: Client, message: Message):
    url = message.text.strip()
    try:
        response = requests.head(url, allow_redirects=True)
        content_type = response.headers.get('content-type', '')
        # Descarga el archivo
        file_response = requests.get(url, stream=True)
        filename = url.split('/')[-1]
        filename = await clean_name(filename)
        with open(filename, 'wb') as f:
            for chunk in file_response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        # Envía según el tipo
        if 'video' in content_type:
            await client.send_video(message.chat.id, video=filename)
        elif 'image' in content_type:
            await client.send_photo(message.chat.id, photo=filename)
        else:
            await client.send_document(message.chat.id, document=filename)
    except Exception as e:
        await message.reply(f'Error al procesar el enlace: {e}')
