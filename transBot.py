from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
from googletrans import Translator

TOKEN = "8979948614:AAGEvOGkPlA6GTkGcfkXqSGh3RhNzmJMJoo"
translator = Translator()


async def the_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "​ស្វាគមន៍បងប្អូនមកកាន់ KhTranslatorBot ដែលជា bot បកប្រែភាសាផ្សេងៗមកជាភាសាខ្មែរ និងភាសាអង់គ្លេស។ \n" \
        "សូមចុច​ ឬវាយ​ស្គ្រីប /help ដើម្បីមើលបញ្ជីពាក្យបញ្ជាដែលអាចប្រើប្រាស់បាន។"
    )



async def the_help(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "ពាក្យបញ្ជាដែលអាចប្រើបានមាន:\n/translate_to_kh - បញ្ចូលអត្ថបទដែលអ្នកចង់បកប្រែទៅជាភាសាខ្មែរ\n/translate_to_en - បញ្ចូលអត្ថបទដែលអ្នកចង់បកប្រែទៅជាភាសាអង់គ្លេស\n/help - បង្ហាញបញ្ជីពាក្យបញ្ជា​\n/tellTheTrue - បង្ហាញសារពិសេស"
    )

async def tellTheTrue(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "I love you"
    )

async def translate_to_kh(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data["translation_target"] = "km"
    await update.message.reply_text("សូមបញ្ចូលអត្ថបទដែលបងប្អូនចង់បកប្រែទៅជាភាសាខ្មែរ។")


async def the_translate_to_kh(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text
    result = translator.translate(text, dest='km', src='auto')
    await update.message.reply_text(
        f"លទ្ធផលនៃការបកប្រែ: {result.text}\nភាសាដើម: {result.src}"
    )

async def translate_to_en(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data["translation_target"] = "en"
    await update.message.reply_text("សូមបញ្ចូលអត្ថបទដែលបងប្អូនចង់បកប្រែទៅជាភាសាអង់គ្លេស។")

async def the_translate_to_en(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text
    result = translator.translate(text, dest='en', src='auto')
    await update.message.reply_text(
        f"លទ្ធផលនៃការបកប្រែ: {result.text}\nភាសាដើម: {result.src}"
    )

async def translate_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    target = context.user_data.pop("translation_target", None)
    if target == "km":
        await the_translate_to_kh(update, context)
    elif target == "en":
        await the_translate_to_en(update, context)
    else:
        await unknown_text(update, context)


async def unknown_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        f"សុំទោស, '{update.message.text}' គឺជាពាក្យបញ្ជាដែលមិនត្រឹមត្រូវ។ សូមប្រើ /help ដើម្បីមើលបញ្ជីពាក្យបញ្ជា។"
    )


async def unknown_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "សុំទោស, ខ្ញុំមិនអាចយល់ចំពោះអត្ថបទនោះទេ។ សូមប្រើ /help ដើម្បីមើលបញ្ជីពាក្យបញ្ជាដែលអាចប្រើប្រាស់បាន។"
    )


def main() -> None:
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", the_start))
    app.add_handler(CommandHandler("help", the_help))
    app.add_handler(CommandHandler("tellTheTrue", tellTheTrue))
    app.add_handler(CommandHandler("translate_to_kh", translate_to_kh))
    app.add_handler(CommandHandler("translate_to_en", translate_to_en))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate_text))
    
    app.add_handler(MessageHandler(filters.COMMAND, unknown_command))

    app.run_polling(allowed_updates=Update.ALL_TYPES)
