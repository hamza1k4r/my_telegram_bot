import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
    ContextTypes
)
import database as db

# ------------- إعدادات البوت الأساسية (ضع معلوماتك الحقيقية هنا) -------------
BOT_TOKEN = "8372765841:AAHD0kU2h0FYLvYgYPajKk3zBrTsB0MtoJo"  # التوكن الخاص بك
ADMIN_ID = 1191439120  # ضع آيدي حسابك التليجرام الخاص بك هنا كرقّم فقط
COURSE_CHAT_ID = -1002670098056  # ضع آيدي القناة الخاصة بالكورس كرقّم يبدأ بسالب
QR_CODE_URL = "https://i.ibb.co/jZssfRKJ/IMG-5261.jpg"  # رابط صورتك المباشر الصحيح
# ------------------------------------------------------------------

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db.log_user(user.id, user.username, user.first_name)

    # 👇 تم وضع نصك الاحترافي بالكامل هنا بشكل متناسق ومحمي برمجياً
    course_details = """أهلاً و سهلا .. خطوتك اليوم هي بداية ممتازة لدخول عالم التكنولوجيا والبرمجة من أوسع أبوابه! 🚀
كورس (بايثون من الصفر حتى الاحتراف) مصمم خصيصاً ليأخذ بيدك خطوة بخطوة، بعيداً عن تشتت المصادر العشوائية.

💡 ماذا ستتعلم في هذا الكورس، وما هي المجالات التي ستفتح لك؟
لغة بايثون هي اللغة رقم واحد عالمياً، ومن خلالها ستتمكن من الدخول إلى أقوى مجالات المستقبل، والتي سنغطيها في الكورس وتحديثاته المستمرة:
🔹 الذكاء الاصطناعي والتعلم الآلي (AI & Machine Learning): بناء الأنظمة الذكية وتحليل البيانات الضخمة.
🔹 تطوير الويب (Web Development): بناء الخلفية البرمجية للمواقع والأنظمة الكبيرة باستخدام فريموركس مثل Django.
🔹 أتمتة المهام (Automation & Scripting): كتابة سكربتات تنجز ساعات من العمل اليدوي في ثوانٍ معدودة.
🔹 الأمن السيبراني (Cybersecurity): فهم أساسيات الحماية واختبار الاختراق باستخدام الأكواد.
🔹 تطوير البوتات (Bots Development): صناعة بوتات ذكية لمنصات مثل التليجرام وغيرها.
🔹 العمل الحر (Freelancing): تقديم خدمات برمجية للشركات أو عبر الإنترنت وتحقيق دخل مستقل.

💎 مميزات الكورس التي تجعله استثماراً حقيقياً لمستقبلك:
1️⃣ كورس حي ومتجدد دائماً: الكورس يبدأ معك من الأساسيات وينزل تدريجياً (2-3 محاضرات أسبوعياً) لضمان الفهم، ويتحدث تلقائياً مع كل تحديث جديد للغة بدون أي تكلفة إضافية مدى الحياة.
2️⃣ التطبيق العملي والمشاريع: لن نتعلم نظرياً فقط، بل سنقوم ببناء مشاريع حقيقية متكاملة من الواقع لتضيفها إلى ملفك الشخصي (Portfolio) وتبهر بها أصحاب العمل.
3️⃣ الدعم الفني والمتابعة المباشرة: ستنضم إلى مجتمع تليجرام خاص بالمشتركين، سأكون متواجداً فيه للإجابة على أسئلتك وحل أي مشكلة أو خطأ برمي يواجهك في كودك خطوة بخطوة.
4️⃣ شهادة إكمال وتدريب: بعد إتمامك للكورس والمشاريع المطلوبة، ستحصل على شهادة تقديرية تثبت مشاركتك وإتقانك لمهارات لغة بايثون.

💳 استثمار الكورس وطريقة الاشتراك:
قيمة الكورس كامل مع الوصول مدى الحياة لجميع المحاضرات والتحديثات المستمرة، المشاريع العملي، الدعم المباشر، والشهادة هي 100,000 دينار عراقي فقط (تدفع لمرة واحدة وللأبد).
📌 طريقة الدفع المتوفرة: عبر محفظة سوبر كي (SuperKey).

📝 لتثبيت حجزك والانضمام إلينا فوراً، يرجى إرسال البيانات التالية في رسالة واحدة:
1- الاسم الثلاثي:
2- رقم الهاتف:
3- معرف التليجرام الخاص بك:
4- صورة من عملية تحويل المبلغ (الوصل):

بعد إرسال البيانات، سيتم تفعيل حسابك وإضافتك للكورس ولفريق الدعم فوراً. أهلاً بك في عالم المبرمجين! 🔥"""

    keyboard = [[InlineKeyboardButton("🛒 تأكيد الطلب", callback_data="confirm_order")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(course_details, reply_markup=reply_markup)

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user = query.from_user

    if query.data == "confirm_order":
        order_id = db.create_order(user.id, user.username)
        payment_text = (
            "💳 تفاصيل الدفع:\n\n"
            "يرجى تحويل مبلغ الكورس (100,000 دينار) على حساب سوبر بي (SuperPay) مصرف الرافدين.\n\n"
            "👇 صورة الـ QR الخاصة بالحساب تجدها أدناه.\n\n"
            "⚠️ ملاحظة هامة: بعد إتمام التحويل، أرسل (صورة الوصل/التحويل) هنا مباشرة في هذا الشات لكي يتم تفعيل اشتراكك."
        )
        context.user_data['pending_order_id'] = order_id
        await query.message.reply_photo(photo=QR_CODE_URL, caption=payment_text)


async def handle_receipt(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if 'pending_order_id' not in context.user_data:
        await update.message.reply_text("عذراً، يرجى الضغط على 'تأكيد الطلب' أولاً قبل إرسال الصورة.")
        return

    order_id = context.user_data['pending_order_id']
    photo_file = update.message.photo[-1].file_id
    await update.message.reply_text(
        "📥 تم استلام صورة التحويل بنجاح! طلبك الآن قيد المراجعة من قبل الإدارة، سيصلك رد قريباً.")

    admin_keyboard = [[
        InlineKeyboardButton("✅ موافقة", callback_data=f"approve_{order_id}"),
        InlineKeyboardButton("❌ رفض", callback_data=f"reject_{order_id}")
    ]]
    admin_markup = InlineKeyboardMarkup(admin_keyboard)

    username_display = f"@{user.username}" if user.username else "لا يوجد"
    admin_msg = (
        "🚨 طلب اشتراك جديد بحاجة لموافقة!\n\n"
        f"👤 المستخدم: {user.first_name}\n"
        f"🆔 المعرف: {username_display}\n"
        f"🔢 رقم الطلب: {order_id}\n"
    )

    await context.bot.send_photo(chat_id=ADMIN_ID, photo=photo_file, caption=admin_msg, reply_markup=admin_markup)
    del context.user_data['pending_order_id']


async def admin_decision(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    order_id = int(data.split("_")[1])

    if data.startswith("approve_"):
        user_id = db.update_order_status(order_id, "approved")
        try:
            # ⚠️ ضع رابط قناتك الثابت هنا (المفعل فيه ميزة طلب الموافقة لحماية محتواك)
            fixed_invite_link = "https://t.me/+FJ3NJ9aOorUwZjYy"

            await context.bot.send_message(
                chat_id=user_id,
                text=f"🎉 تهانينا! تم قبول طلب اشتراكك بالكورس بنجاح.\n\nاضغط على الرابط أدناه لإرسال طلب انضمامك للقناة وسيقوم النظام بإدخالك:\n{fixed_invite_link}"
            )
            await query.edit_message_caption(
                caption=query.message.caption + "\n\n🟢 [تمت الموافقة وإرسال الرابط الثابت]")
        except Exception as e:
            await query.edit_message_caption(caption=query.message.caption + f"\n\n❌ حدث خطأ أثناء إرسال الرابط: {e}")

    elif data.startswith("reject_"):
        user_id = db.update_order_status(order_id, "rejected")
        await context.bot.send_message(chat_id=user_id,
                                       text="❌ تم رفض طلبك، تأكد من شروط الاشتراك أو صحة صورة التحويل.")
        await query.edit_message_caption(caption=query.message.caption + "\n\n🔴 [تم رفض الطلب]")


async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return
    stats = db.get_stats()
    report = (
        "📊 الجرد الكامل والإحصائيات للعمل:\n\n"
        f"👥 إجمالي المستخدمين (الزيارات): {stats['total_users']}\n"
        f"💰 عدد الاشتراكات المقبولة (المبيعات): {stats['total_sales']}\n"
        f"💵 إجمالي الأرباح: {stats['total_earnings']:,} دينار عراقي\n\n"
        "📋 المشتركون المقبولون وتواريخ قبولهم:\n"
    )
    if stats['approved_users']:
        for uid, username, date in stats['approved_users']:
            user_display = f"@{username}" if username else f"ID: {uid}"
            report += f"🔹 {user_display} | 📅 {date}\n"
    else:
        report += "لا يوجد مشتركين مقبولين حتى الآن."
    await update.message.reply_text(report)


if __name__ == '__main__':
    db.init_db()
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('stats', stats_command))
    application.add_handler(CallbackQueryHandler(button_click, pattern="^confirm_order$"))
    application.add_handler(CallbackQueryHandler(admin_decision, pattern="^(approve_|reject_)"))
    application.add_handler(MessageHandler(filters.PHOTO, handle_receipt))

    PORT = int(os.environ.get('PORT', 8443))
    RENDER_URL = os.environ.get('RENDER_EXTERNAL_URL', 'YOUR_RENDER_URL')

    if RENDER_URL != 'YOUR_RENDER_URL':
        application.run_webhook(listen="0.0.0.0", port=PORT, url_path=BOT_TOKEN,
                                webhook_url=f"{RENDER_URL}/{BOT_TOKEN}")
    else:
        print("Running locally via polling...")
        application.run_polling()