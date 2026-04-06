from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


inline_murkup = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Toshkent", callback_data="Tashkent"),
            InlineKeyboardButton(text="Sirdaryo", callback_data="Sirdaryo"),
            InlineKeyboardButton(text="Jizzax", callback_data="Fizzax"),
            InlineKeyboardButton(text="Samarqand", callback_data="Samarqand")
            

         ],
         [
            InlineKeyboardButton(text="Navoyi", callback_data="Navoyi"),
            InlineKeyboardButton(text="Buxoro", callback_data="Buxoro"),
            InlineKeyboardButton(text="Xorazim", callback_data="Xorazim"),
            InlineKeyboardButton(text="Qoraqalpog'iston", callback_data="Qoraqalpog'iston")
            

         ],
         [
            InlineKeyboardButton(text="Qashqadaryo", callback_data="Qashqadaryo"),
            InlineKeyboardButton(text="Surxandaryo", callback_data="Surxandaryo"),
            InlineKeyboardButton(text="Farg'ona", callback_data="Farg'ona"),
            InlineKeyboardButton(text="Namangan", callback_data="Namangan"),
            InlineKeyboardButton(text="Andijon", callback_data="Andijon")

            

         ]
         
    ]
)