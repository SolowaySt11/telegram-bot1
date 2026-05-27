from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8618379555:AAGdkn7-8vps8m_b21rZQnd8peif2wM29a4"

# Цены
prices = {
    "олово 50": 514,
    "олово 100": 923,
    "олово 200": 1627,
    "гипс 1": 711,
    "гипс 5": 2958,
    "силикон 0.5": 708,
    "силикон 1": 2660,
    "воск ювелирный 1": 492,
    "воск литьевой 1": 492,
    "вазелин 1": 193,
    "паста гои 1": 159,
    "наждачка 1": 114,
    "патина 20": 255,
    "патина 50": 509,
    "патина 100": 839
}

cart = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💰 Калькулятор литья\n"
        "Добавь товар командой /add <товар> <граммы/штуки>\n"
        "Пример: /add олово 200\n"
        "Список товаров: /list\n"
        "Корзина: /cart\n"
        "Сумма: /total"
    )

async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user.id
    text = update.message.text[5:]  # убираем "/add "
    parts = text.lower().split()
    
    if len(parts) != 2:
        await update.message.reply_text("❌ Нужно: /add товар количество\nПример: /add олово 200")
        return
    
    product, qty = parts
    key = f"{product} {qty}"
    
    if key not in prices:
        await update.message.reply_text(f"❌ Товар '{product} {qty}' не найден. Список: /list")
        return
    
    price = prices[key]
    if user not in cart:
        cart[user] = []
    cart[user].append({"name": key, "price": price})
    
    await update.message.reply_text(f"✅ {key} = {price} ₽ добавлен в корзину")

async def show_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = "📋 Доступные товары:\n"
    for item in sorted(prices.keys()):
        msg += f"  • {item} — {prices[item]} ₽\n"
    await update.message.reply_text(msg)

async def show_cart(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user.id
    if user not in cart or not cart[user]:
        await update.message.reply_text("🧺 Корзина пуста")
        return
    
    msg = "🧾 Твоя корзина:\n"
    total = 0
    for item in cart[user]:
        msg += f"  • {item['name']} — {item['price']} ₽\n"
        total += item['price']
    msg += f"\n💰 Сумма: {total} ₽"
    await update.message.reply_text(msg)

async def total(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user.id
    if user not in cart or not cart[user]:
        await update.message.reply_text("🧺 Корзина пуста. Добавь товар через /add")
        return
    
    total_sum = sum(item['price'] for item in cart[user])
    await update.message.reply_text(f"💰 Общая сумма: {total_sum} ₽")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("add", add))
    app.add_handler(CommandHandler("list", show_list))
    app.add_handler(CommandHandler("cart", show_cart))
    app.add_handler(CommandHandler("total", total))
    
    print("Бот-калькулятор запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()