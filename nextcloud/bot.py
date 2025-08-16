
import pyrogram
from pyrogram import idle
from config import Config
# IMPORTS PARA PYINSTALLER
import requests
import aiohttp
import lxml
import fake_useragent
import bs4
import tqdm
import tqdm.contrib.telegram
import Crypto.Cipher
from Crypto.Cipher import AES
from nextcloud import NextCloud

if __name__ == "__main__":
    api_id = Config.API_ID
    api_hash = Config.API_HASH
    bot = Config.BOT
    plugins = dict(
        root="plugins"
    )

    app = pyrogram.Client(
       "nxc_cloudbot",
        api_id=api_id,
        api_hash=api_hash,
        bot_token=bot,
        workers=6,
        plugins=plugins
    )

    app.run()
