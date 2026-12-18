# Yu-Gi-Fly Bot Telegram Bot
# Copyright (C) 2026 Alexelgt

# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.

# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.

# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

from telegram.ext import Application, MessageHandler, filters

from yugiflybot import config, handleusermessage
from yugiflybot.classes import CustomAIORateLimiter
from yugiflybot.regex import ANIMATION_PHOTOS_TEXT_REGEX, CARDS_TEXT_REGEX, FLY_GROUPS_REGEX

# === Bot initial set up === #
application = (
    Application.builder()
    .token(config.BOT_TOKEN)
    .rate_limiter(CustomAIORateLimiter(overall_max_rate=0, max_retries=1))
    .connect_timeout(20)
    .get_updates_connect_timeout(20)
    .read_timeout(30)
    .write_timeout(30)
    .get_updates_read_timeout(30)
    .get_updates_write_timeout(30)
    .pool_timeout(5)
    .concurrent_updates(256)
    .connection_pool_size(256)
    .build()
)

# ==== Message handlers ==== #
application.add_handler(
    MessageHandler(
        callback=handleusermessage.check_cards_text,
        filters=filters.TEXT
        & (filters.Regex(CARDS_TEXT_REGEX) | filters.Regex(FLY_GROUPS_REGEX))
        & filters.UpdateType.MESSAGE
        & filters.ChatType.GROUPS,
        block=False,
    )
)

application.add_handler(
    MessageHandler(
        callback=handleusermessage.check_animations_photos_text,
        filters=filters.TEXT
        & filters.Regex(ANIMATION_PHOTOS_TEXT_REGEX)
        & filters.UpdateType.MESSAGE
        & filters.ChatType.GROUPS,
        block=False,
    )
)

application.add_handler(
    MessageHandler(
        callback=handleusermessage.sticker_info,
        filters=filters.Sticker.ALL
        & filters.ChatType.PRIVATE
        & filters.User(user_id=config.CREATOR_ID),
        block=False,
    )
)

application.add_handler(
    MessageHandler(
        callback=handleusermessage.animation_info,
        filters=filters.ANIMATION
        & filters.ChatType.PRIVATE
        & filters.User(user_id=config.CREATOR_ID),
        block=False,
    )
)
# == Message handlers == #

print("Bot started")
application.run_polling()
