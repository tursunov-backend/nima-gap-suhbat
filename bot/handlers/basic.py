from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
from telegram.ext import CallbackContext


def main_menu():
    return ReplyKeyboardMarkup(
        [
            [
                KeyboardButton(
                    "🛍 Buyurtma Berish", web_app=WebAppInfo(url="https://uzum.uz")
                )
            ],
            ["📦 Buyurtmalarim", "⚙️ Sozlamalar"],
            ["ℹ️ Biz haqimizda", "✍️ Fikr qoldirish"],
        ],
        resize_keyboard=True,
    )


def language_menu():
    return ReplyKeyboardMarkup(
        [
            ["🇺🇿 O'zbekcha", "🇷🇺 Русский"],
            ["🇺🇸 English"],
        ],
        resize_keyboard=True,
    )


def language_menu_with_back():
    return ReplyKeyboardMarkup(
        [
            ["🇺🇿 O'zbekcha", "🇷🇺 Русский"],
            ["🇺🇸 English"],
            ["⬅️ Orqaga"],
        ],
        resize_keyboard=True,
    )


def phone_menu():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("📱 Mening raqamim", request_contact=True)]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def phone_menu_with_back():
    return ReplyKeyboardMarkup(
        [
            [KeyboardButton("📱 Mening raqamim", request_contact=True)],
            ["⬅️ Orqaga"],
        ],
        resize_keyboard=True,
    )


def start_command(update: Update, context: CallbackContext):
    context.user_data["waiting_comment"] = False

    if context.user_data.get("registered"):
        update.message.reply_text(
            f"Assalomu alaykum {update.effective_user.first_name}",
            reply_markup=main_menu(),
        )
    else:
        update.message.reply_text("🌐 Tilni tanlang", reply_markup=language_menu())


def contact_handler(update: Update, context: CallbackContext):
    context.user_data["registered"] = True
    update.message.reply_text(
        "✅ Ro'yxatdan o'tish muvaffaqiyatli yakunlandi", reply_markup=main_menu()
    )


def show_comment_info(update: Update, context: CallbackContext):
    context.user_data["waiting_comment"] = True
    update.message.reply_text(
        "Buyurtma berish uchun asosiy menyudagi\n"
        "“Buyurtma” tugmasidan foydalaning.\n\n"
        "Biz sizning fikr-mulohazalaringizni juda qadrlaymiz!\n"
        "Buyurtma berganingizdan so'ng, o'z fikr va\n"
        "mulohazalaringizni shu yerda qoldirishingiz mumkin",
        reply_markup=ReplyKeyboardMarkup([["⬅️ Orqaga"]], resize_keyboard=True),
    )


def text_handler(update: Update, context: CallbackContext):
    text = update.message.text

    if context.user_data.get("waiting_comment"):
        if text == "⬅️ Orqaga":
            context.user_data["waiting_comment"] = False
            update.message.reply_text("🏠 Asosiy menyu", reply_markup=main_menu())
        else:
            context.user_data["waiting_comment"] = False
            update.message.reply_text(
                "Fikr qoldirganingiz uchun rahmat!", reply_markup=main_menu()
            )
        return

    if text in ["🇺🇿 O'zbekcha", "🇷🇺 Русский", "🇺🇸 English"]:
        context.user_data["lang"] = text
        if not context.user_data.get("registered"):
            update.message.reply_text(
                "📞 Iltimos, telefon raqamingizni yuboring", reply_markup=phone_menu()
            )
        else:
            update.message.reply_text(
                "✅ Til muvaffaqiyatli o'zgartirildi", reply_markup=main_menu()
            )
        return

    if text == "✍️ Fikr qoldirish":
        show_comment_info(update, context)
        return

    if text == "📦 Buyurtmalarim":
        update.message.reply_text("📦 Sizda hali buyurtma yo'q")
        return

    if text == "⚙️ Sozlamalar":
        update.message.reply_text(
            "⚙️ Sozlamalar bo'limi",
            reply_markup=ReplyKeyboardMarkup(
                [
                    ["🌐 Tilni o'zgartirish"],
                    ["📱 Telefon raqamni o'zgartirish"],
                    ["⬅️ Orqaga"],
                ],
                resize_keyboard=True,
            ),
        )
        return

    if text == "ℹ️ Biz haqimizda":
        update.message.reply_text(
            "Shu yerda joylashganmiz\n📧 Email: Donitursunov98@gmail.com"
        )
        return

    if text == "🌐 Tilni o'zgartirish":
        update.message.reply_text(
            "🌐 Tilni tanlang", reply_markup=language_menu_with_back()
        )
        return

    if text == "📱 Telefon raqamni o'zgartirish":
        update.message.reply_text(
            "📱 Yangi telefon raqamingizni yuboring",
            reply_markup=phone_menu_with_back(),
        )
        return

    if text == "⬅️ Orqaga":
        update.message.reply_text("🏠 Asosiy menyu", reply_markup=main_menu())
        return

    update.message.reply_text(
        "Xabaringiz uchun tashakkur, imkon qadar tezroq siz bilan bog'lanamiz."
    )
