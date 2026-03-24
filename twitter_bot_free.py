"""
Twitter/X Motivation & Quotes Bot — 100% FREE VERSION
=======================================================
No paid APIs needed!

Uses:
  - Twitter FREE developer account (allows posting tweets)
  - Large built-in quotes library (no AI API needed)
  - Smart random rotation so quotes never repeat back-to-back
  - Auto-posts every hour

Requirements:
  pip install tweepy schedule

Setup:
  1. Go to https://developer.twitter.com → Sign up FREE
  2. Create a Project + App
  3. Set App permissions to "Read and Write"
  4. Generate Access Token & Secret
  5. Fill in your keys below
  6. Run: python twitter_bot_free.py
"""

import tweepy
import schedule
import time
import random
import logging
from datetime import datetime

# ─────────────────────────────────────────────
# 🔑 TWITTER CREDENTIALS — Fill these in!
# (All free from developer.twitter.com)
# ─────────────────────────────────────────────
TWITTER_API_KEY             = "YOUR_TWITTER_API_KEY"
TWITTER_API_SECRET          = "YOUR_TWITTER_API_SECRET"
TWITTER_ACCESS_TOKEN        = "YOUR_TWITTER_ACCESS_TOKEN"
TWITTER_ACCESS_TOKEN_SECRET = "YOUR_TWITTER_ACCESS_TOKEN_SECRET"

# ─────────────────────────────────────────────
# 📋 Large Quotes Library (100 quotes, always rotating)
# ─────────────────────────────────────────────
QUOTES = [
    "Believe you can and you're halfway there. 💪 #Motivation #Success",
    "Every day is a new beginning. Take a deep breath and start again. 🌅 #Mindset",
    "Success is not final, failure is not fatal. It's the courage to continue that counts. 🔥 #Inspiration",
    "The only way to do great work is to love what you do. ❤️ #Passion #Motivation",
    "Don't watch the clock; do what it does. Keep going. ⏰ #HardWork",
    "Dream big, work hard, stay focused. 🎯 #Goals #Success",
    "You are stronger than you think. 💫 #Believe #Motivation",
    "Small steps every day lead to big changes over time. 🚀 #Growth #Progress",
    "Your only limit is your mind. Break free. 🧠 #MindsetMatters",
    "Fall seven times, stand up eight. 🌟 #Resilience #NeverGiveUp",
    "The secret of getting ahead is getting started. 🏁 #Action #Motivation",
    "It always seems impossible until it's done. ✅ #Persistence #Success",
    "Don't stop when you're tired. Stop when you're done. 💥 #HardWork #Grind",
    "Push yourself because no one else is going to do it for you. 🙌 #SelfDiscipline",
    "Great things never come from comfort zones. 🌊 #Growth #Courage",
    "Work hard in silence. Let success make the noise. 🔇 #Hustle #Success",
    "You don't have to be great to start, but you have to start to be great. 🚦 #Beginners",
    "The harder you work, the luckier you get. 🍀 #WorkEthic #Motivation",
    "Doubt kills more dreams than failure ever will. 🗡️ #Confidence #Believe",
    "Be so good they can't ignore you. ✨ #Excellence #Motivation",
    "One day or day one. You decide. 📅 #StartNow #Motivation",
    "Discipline is the bridge between goals and accomplishment. 🌉 #Discipline",
    "Success usually comes to those who are too busy to be looking for it. 👀 #Focus",
    "The pain you feel today will be the strength you feel tomorrow. 💪 #Resilience",
    "Don't wish for it. Work for it. 🏋️ #HardWork #Goals",
    "You are capable of more than you know. 🌠 #Potential #Believe",
    "Strive for progress, not perfection. 📈 #Growth #Mindset",
    "Every expert was once a beginner. 🌱 #Learning #Motivation",
    "Your future is created by what you do today, not tomorrow. ⚡ #Action",
    "Chase the vision, not the money. The money will end up following you. 💰 #Purpose",
    "Wake up with determination. Go to bed with satisfaction. 🌙 #Daily #Grind",
    "If you want to fly, give up everything that weighs you down. 🦋 #Freedom #Growth",
    "Success is the sum of small efforts repeated day in and day out. 🔄 #Consistency",
    "Your attitude determines your direction. 🧭 #Mindset #Positivity",
    "Be the change you wish to see in the world. 🌍 #Inspiration #Change",
    "The future belongs to those who believe in the beauty of their dreams. 🌈 #Dreams",
    "Hardships often prepare ordinary people for an extraordinary destiny. ⭐ #Strength",
    "You are never too old to set another goal or to dream a new dream. 🎯 #NeverTooLate",
    "It does not matter how slowly you go as long as you do not stop. 🐢 #Persistence",
    "Life is 10% what happens to us and 90% how we react to it. 🎭 #Attitude",
    "Keep your face always toward the sunshine, and shadows will fall behind you. ☀️",
    "In the middle of every difficulty lies opportunity. 🔍 #Opportunity #Mindset",
    "The only place where success comes before work is in the dictionary. 📖 #WorkEthic",
    "A year from now you may wish you had started today. ⏳ #StartNow #NoExcuses",
    "Don't count the days. Make the days count. 📆 #Purpose #Motivation",
    "You miss 100% of the shots you don't take. 🏹 #TakeAction #Courage",
    "The best time to plant a tree was 20 years ago. The second best time is now. 🌳",
    "It's not whether you get knocked down. It's whether you get up. 🥊 #Resilience",
    "Opportunities don't happen. You create them. 💡 #Create #Success",
    "If you can dream it, you can achieve it. 🌟 #Dreams #Motivation",
    "Your life does not get better by chance. It gets better by change. 🔄 #Change",
    "The mind is everything. What you think you become. 🧠 #Mindset #Power",
    "Act as if what you do makes a difference. It does. 🌊 #Impact #Purpose",
    "Success is not how high you have climbed, but how you make a positive difference. ✨",
    "Limitations live only in our minds. But if we use our imaginations, possibilities are limitless. 🚀",
    "What you get by achieving your goals is not as important as what you become. 🎓 #Growth",
    "You become what you believe. 🪄 #BelieveInYourself #Motivation",
    "The secret to success is to know something nobody else knows. 🔑 #Knowledge",
    "Don't be pushed around by the fears in your mind. Be led by the dreams in your heart. 💖",
    "Start where you are. Use what you have. Do what you can. 🛠️ #StartNow",
    "Energy and persistence conquer all things. ⚡ #Persistence #Grind",
    "Life is short, and it's up to you to make it sweet. 🍯 #LiveLife #Happiness",
    "Nothing is impossible. The word itself says 'I'm possible'. 🌟 #Possible #Believe",
    "Tough times never last, but tough people do. 💎 #Strength #Resilience",
    "You only fail when you stop trying. 🔁 #KeepGoing #NeverQuit",
    "Be patient. Everything comes to you in the right moment. ⏳ #Patience #Trust",
    "A little progress each day adds up to big results. 📊 #Progress #Consistency",
    "Do something today that your future self will thank you for. 🙏 #FutureYou",
    "The key to success is to focus on goals, not obstacles. 🎯 #Focus #Success",
    "Your biggest competitor is your past self. Beat it every day. 🏆 #Improvement",
    "Shine so bright that others can see their way through the darkness. 💫 #Inspire",
    "You have the power to change your story. 📖 #Empowerment #Change",
    "Every accomplishment starts with the decision to try. ✊ #TakeAction",
    "Courage is not the absence of fear, but taking action despite it. 🦁 #Courage",
    "Be stronger than your excuses. 💪 #NoExcuses #Discipline",
    "The first step is always the hardest. Take it anyway. 👣 #FirstStep #Brave",
    "Make yourself proud. 🏅 #SelfRespect #Motivation",
    "Your speed doesn't matter. Forward is forward. 🚶 #Progress #NeverStop",
    "The comeback is always stronger than the setback. 🔥 #Comeback #Resilience",
    "Do it now. Sometimes 'later' becomes 'never'. ⚠️ #Urgency #Action",
    "Earn it every single day. 💼 #Hustle #Dedication",
    "It's not about perfect. It's about effort. 🔧 #Progress #Growth",
    "Be fearless in the pursuit of what sets your soul on fire. 🔥 #Passion #Purpose",
    "Invest in yourself. It pays the best interest. 💸 #SelfImprovement",
    "Focus on being productive instead of busy. 🎯 #Productivity #SmartWork",
    "The strongest factor for success is self-esteem. 🌺 #Confidence #Success",
    "Hustle until your haters ask if you're hiring. 😎 #Hustle #Success",
    "You are your only competition. 🏃 #BeatYourself #Growth",
    "Winning starts with beginning. 🏁 #StartNow #Motivation",
    "Be the warrior, not the worrier. ⚔️ #Courage #Mindset",
    "Rise up, start fresh, see the bright opportunity in each new day. 🌄 #NewDay",
    "Keep going. Everything you need will come to you at the perfect time. 🕊️ #Trust",
    "The grind never stops. Neither should you. ⚙️ #Grind #Hustle",
    "Make it happen. Shock everyone. 💥 #Motivation #Success",
    "You are enough. You have enough. You do enough. 🤍 #Selfworth #Positivity",
    "Train your mind to see the good in every situation. 👁️ #Positivity #Mindset",
    "Every strike brings me closer to the next home run. ⚾ #Persistence #Learning",
    "It always seems impossible until it's done. ✅ #Achievable #Believe",
    "Your life is your message to the world. Make it inspiring. 🌍 #Legacy #Impact",
]

# Track recently used quotes to avoid repeating
recent_quotes = []

# ─────────────────────────────────────────────
# ⚙️ Setup logging
# ─────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("twitter_bot.log"),
        logging.StreamHandler()
    ]
)
log = logging.getLogger(__name__)

# ─────────────────────────────────────────────
# 🎲 Pick a fresh quote (no recent repeats)
# ─────────────────────────────────────────────
def get_fresh_quote():
    global recent_quotes
    available = [q for q in QUOTES if q not in recent_quotes]
    if not available:
        recent_quotes = []  # Reset if all used
        available = QUOTES

    quote = random.choice(available)
    recent_quotes.append(quote)

    # Keep only last 20 quotes in memory
    if len(recent_quotes) > 20:
        recent_quotes.pop(0)

    return quote

# ─────────────────────────────────────────────
# 🐦 Post tweet to Twitter/X
# ─────────────────────────────────────────────
def post_tweet():
    log.info("⏰ Posting scheduled tweet...")
    tweet_text = get_fresh_quote()

    try:
        client = tweepy.Client(
            consumer_key=TWITTER_API_KEY,
            consumer_secret=TWITTER_API_SECRET,
            access_token=TWITTER_ACCESS_TOKEN,
            access_token_secret=TWITTER_ACCESS_TOKEN_SECRET
        )
        response = client.create_tweet(text=tweet_text)
        tweet_id = response.data["id"]
        log.info(f"✅ Posted! Tweet ID: {tweet_id}")
        log.info(f"📝 Content: {tweet_text}")
        print(f"\n✅ Tweet posted at {datetime.now().strftime('%H:%M:%S')}")
        print(f"📝 {tweet_text}\n")
    except tweepy.TweepyException as e:
        log.error(f"❌ Failed to post tweet: {e}")
        print(f"❌ Error: {e}")

# ─────────────────────────────────────────────
# 🕐 Schedule & Run
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 50)
    print("🚀 Twitter Motivation Bot — FREE VERSION")
    print("=" * 50)
    print(f"📅 Posting every hour | {len(QUOTES)} quotes loaded")
    print("Press CTRL+C to stop\n")

    log.info("Bot started!")

    # Post immediately on start
    post_tweet()

    # Schedule every hour
    schedule.every(1).hours.do(post_tweet)

    while True:
        schedule.run_pending()
        time.sleep(30)
