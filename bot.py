
from rubpy import BotClient
from rubpy.bot import filters
import random

TOKEN = "DDDJJF0OLOOTQUKATKXZADAYEJKQYWZOOQWFIQRAGLQLAFICOXYVZRVVMLBPKYND"
bot = BotClient(TOKEN)

players = []
scores = {}
turn = 0
game_started = False
registration_open = False
current_question = None
registration_message_id = None
manager_id = None

truths = [
    "بهترین خاطره زندگیت چیه؟",
    "بزرگ‌ترین آرزوت چیه؟",
    "بهترین دوستت کیه؟",
    "از چه چیزی بیشتر می‌ترسی؟",
    "بهترین بازی مورد علاقت چیه؟",
    "خنده‌دارترین اتفاق زندگیت چی بوده؟",
    "اگه نامرئی می‌شدی چیکار می‌کردی؟",
    "دوست داری به کدوم کشور سفر کنی؟",
    "غذای مورد علاقت چیه؟",
    "بهترین فیلمی که دیدی چیه؟",
    "چه استعدادی داری؟",
    "بزرگ‌ترین هدفت چیه؟",
    "چه چیزی خوشحالت می‌کنه؟",
    "کدوم فصل رو بیشتر دوست داری؟",
    "بهترین هدیه‌ای که گرفتی چی بوده؟",
    "چه شغلی رو دوست داری؟",
    "از چه چیزی بدت میاد؟",
    "دوست داری با چه فرد مشهوری ملاقات کنی؟",
    "بهترین روز زندگیت کدوم بوده؟",
    "چه ورزشی رو دوست داری؟",
    "بازی آنلاین مورد علاقت چیه؟",
    "چه آهنگی رو زیاد گوش می‌دی؟",
    "اگه یک قدرت داشتی چی انتخاب می‌کردی؟",
    "چه چیزی بهت انگیزه می‌ده؟",
    "بزرگ‌ترین موفقیتت چی بوده؟",
    "چه چیزی رو دوست داری یاد بگیری؟",
    "کدوم حیوان رو دوست داری؟",
    "اگه یک میلیون پول داشتی چیکار می‌کردی؟",
    "چه خاطره‌ای رو هیچ‌وقت فراموش نمی‌کنی؟",
    "بهترین ویژگی دوستت چیه؟",
    "چه چیزی عصبانیت می‌کنه؟",
    "دوست داری در آینده کجا زندگی کنی؟",
    "چه غذایی رو اصلاً دوست نداری؟",
    "اگه یک روز جای معلمت بودی چیکار می‌کردی؟",
    "چه کتابی رو دوست داری؟",
    "بهترین انیمیشن مورد علاقت چیه؟",
    "چه چیزی تو رو می‌ترسونه؟",
    "اگه می‌تونستی زمان رو متوقف کنی چیکار می‌کردی؟",
    "چه چیزی رو زود یاد می‌گیری؟",
    "دوست داری چه چیزی اختراع کنی؟",
    "بهترین نصیحتی که شنیدی چی بوده؟",
    "کدوم شخصیت کارتونی رو دوست داری؟",
    "اگه یک روز آزاد داشتی چیکار می‌کردی؟",
    "چه چیزی باعث خنده‌ات می‌شه؟",
    "دوست داری چه مهارتی داشته باشی؟",
    "بهترین خاطره مدرسه‌ات چیه؟",
    "کدوم شهر ایران رو دوست داری؟",
    "چه چیزی رو بیشتر از همه ارزشمند می‌دونی؟",
    "اگه می‌تونستی یک آرزو برای دنیا کنی چی بود؟",
    "از چه چیزی بیشتر به خودت افتخار می‌کنی؟"
]

dares = [
    "یک جوک تعریف کن.",
    "با سه ایموجی حالت رو توصیف کن.",
    "یک شعر کوتاه بخون.",
    "اسم پنج میوه رو بگو.",
    "یک جمله خنده‌دار بساز.",
    "یک معما برای گروه بگو.",
    "اسم خودت رو برعکس بنویس.",
    "سه کشور نام ببر.",
    "یک داستان دو خطی بساز.",
    "یک ضرب‌المثل بگو.",
    "اسم پنج رنگ رو بگو.",
    "یک شخصیت کارتونی معرفی کن.",
    "یک جمله انگیزشی بنویس.",
    "با کلمه ربات جمله بساز.",
    "سه بازی کامپیوتری نام ببر.",
    "یک چیستان مطرح کن.",
    "یک خاطره بامزه تعریف کن.",
    "یک جمله فقط با ایموجی بنویس.",
    "اسم پنج حیوان رو بگو.",
    "یک شعر از خودت بساز.",
    "یک سؤال اطلاعات عمومی بپرس.",
    "اسم سه غذای ایرانی رو بگو.",
    "یک جمله بدون حرف الف بساز.",
    "یک لقب خنده‌دار برای خودت انتخاب کن.",
    "سه ورزش نام ببر.",
    "یک داستان با کلمات سیب و ماشین بساز.",
    "اسم پنج وسیله مدرسه رو بگو.",
    "یک جمله با کلمه فضایی بساز.",
    "یک معمای ریاضی ساده مطرح کن.",
    "اسم سه فیلم رو بگو.",
    "یک جمله با پنج کلمه تصادفی بساز.",
    "یک لطیفه کوتاه تعریف کن.",
    "اسم سه کشور اروپایی رو بگو.",
    "یک سؤال سخت از گروه بپرس.",
    "یک جمله درباره دوستی بنویس.",
    "اسم پنج شغل رو بگو.",
    "یک داستان درباره یک ربات بساز.",
    "سه رنگ پرچم ایران رو بگو.",
    "یک جمله با کلمه اژدها بساز.",
    "اسم سه شخصیت بازی رو بگو.",
    "یک معمای بامزه بگو.",
    "یک جمله درباره آینده بنویس.",
    "اسم پنج وسیله خانه رو بگو.",
    "یک جمله با کلمه باران بساز.",
    "سه حیوان دریایی نام ببر.",
    "یک داستان خیلی کوتاه تعریف کن.",
    "یک سؤال جالب از بازیکن بعدی بپرس.",
    "اسم پنج خوراکی رو بگو.",
    "یک جمله خنده‌دار درباره مدرسه بساز.",
    "یک آرزوی خوب برای گروه بنویس."
]


def get_sender(msg):
    return getattr(msg, "sender_id", None)


def get_message_id(result):
    mid = getattr(result, "message_id", None)
    if isinstance(mid, str):
        return mid
    return getattr(mid, "message_id", None)


def is_manager(user_id):
    return user_id == manager_id


@bot.on_update(filters.group)
async def game(client, update):
    global players, scores, turn
    global game_started, registration_open
    global current_question
    global registration_message_id
    global manager_id

    msg = update.new_message

    if not msg or not msg.text:
        return

    chat = update.chat_id
    txt = msg.text.strip()
    user_id = get_sender(msg)

    if not user_id:
        return

    # شروع بازی
    if txt == "شروع بازی":
        if game_started or registration_open:
            await client.send_message(
                chat, "⚠️ یک مسابقه در حال برگزاری است."
            )
            return

        players = []
        scores = {}
        turn = 0
        current_question = None
        game_started = False
        registration_open = True
        manager_id = user_id

        sent = await client.send_message(
            chat,
            "🎮 مسابقه حقیقت یا جرئت شروع شد!\n\n"
            "برای ورود به مسابقه:\n"
            "روی همین پیام ریپلای بزن و بنویس:\n"
            "ورود"
        )

        registration_message_id = get_message_id(sent)

        if not registration_message_id:
            registration_open = False
            await client.send_message(
                chat,
                "❌ شناسه پیام ثبت‌نام دریافت نشد."
            )
        return

    # ورود با ریپلای
    if txt == "ورود" and registration_open:
        reply_id = getattr(msg, "reply_to_message_id", None)

        if reply_id != registration_message_id:
            return

        if user_id in players:
            await client.send_message(
                chat, "شما قبلاً ثبت‌نام کرده‌اید."
            )
            return

        players.append(user_id)
        scores[user_id] = 0

        await client.send_message(
            chat,
            f"✅ یک بازیکن وارد مسابقه شد!\n"
            f"شناسه: {user_id}\n"
            f"👥 تعداد شرکت‌کنندگان: {len(players)}"
        )
        return

    # بستن ثبت‌نام
    if txt == "بستن ثبت‌نام":
        if not is_manager(user_id):
            return

        if not registration_open:
            return

        if len(players) < 2:
            await client.send_message(
                chat, "حداقل دو نفر باید ثبت‌نام کنند."
            )
            return

        registration_open = False
        game_started = True
        turn = 0

        await client.send_message(
            chat,
            f"🔒 ثبت‌نام بسته شد!\n"
            f"تعداد بازیکنان: {len(players)}\n"
            f"🎯 نوبت اول: {players[turn]}\n"
            "حقیقت یا جرئت؟"
        )
        return

    # فهرست شرکت‌کنندگان
    if txt == "شرکت‌کنندگان":
        result = "\n".join(
            f"{i+1}. {p}" for i, p in enumerate(players)
        )
        await client.send_message(
            chat,
            "👥 شرکت‌کنندگان:\n" +
            (result or "هنوز کسی ثبت‌نام نکرده.")
        )
        return

    # نمایش نوبت
    if txt == "نوبت":
        if game_started:
            await client.send_message(
                chat, f"🎯 نوبت بازیکن: {players[turn]}"
            )
        return

    # نمایش امتیاز
    if txt == "امتیاز":
        result = "\n".join(
            f"{p}: {scores[p]} امتیاز" for p in players
        )
        await client.send_message(
            chat,
            "🏆 امتیازها:\n" +
            (result or "هنوز امتیازی ثبت نشده.")
        )
        return

    # انتخاب حقیقت یا جرئت
    if txt in ["حقیقت", "جرئت"] and game_started:
        if user_id != players[turn]:
            await client.send_message(
                chat, "⛔ هنوز نوبت شما نیست."
            )
            return

        if current_question is not None:
            await client.send_message(
                chat, "اول سؤال فعلی رو تمام کن."
            )
            return

        current_question = random.choice(
            truths if txt == "حقیقت" else dares
        )

        await client.send_message(
            chat,
            f"🎯 نوبت: {user_id}\n\n"
            f"{txt}: {current_question}\n\n"
            "بعد از پاسخ بنویس:\n"
            "انجام شد یا رد می‌کنم"
        )
        return

    # پاسخ بازیکن
    if txt in ["انجام شد", "رد می‌کنم"] and game_started:
        if current_question is None:
            return

        if user_id != players[turn]:
            await client.send_message(
                chat, "⛔ فقط بازیکن نوبت‌دار می‌تواند پاسخ بدهد."
            )
            return

        if txt == "انجام شد":
            scores[user_id] += 1
            await client.send_message(
                chat, "⭐ آفرین! یک امتیاز گرفتی."
            )
        else:
            await client.send_message(
                chat, "⏭ این دور رد شد."
            )

        current_question = None
        turn = (turn + 1) % len(players)

        await client.send_message(
            chat,
            f"🎯 نوبت بعدی: {players[turn]}\n"
            "حقیقت یا جرئت؟"
        )
        return

    # پایان بازی
    if txt == "پایان بازی":
        if not is_manager(user_id):
            return

        game_started = False
        registration_open = False
        current_question = None
        registration_message_id = None

        await client.send_message(
            chat, "🏁 مسابقه به پایان رسید!"
        )
        return

    # راهنما
    if txt == "راهنما":
        await client.send_message(
            chat,
            "📚 راهنمای بازی:\n\n"
            "شروع بازی\n"
            "ریپلای به پیام ثبت‌نام و نوشتن «ورود»\n"
            "بستن ثبت‌نام\n"
            "حقیقت\n"
            "جرئت\n"
            "انجام شد\n"
            "رد می‌کنم\n"
            "شرکت‌کنندگان\n"
            "نوبت\n"
            "امتیاز\n"
            "پایان بازی"
        )


print("ربات روشن شد!")
bot.run()
