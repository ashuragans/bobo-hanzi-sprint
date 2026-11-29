# -*- coding: utf-8 -*-
"""Lessons 11 你們是怎麼認識的？ (How did you meet?) and 12 你想做什麼工作？ (What job do you want?): the book's dialogues,
reading, words and grammar (時代華語 1 第11、12課, pages 242–289, every text checked against the book's pages) and the class slides (認識 / 知道, 已經 / 還沒, 送 / 給 / 送給, 是…的, 然後,
留 / 留言 / 留下來, 回答 / 答案, 聊天, 差不多, 見面, 決定, 了沒有？, 經驗, 這樣 / 一樣, 奇怪, 辦法, 客氣, 打算, 約, 再 / 又,
等…再…, 給 + 人 + V, the reading questions; 參加, 畫, 別的 / 其他的, 當, 記者, 銀行, 用 / 有用 / 沒用 / 不用 / 好用, 畢業, 事情 /
有事 / 沒事, 準時, 辛苦, 同事, 對 + 人, 對…有興趣, 對…來說, 成績, 過, 經過, 夠, 遲到, 準備, 節目, 自己, 結婚, 重要, 冷氣,
辦公室, 工廠)."""
from content import LESSONS, GRAMMAR, DRILLS, READING, MNEMO

NOTE11 = "Practice text written for this site with the Lesson 11 words and the class slides."
NOTE12 = "Practice text written for this site with the Lesson 12 words and the class slides."

LESSONS += [
 {
  "id": "L11", "num": "第十一課", "name": "你們是怎麼認識的？", "en": "How did you meet each other?",
  "src": "Book: 時代華語 1 第11課 (dialogues, reading, words, grammar, classroom activities) + the class slides",
  "words": ("認識 知道 了 已經 還沒 還 沒 卡片 看到 文章 然後 留言 留 留下來 加班 回答 答案 聊天 聊 差不多 見面 決定 "
            "以前 以後 經驗 這樣 一樣 什麼樣 種 奇怪 辦法 沒辦法 幫忙 客氣 不客氣 打算 計畫 可能 約 大約 約會 但是 給 送 送給 "
            "什麼時候 宿舍 功課 寫 聽 說 讀 網路 上網 菜單 特別 點菜 菜 盤子 照相 拍照 照相機 相片 照片 心情 愉快 出去 機會 留學 "
            "炒飯 炒蛋 牛肉麵 雞湯 小籠包 酸辣湯 完 吃完 再 又 等 故事 日本 餐廳 可愛").split(),
  "texts": [
   {"title": "對話一 · 宜文到宿舍去找友美 (Yiwen visits Youmei's dorm)", "note": "From the book, Lesson 11.", "lines": [
     ["宜文", "友美，今天的功課妳寫了嗎？", "Youmei, have you done today's homework?"],
     ["友美", "我已經寫了，我現在在寫卡片。", "I've already done it. I'm writing a card now."],
     ["宜文", "給誰的卡片？", "Who's the card for?"],
     ["友美", "一個新朋友。妳看，這是他送我的卡片。", "A new friend. Look, this is the card he gave me."],
     ["宜文", "他寫的字真好看。你們是怎麼認識的？", "His handwriting is beautiful. How did you two meet?"],
     ["友美", "我們是上網認識的，我看到他寫的文章，然後留言問了他一個問題，他回答得很有趣。", "We met online. I saw an article he wrote, then left a message asking him a question, and his answer was really interesting."],
     ["宜文", "你們常上網聊天嗎？", "Do you chat online often?"],
     ["友美", "對啊，差不多每個晚上都聊。昨天他說他想跟我見面。", "Yes, almost every evening. Yesterday he said he wants to meet me."],
     ["宜文", "妳呢？妳要跟他見面嗎？", "And you? Do you want to meet him?"],
     ["友美", "我還沒決定。", "I haven't decided yet."],
   ]},
   {"title": "對話二 · 在教室裡 (In the classroom)", "note": "From the book, Lesson 11.", "lines": [
     ["宜文", "妳跟那位新朋友見面了沒有？", "Have you met your new friend yet?"],
     ["友美", "我還沒決定要不要跟他見面。", "I haven't decided whether to meet him."],
     ["宜文", "妳擔心什麼？", "What are you worried about?"],
     ["友美", "我有點兒緊張，我以前沒有這種經驗，所以覺得這樣有點兒奇怪。", "I'm a bit nervous. I've never done this before, so it feels a bit strange."],
     ["宜文", "妳不要緊張，我有辦法，我跟妳一起去。", "Don't be nervous. I have an idea — I'll go with you."],
     ["友美", "太好了，謝謝妳幫我的忙。", "Great, thanks for helping me."],
     ["宜文", "不客氣。妳打算什麼時候跟他見面？", "You're welcome. When are you planning to meet him?"],
     ["友美", "可能這個週末吧。如果妳有空，我再跟他約時間。", "Probably this weekend. If you're free, I'll set a time with him."],
     ["宜文", "有空啊，但是我明天不會來學校，等妳決定了，再給我打電話吧。", "I'm free, but I won't be at school tomorrow. Call me once you've decided."],
   ]},
   {"title": "短文 · 我的新朋友 (My new friend)", "note": "From the book, Lesson 11.", "lines": [
     ["", "今天我跟一個日本女生見面，她姓小林，叫友美。我們是在網路上認識的。", "Today I met a Japanese girl. Her surname is Kobayashi and her name is Youmei. We met on the internet."],
     ["", "友美看了我寫的文章，留言給我，她覺得我很有趣。我們常上網聊天，上個星期我寄了張卡片給她，約她見面。", "Youmei read an article I wrote and left me a message; she thinks I'm funny. We chat online a lot, and last week I sent her a card and asked her to meet."],
     ["", "我們在一家餐廳見面，友美的同學也來了。那家餐廳很有名，菜單也做得很好看、很特別。", "We met at a restaurant, and Youmei's classmate came too. The restaurant is famous, and its menu is beautiful and special."],
     ["", "我們點了幾盤菜，然後開始聊天，聊得很開心，也一起照了幾張相片。", "We ordered a few dishes, then started chatting, had a great time, and took some photos together."],
     ["", "今天我的心情真好，因為友美太可愛了！我還想再約她出去，希望以後有機會常常跟她見面、聊天。", "I'm in a great mood today because Youmei is so cute! I want to ask her out again and hope I'll have the chance to meet and chat with her often."],
   ]},
   {"title": "練習 · 了沒有？已經、還沒 (Done yet?)", "note": NOTE11, "lines": [
     ["A", "現在已經十二點了，你吃午餐了沒有？", "It's already twelve — have you had lunch?"],
     ["B", "還沒，所以我有一點兒餓。", "Not yet, so I'm a bit hungry."],
     ["A", "你寫完今天的功課了嗎？", "Have you finished today's homework?"],
     ["B", "我已經寫完了，可以休息了。電影七點開始，現在才六點半，電影還沒開始。", "I've finished it, so I can rest. The movie starts at seven; it's only six-thirty, so it hasn't started yet."],
     ["A", "你去過台北101嗎？", "Have you been to Taipei 101?"],
     ["B", "我已經去過三次了。我也已經買好明天去台南的火車票了。", "I've already been three times. I've also already bought tomorrow's train ticket to Tainan."],
   ]},
   {"title": "練習 · 再、又、等…再… (Again, and wait until…)", "note": NOTE11, "lines": [
     ["", "這個字的意思我不懂，請老師再說一次。", "I don't understand this character — teacher, please say it again."],
     ["", "他上個星期感冒，這個星期又生病了。你怎麼又忘記帶鉛筆了？", "He had a cold last week and is sick again this week. How did you forget your pencil again?"],
     ["", "我們等雨停了，再去爬山。等我有錢了，再去買一支新錶。", "We'll go hiking once the rain stops. Once I have money, I'll buy a new watch."],
     ["", "你們先練習，等老師來了，再上課。", "Practise first; class starts when the teacher arrives."],
   ]},
   {"title": "課室活動 · 點菜 (Ordering dishes)", "note": "From the book's classroom activity, Lesson 11.", "lines": [
     ["媽媽", "你想點什麼？", "What would you like to order?"],
     ["中明", "我想吃炒飯、小籠包跟酸辣湯。", "I'd like fried rice, soup dumplings and hot and sour soup."],
     ["媽媽", "三道菜太多了吧？", "Isn't three dishes too many?"],
     ["中明", "沒問題。我要先吃小籠包，等吃完小籠包，再吃炒飯，喝酸辣湯。", "No problem. I'll eat the dumplings first, and when I've finished them, I'll have the fried rice and the soup."],
     ["媽媽", "好吧，你點這三道，如果不能吃完，我們就帶回家。", "All right, order these three. If you can't finish, we'll take the rest home."],
   ]},
  ],
  "grammar": ["g_le_done", "g_mei_haimei", "g_shi_de", "g_deng_zai", "g_gei_prep", "g_zai_you", "g_zhidao_renshi", "g_song"],
 },
 {
  "id": "L12", "num": "第十二課", "name": "你想做什麼工作？", "en": "What job do you want to do?",
  "src": "Book: 時代華語 1 第12課 (dialogue 1, words, grammar) + the class slides (dialogue 2, reading and their words)",
  "words": ("工作 怎麼 為什麼 參加 比賽 畫 畫畫 圖畫 牆 當 護理師 護士 用 使用 有用 沒用 不用 好用 記者 銀行 領錢 存錢 畢業 "
            "以後 以前 公司 老闆 事情 有事 沒事 發生 準時 上班 下班 長大 教授 別的 其他 "
            "麵包店 麵包 辛苦 辛苦了 而且 同事 同學 同班同學 對 興趣 對了 成績 過 經過 夠 不夠 遲到 準備 需要 睡 "
            "節目 談 談話 自己 父母 父親 母親 兒子 女兒 結婚 重要 快樂 錢 找 冷氣 冷氣機 辦公室 還 工廠 工人 年輕人 休息 舒服 小時 鐘頭 分鐘").split(),
  "texts": [
   {"title": "對話一 · 你想做什麼工作？ (What job do you want?)", "note": "From the book, Lesson 12.", "lines": [
     ["中明", "你昨天怎麼沒來上課？", "How come you didn't come to class yesterday?"],
     ["國安", "我去參加畫畫比賽。你們上課上了什麼？", "I went to a drawing competition. What did you do in class?"],
     ["中明", "老師問我們想做什麼工作，大家都說得很高興。", "The teacher asked us what jobs we want to do, and everyone enjoyed talking about it."],
     ["國安", "我知道友美想當護理師。別的同學呢？", "I know Youmei wants to be a nurse. What about the others?"],
     ["中明", "宜文希望可以用中文和英文工作，所以她以後想當記者，元真想在銀行工作。", "Yiwen hopes to work in Chinese and English, so she wants to be a reporter; Yuanzhen wants to work in a bank."],
     ["國安", "那你畢業以後想做什麼？", "And what do you want to do after you graduate?"],
     ["中明", "我以前想當大公司的老闆，可是老闆要做的事情太多，現在覺得當醫生比較好。那你想做什麼？", "I used to want to be the boss of a big company, but bosses have too much to do. Now I think being a doctor is better. And you?"],
     ["國安", "當醫生很不錯，但是太忙了，我只想每天可以準時上班、下班。", "Being a doctor is great, but it's too busy. I just want to start and finish work on time every day."],
   ]},
   {"title": "對話二 · 在麵包店工作 (Working at a bakery)", "note": "From the book, Lesson 12.", "lines": [
     ["中明", "國安，你每天下課以後都要去麵包店工作，辛苦嗎？", "Guoan, you go to work at the bakery after class every day — is it hard?"],
     ["國安", "不辛苦。我很喜歡這個工作，因為可以學怎麼做麵包，而且同事也都對我很好。", "Not at all. I really like the job, because I can learn how to make bread, and my co-workers are all nice to me."],
     ["中明", "這樣你在學校的成績，不會有問題嗎？", "Won't that be a problem for your grades at school?"],
     ["國安", "不會啊！我都先做功課，再去工作。", "No! I always do my homework first, then go to work."],
     ["中明", "我以前在餐廳上過班，因為太累了，常常睡得不夠。", "I used to work at a restaurant; it was so tiring I often didn't get enough sleep."],
     ["國安", "這樣真的很辛苦。", "That's really hard."],
     ["中明", "有時候早上起得太晚，上課遲到了，而且沒時間準備考試，所以就不做了。", "Sometimes I got up too late and was late for class, and I had no time to prepare for tests, so I quit."],
     ["國安", "我下午四點到六點上班，工作時間不長，所以沒問題。", "I work from four to six in the afternoon. The hours aren't long, so it's no problem."],
     ["中明", "兩個小時也可以嗎？那你們麵包店還需要人嗎？", "Two hours is OK? Then does your bakery need anyone else?"],
     ["國安", "不知道，我明天看到老闆的時候，幫你問他。", "I don't know. When I see the boss tomorrow, I'll ask for you."],
   ]},
   {"title": "短文 · 工作 (Work)", "note": "From the book, Lesson 12 (the reading).", "lines": [
     ["", "昨天我看了一個電視節目，有很多父母在節目上談自己的孩子，", "Yesterday I watched a TV program where lots of parents talked about their own children."],
     ["", "他們說現在年輕人覺得結不結婚不重要，快樂比較重要；找工作的時候，錢多不多不重要，重要的是喜不喜歡這個工作。", "They said young people now think getting married or not isn't important — being happy matters more. When they look for work, whether it pays a lot isn't important; what matters is whether they like the job."],
     ["", "節目裡有人說，很多年輕人喜歡在有冷氣的辦公室裡工作，休息時間還可以喝咖啡、上網，", "Someone on the program said many young people like working in an air-conditioned office, where they can drink coffee and go online during breaks."],
     ["", "工廠裡辛苦的工作沒有人要做，所以工人常常不夠。", "Nobody wants the hard work in factories, so there are often not enough workers."],
     ["", "如果大家都只喜歡做舒服的工作，那辛苦的工作誰要做呢？", "If everyone only likes comfortable jobs, then who will do the hard ones?"],
   ]},
   {"title": "練習 · 當…的時候 (When I…)", "note": NOTE12, "lines": [
     ["", "當我肚子餓的時候，我會去買麵包。當我不舒服的時候，我會去看醫生。", "When I'm hungry, I buy bread. When I don't feel well, I see a doctor."],
     ["", "當我心情不好的時候，我喜歡聽音樂。當我放假的時候，我想去旅行。", "When I'm in a bad mood, I like listening to music. When I'm on holiday, I want to travel."],
     ["", "當我不知道答案的時候，我會問老師或同學。", "When I don't know the answer, I ask the teacher or a classmate."],
     ["", "當我長大以後，我想當記者。她以前當過護士，現在在銀行工作。", "When I grow up, I want to be a reporter. She used to be a nurse and now works at a bank."],
   ]},
   {"title": "練習 · 對 (To, for, about)", "note": NOTE12, "lines": [
     ["", "老師對我很好。運動對身體很好。多喝水對身體有好處。", "The teacher is very nice to me. Exercise is good for your body. Drinking more water is good for your health."],
     ["", "我對中文有興趣，我妹妹對音樂特別有興趣。", "I'm interested in Chinese, and my younger sister is especially interested in music."],
     ["", "老師對學生說：明天要考試。對我來說，中文很難，可是很有意思。", "The teacher said to the students: there's a test tomorrow. For me, Chinese is hard but really interesting."],
     ["", "你的答案是對的。對了，你什麼時候畢業？", "Your answer is right. Oh, by the way — when do you graduate?"],
   ]},
   {"title": "練習 · 用、有用、不用、好用 (Use it)", "note": NOTE12, "lines": [
     ["", "我用手機打電話。媽媽用洗衣機洗衣服。這支筆很好用，寫字很舒服。", "I use my phone to call. Mom uses the washing machine to wash clothes. This pen is easy to use; it writes smoothly."],
     ["", "這本書很有用。學中文對在台灣生活很有用。", "This book is very useful. Learning Chinese is very useful for living in Taiwan."],
     ["", "今天不用上課。你不用等我，我會晚一點到。", "There's no class today. You don't need to wait for me; I'll be a bit late."],
     ["", "你現在說什麼都沒用，他已經決定了。", "Whatever you say now is no use — he's already decided."],
   ]},
   {"title": "練習 · 我很喜歡學習語言 (V 過)", "note": "From the book, Lesson 12 (練習: read the article and answer).", "lines": [
     ["", "我很喜歡學習語言，也很想去很多國家玩。", "I really like learning languages, and I want to visit lots of countries."],
     ["", "我會說英文、中文、義大利文、德文跟法文，也學了一點兒日文跟印尼文。", "I can speak English, Chinese, Italian, German and French, and I've learned a little Japanese and Indonesian."],
     ["", "我去義大利、德國、法國的時候，會說他們的語言，所以很有趣。", "When I go to Italy, Germany and France, I can speak their languages, so it's a lot of fun."],
     ["", "我想做一個可以用很多語言的工作，當記者很不錯，希望以後能當一個有名的記者。", "I want a job where I can use lots of languages. Being a reporter would be great — I hope I can become a famous reporter one day."],
   ]},
  ],
  "grammar": ["g_yong_prep", "g_yiqian_yihou", "g_dang", "g_dui", "g_guo", "g_gou", "g_shiqing", "g_erqie", "g_zenme_more"],
 },
]

GRAMMAR.update({
 "g_le_done": {"t": "了 — a finished action · V 了 + number + noun · already … 了", "p": "S + V(O) + 了　·　S + V + 了 + Nu-M + O　·　S + 已經 + V + 了 + Nu-M + O + 了",
  "x": "了 after the verb (or the verb + object) says the action is done: 他已經到了，我們昨天見面了. With a number before the object, 了 goes right after the verb: 我昨天喝了兩杯咖啡. "
       "Two 了 (one after the verb, one at the end) mean 'so far' — it's done up to now and may go on: 我已經喝了兩杯咖啡了 (and may have more). "
       "A past action without a number or other detail usually needs the 了 at the end: 我昨天去看醫生了.",
  "ex": [["他已經到了。", "He's already arrived."], ["我們昨天見面了。", "We met yesterday."], ["我今天早上去看醫生了。", "I went to the doctor this morning."],
         ["我昨天喝了兩杯咖啡。", "I drank two cups of coffee yesterday."], ["我已經喝了兩杯咖啡了。", "I've already had two cups of coffee (and may have more)."],
         ["我上個禮拜學了十個中國字。", "I learned ten characters last week."], ["我已經學了四百多個中國字了。", "I've learned over four hundred characters so far."],
         ["爸爸已經買了一輛新車了，還想再買一輛。", "Dad's already bought a new car, and wants to buy another."], ["我看到他寫的文章，然後留言問了他一個問題。", "I saw his article, then left a message asking him a question."]],
  "wr": [["我昨天喝兩杯咖啡了。", "我昨天喝了兩杯咖啡。", "With a number, 了 goes right after the verb."], ["我已經寫功課。", "我已經寫功課了。", "已經 … 了."]],
  "tip": "V 了 + number + noun (done) · V 了 … 了 (done so far, may continue)"},
 "g_mei_haimei": {"t": "沒 / 還沒 · …了沒有？ — didn't, not yet, have you … yet?", "p": "S + 沒 + V(O)　·　S + 還沒 + V(O)　·　V(O) + 了嗎？ / 了沒有？",
  "x": "To say something did NOT happen, use 沒 + verb — and no 了: 他昨天沒來. 還沒 means 'not yet' (it will probably still happen): 我還沒吃早飯. "
       "Ask 'have you … yet?' with …了嗎？ or …了沒(有)？ Answer: 吃了 / 還沒.",
  "ex": [["A：他昨天來了嗎？B：他昨天沒來。", "Did he come yesterday? — No, he didn't."], ["A：他看書了沒有？B：他沒看書。", "Did he read? — No."],
         ["A：老師要你看的書，你看了嗎？B：還沒看，我這幾天很忙。", "Have you read the book the teacher assigned? — Not yet, I've been busy."], ["A：你吃藥了沒有？B：還沒吃，現在要吃了。", "Have you taken your medicine? — Not yet; I'm about to."],
         ["妳跟那位新朋友見面了沒有？", "Have you met your new friend yet?"], ["我還沒決定要不要跟他見面。", "I haven't decided yet whether to meet him."], ["A：你決定了沒有？B：還沒，我還在想。", "Have you decided? — Not yet, I'm still thinking."]],
  "wr": [["他昨天沒來了。", "他昨天沒來。", "No 了 after 沒 + verb."], ["我不吃早飯，現在很餓。", "我還沒吃早飯，現在很餓。", "Not yet = 還沒."]],
  "tip": "沒 + V (didn't) · 還沒 + V (not yet) · V 了沒有？ (yet?)"},
 "g_shi_de": {"t": "是…的 — it was (when / where / how / with whom) that …", "p": "S + 是 + when / where / how / with whom + V(O) + 的",
  "x": "For something that already happened, 是…的 puts the spotlight on the detail: when, where, how or with whom. 我們是上網認識的 (it was online that we met). "
       "是 can be left out in a positive sentence but not in a negative one: 我不是坐火車來的. The object often comes after 的: 我是在台灣學的中文 is also fine.",
  "ex": [["你們是怎麼認識的？— 我們是上網認識的。", "How did you meet? — We met online."], ["他們是哪天回國的？— 他們是昨天回國的。", "When did they go home? — Yesterday."],
         ["你是從哪裡來的？— 我是從學校來的。", "Where have you come from? — From school."], ["你是跟誰去買東西的？— 我是跟同學去的。", "Who did you go shopping with? — With a classmate."],
         ["他是幾點到的？— 他是三點三十分到的。", "What time did he arrive? — At 3:30."], ["他是開車來的嗎？— 不是，他是走路來的。", "Did he drive here? — No, he walked."],
         ["是她媽媽告訴我的。", "It was her mom who told me."], ["他是昨天晚上到的，不是今天早上到的。", "He arrived last night, not this morning."]],
  "wr": [["我們是上網認識。", "我們是上網認識的。", "Don't forget the 的."], ["我坐火車不是來的。", "我不是坐火車來的。", "不 goes before 是."]],
  "tip": "是 + when / where / how / who + V + 的 (past events)"},
 "g_deng_zai": {"t": "…再… · 等…，再… · 先…，等…，再… — not until …, wait until …", "p": "(clause)，S + TW + 再 + V　·　等 + event 1，(S) 再 + V　·　先 V1，等 V2，再 V3",
  "x": "再 here means 'then, not before': 我現在沒空，晚上再告訴你 (I'll tell you tonight, not now). 等…，再… = wait until … happens, then …: 等她起床了，你再跟她說. "
       "先…，等…，再… puts three steps in order: 你們先練習，等老師來了，再上課.",
  "ex": [["沒有時間了，我明天再告訴你。", "We're out of time — I'll tell you tomorrow."], ["這家餐廳今天人太多了，我們以後再來吧。", "This restaurant is too crowded today; let's come another time."],
         ["等她起床了，你再跟她說。", "Wait till she's up, then tell her."], ["天氣太冷了，等車來了，我們再去外面。", "It's too cold — we'll go outside when the car comes."],
         ["等妳決定了，再給我打電話吧。", "Call me once you've decided."], ["你們先練習，等老師來了，再上課。", "Practise first; class starts when the teacher arrives."],
         ["我想先寫功課，等人少了再去吃。", "I'll do my homework first and go eat when it's less crowded."], ["我要先去朋友家，等百貨公司開了，再去買衣服。", "I'll go to my friend's first, then buy clothes once the department store opens."]],
  "wr": [["等雨停了，我們又去爬山。", "等雨停了，我們再去爬山。", "A future step uses 再."]],
  "tip": "等 X 了，再 Y = Y once X has happened"},
 "g_gei_prep": {"t": "給 + person + verb — to / for someone", "p": "S + (不 / 沒 / 想 …) + 給 + 人 + V(O)",
  "x": "給 + person before the verb shows who the action is for or to: 給她寫信 (write her a letter), 給我打電話 (call me), 給朋友買禮物 (buy a friend a present). "
       "Negatives and helping verbs go before 給: 哥哥沒給我打電話, 我想給她寫信. (給 as a main verb = to give: 請給我一杯水.)",
  "ex": [["我想給她寫信。", "I'm thinking of writing her a letter."], ["哥哥沒給我打電話。", "My brother didn't call me."], ["媽媽給我買了我最愛吃的冰淇淋。", "Mom bought me my favorite ice cream."],
         ["A：你在做什麼？B：我在給我男朋友寫信。", "What are you doing? — Writing to my boyfriend."], ["等妳決定了，再給我打電話吧。", "Call me once you've decided."],
         ["我晚上給你打電話。", "I'll call you tonight."], ["老師給我們介紹臺灣的風景。", "The teacher introduced Taiwan's scenery to us."], ["請你給我拍一張照片。", "Please take a photo of me."]],
  "wr": [["我打電話給晚上你。", "我晚上給你打電話。", "Time, then 給 + person, then the verb."], ["我給她不寫信。", "我不給她寫信。", "不 goes before 給."]],
  "tip": "給 + person + verb · 不 / 沒 / 想 go before 給"},
 "g_zai_you": {"t": "再 vs 又 — again (future) vs again (already happened)", "p": "再 + V (will do it again)　·　又 + V (did it again)",
  "x": "Both mean 'again'. 再 is for an action that will happen again: 請老師再說一次, 我下星期還想再來. 又 is for something that already happened again: 今天又下雨了, 你又忘記帶課本了！ "
       "再 also means 'one more': 再給我五分鐘, 再吃一塊.",
  "ex": [["這個問題我不懂，請老師再說一次。", "I don't understand — please say it again."], ["這家餐廳很好吃，我下星期還想再來。", "This restaurant is great; I want to come again next week."],
         ["我現在沒有時間，晚上再打電話給你。", "I don't have time now; I'll call you tonight."], ["請你再給我五分鐘。", "Give me five more minutes, please."],
         ["昨天下雨，今天又下雨了。", "It rained yesterday, and it's raining again today."], ["他上個月感冒，這個月又感冒了。", "He had a cold last month and has another this month."], ["你又忘記帶課本了！", "You forgot your textbook again!"]],
  "wr": [["昨天下雨，今天再下雨了。", "昨天下雨，今天又下雨了。", "Already happened again: 又."], ["請你又說一次。", "請你再說一次。", "Will happen again: 再."]],
  "tip": "再 = again (next time) · 又 = again (it already happened)"},
 "g_yong_prep": {"t": "用 — with, using · 有用 / 沒用 / 不用 / 好用", "p": "S + 用 + N + V(O)　·　有用 useful · 沒用 useless · 不用 + V no need · 好用 easy to use",
  "x": "用 + tool or language before the verb says how you do it: 用中文寫信, 用手機照相, 用筷子吃飯. "
       "有用 = useful, 沒用 = no use, 好用 = handy, 不用 + verb = don't need to (= 不必).",
  "ex": [["我喜歡用中文寫信。", "I like writing letters in Chinese."], ["他們常常用學校的網路上網。", "They often use the school's internet to go online."],
         ["A：你有照相機嗎？B：沒有，我都用手機照相。", "Do you have a camera? — No, I always take photos with my phone."], ["宜文希望可以用中文和英文工作。", "Yiwen hopes to work in Chinese and English."],
         ["這本書很有用。", "This book is very useful."], ["你現在說什麼都沒用，他已經決定了。", "Whatever you say now is no use — he's decided."],
         ["今天不用上課。你不用等我。", "There's no class today. You don't need to wait for me."], ["這支筆很好用，寫字很舒服。", "This pen is easy to use; it writes smoothly."]],
  "wr": [["我寫信用中文。", "我用中文寫信。", "用 + tool comes before the verb."]],
  "tip": "用 + tool + V · 有用 / 沒用 · 不用 + V · 好用"},
 "g_dang": {"t": "當 — to be (a job) · 當…的時候 — when …", "p": "當 + 職業　·　當 + clause + 的時候，…",
  "x": "當 + job = to work as, to become: 我想當老師, 她以前當過護士, 你以後想當什麼？ "
       "當…的時候 means 'when …': 當我小的時候，我住在台北. 當 can be left out: 我不舒服的時候，會去看醫生.",
  "ex": [["天氣好的時候，我喜歡出去運動。", "When the weather is good, I like to go out and exercise."], ["在我們家，吃飯的時候，不可以用手機。", "In our family, no phones while we eat."], ["我心情不好的時候，都會聽音樂、跟朋友聊天。", "When I'm in a bad mood, I listen to music and chat with friends."], ["我知道友美想當護理師。", "I know Youmei wants to be a nurse."], ["她以後想當記者。", "She wants to be a reporter in the future."], ["我以前想當大公司的老闆。", "I used to want to be the boss of a big company."],
         ["A：你覺得我可以當老師嗎？B：如果你想當，一定有機會。", "Do you think I could be a teacher? — If you want to, you'll definitely get the chance."], ["她以前當過護士。", "She used to be a nurse."],
         ["當我小的時候，我住在台北。", "When I was little, I lived in Taipei."], ["當我第一次來台灣的時候，我覺得很熱。", "When I first came to Taiwan, I thought it was very hot."], ["當我不知道答案的時候，我會問老師。", "When I don't know the answer, I ask the teacher."]],
  "wr": [["我想做記者。", "我想當記者。", "To be a … (job): 當."]],
  "tip": "當 + job · 當…的時候 = when …"},
 "g_dui": {"t": "對 — to, toward · 對…有興趣 · 對…來說 · 對 = right", "p": "對 + 人 + 很好　·　對 + N + 有興趣 / 有好處　·　對 + 人 + 來說，…",
  "x": "對 + person shows who you are nice to or speak to: 同事對我很好, 他對我說謝謝. 對 + thing + 很好 / 有好處 = good for: 運動對身體很好. "
       "對…有興趣 = interested in. 對…來說 = for someone, in someone's view: 對我來說，中文很難. On its own 對 means correct: 你說得對. 對了 = oh, by the way.",
  "ex": [["他常對我說：「我們應該要多運動、多喝水。」", "He often says to me: \"We should exercise more and drink more water.\""], ["常用手機對眼睛不好。", "Using your phone a lot is bad for your eyes."], ["他對我很好，常常幫我的忙。", "He's very good to me and often helps me."], ["我很喜歡這個工作，而且同事也都對我很好。", "I love this job, and my co-workers are all nice to me."], ["老師對學生說：明天要考試。", "The teacher said to the students: there's a test tomorrow."],
         ["運動對身體很好。", "Exercise is good for you."], ["學中文對我很有用。", "Learning Chinese is very useful to me."], ["我對中文有興趣。", "I'm interested in Chinese."],
         ["你對什麼運動有興趣？", "Which sports are you interested in?"], ["對我來說，家人最重要。", "For me, family is the most important."], ["對學生來說，準時上課很重要。", "For students, being on time for class is important."], ["你的答案是對的。", "Your answer is correct."]],
  "wr": [["我有興趣中文。", "我對中文有興趣。", "對 + thing + 有興趣."], ["對我說來，中文很難。", "對我來說，中文很難。", "對 + person + 來說."]],
  "tip": "對 + 人 很好 · 對 + N 有興趣 / 有好處 · 對 + 人 來說"},
 "g_guo": {"t": "V 過 — have done (before), ever · 經過 — pass by", "p": "S + V + 過 (+ O)　·　S + 沒 + V + 過 (+ O)　·　V 過 (O) 沒有？",
  "x": "過 after a verb says you have had that experience at some time: 我去過日本, 她坐過飛機. The negative is 沒 + V + 過: 我沒去過. Ask with V過…嗎？ or V過…沒有？ "
       "V 過 (O) 了 says something is already done, so there's no need to do it again: 我吃過早飯了 (I've already had breakfast), 她來過了 (she's already been). "
       "This V過了 is only used in statements and questions, never with 沒. Don't confuse 過 with 經過 (to pass by) or 過馬路 (to cross the road).",
  "ex": [["我以前在餐廳上過班。", "I've worked at a restaurant before."], ["我去過日本。你看過這部電影嗎？", "I've been to Japan. Have you seen this movie?"],
         ["我學過英文，但是現在忘了很多。", "I've studied English, but I've forgotten a lot now."], ["她坐過飛機，但是沒有坐過高鐵。", "She's flown before, but never taken the high-speed rail."],
         ["他沒聽過這首歌。", "He's never heard this song."], ["她以前當過護士。", "She used to work as a nurse."], ["我每天上班都會經過銀行。", "I pass the bank every day on my way to work."], ["過馬路要小心。", "Be careful crossing the road."],
         ["很多台灣人去過日本，因為從台灣到日本不遠。", "Many Taiwanese have been to Japan, because it isn't far from Taiwan."], ["A：你吃過臭豆腐嗎？B：我還沒吃過，聽說很特別。", "Have you ever eaten stinky tofu? — Not yet; I hear it's very special."],
         ["A：你要跟我們一起吃午飯嗎？B：我吃過了，你們去吃吧！", "Do you want to have lunch with us? — I've already eaten; you go ahead!"], ["A：他給大家寫了一張卡片，你們都看過了嗎？B：我看過了。", "He wrote everyone a card — have you all read it? — I have."]],
  "wr": [["我沒去過了日本。", "我沒去過日本。", "No 了 with 沒…過."], ["我過去日本。", "我去過日本。", "過 goes after the verb."]],
  "tip": "V 過 = have ever done · 沒 V 過 = have never done"},
 "g_gou": {"t": "夠 / 不夠 / 足夠 — enough", "p": "N + (不) 夠　·　V 得 (不) 夠　·　夠了！",
  "x": "夠 = enough, used like an adjective: 這些菜夠了, 人數不夠. After 得 it rates an action: 常常睡得不夠 (often didn't sleep enough). 足夠的 + noun = enough …: 足夠的時間. "
       "夠了！ = That's enough!",
  "ex": [["因為太累了，常常睡得不夠。", "I was so tired I often didn't get enough sleep."], ["這些菜夠了，不用再點了。", "These dishes are enough; no need to order more."],
         ["人數不夠，我們不能開始比賽。", "There aren't enough people; we can't start the game."], ["這件衣服不夠大，我想換一件。", "This shirt isn't big enough; I want to change it."],
         ["我有足夠的時間準備考試。", "I have enough time to prepare for the test."], ["工廠裡辛苦的工作沒人要做，所以工人常常不夠。", "Nobody wants the hard factory work, so there are often not enough workers."],
         ["A：還要再吃一碗飯嗎？B：不用了，夠了，謝謝。", "Another bowl of rice? — No thanks, that's enough."]],
  "wr": [["我睡不得夠。", "我睡得不夠。", "V 得 + 不夠."]],
  "tip": "夠 / 不夠 enough · 睡得不夠 · 夠了！"},
 "g_shiqing": {"t": "事(情) · 有事 · 沒事 · 什麼事？", "p": "一件事(情)　·　有事 / 沒事　·　(有)什麼事？　·　發生了什麼事？",
  "x": "事情 (or just 事) = a matter, something to do; its measure word is 件. 有事 = to have something on, or something's wrong: 他下午有事，不能來. "
       "沒事 = nothing's wrong / I'm free: 沒事，我只是有點累. Ask (有)什麼事？ = What is it? 發生什麼事了？ = What happened?",
  "ex": [["老闆要做的事情太多。", "A boss has too much to do."], ["這件事情，他已經告訴大家了。", "He's already told everyone about this."], ["我今天做了很多事，現在累了，需要休息了。", "I did a lot today; I'm tired and need a rest."],
         ["A：老師，您現在有空嗎？B：有，什麼事？", "Teacher, are you free now? — Yes, what is it?"], ["他下午有事，不能來上課。", "He has something on this afternoon and can't come to class."],
         ["我今天下午沒事，可以陪你去買東西。", "I'm free this afternoon; I can go shopping with you."], ["A：你怎麼了？B：沒事，我只是有點累。", "What's wrong? — Nothing, I'm just a bit tired."], ["昨天發生了一件奇怪的事情。", "Something strange happened yesterday."]],
  "wr": [["我有一個事情要告訴你。", "我有一件事情要告訴你。", "The measure word for 事情 is 件."]],
  "tip": "一件事情 · 有事 / 沒事 · 什麼事？"},
 "g_erqie": {"t": "而且 · 不但…而且… — and also, moreover", "p": "Clause，而且 + clause　·　S + 不但 + A，而且 + (也) B",
  "x": "而且 adds a second, usually stronger, point: 可以學怎麼做麵包，而且同事也都對我很好. With 不但 in the first part it means 'not only … but also …': "
       "她不但中文說得好，而且漢字也寫得很漂亮. 也 or 還 often follows in the second part.",
  "ex": [["我很喜歡這個工作，因為可以學怎麼做麵包，而且同事也都對我很好。", "I love this job because I can learn to make bread, and my co-workers are nice to me too."],
         ["上課遲到了，而且沒時間準備考試。", "I was late for class, and on top of that I had no time to prepare for tests."], ["這家餐廳的東西很好吃，而且不貴。", "This restaurant's food is tasty, and it's not expensive either."],
         ["這間房子很大，而且離學校很近。", "This house is big, and it's close to school too."], ["她不但中文說得好，而且漢字也寫得很漂亮。", "She not only speaks Chinese well but also writes characters beautifully."]],
  "wr": [["他而且很聰明，也很可愛。", "他很聰明，而且也很可愛。", "而且 starts the second part."]],
  "tip": "A，而且 B · 不但 A，而且 (也) B"},
})
GRAMMAR["g_yiqian_yihou"]["ex"] = GRAMMAR["g_yiqian_yihou"]["ex"] + [
  ["我以前很胖，現在瘦了幾公斤。", "I used to be fat; now I've lost a few kilos."], ["以前我想在銀行工作，現在覺得當記者也不錯。", "I used to want to work in a bank; now I think being a reporter is nice too."],
  ["今天中午以前，我都會在家。", "I'll be home until noon today."], ["銀行下午三點半休息，所以三點以前我一定要到銀行。", "The bank closes at 3:30, so I have to get there before three."],
  ["我們是兩年以前在日本認識的。", "We met in Japan two years ago."], ["我希望一個禮拜以後，可以在英國跟他見面。", "I hope to meet him in the UK in a week."],
  ["下班以後，妳有空嗎？", "Are you free after work?"], ["我打算回日本以後，去電腦公司工作。", "After I go back to Japan, I plan to work at a computer company."]]
GRAMMAR["g_zenme_more"]["ex"] = GRAMMAR["g_zenme_more"]["ex"] + [["你昨天怎麼沒來上課？", "How come you didn't come to class yesterday?"], ["今天天氣很好，你怎麼沒出去？", "It's lovely today — how come you didn't go out?"]]
GRAMMAR["g_zhidao_renshi"]["ex"] = GRAMMAR["g_zhidao_renshi"]["ex"] + [["你們是怎麼認識的？", "How did you get to know each other?"], ["我不認識他，但是我知道他的名字。", "I don't know him, but I know his name."], ["我認識很多中文字。", "I know lots of Chinese characters."]]
GRAMMAR["g_song"]["ex"] = GRAMMAR["g_song"]["ex"] + [["這是他送我的卡片。", "This is the card he gave me."], ["我送給媽媽兩朵花。", "I gave Mom two flowers."], ["爸爸送孩子去學校。", "Dad takes the kids to school."], ["請給我一杯水。", "Please give me a glass of water."]]

DRILLS += [
 # the book's Lesson 12 exercises (pages 281–283)
 {"k": "order", "g": "g_dui", "t": ["那家", "餐廳", "太遠", "了", "，", "對我們", "都", "不方便"], "a": ["那家餐廳太遠了，對我們都不方便"], "en": "That restaurant is too far; it's inconvenient for all of us."},
 {"k": "order", "g": "g_dui", "t": ["他", "昨天", "對我", "說了很多話", "，", "可是", "有的", "我不太懂"], "a": ["他昨天對我說了很多話，可是有的我不太懂", "昨天他對我說了很多話，可是有的我不太懂"], "en": "He said a lot to me yesterday, but I didn't understand some of it."},
 {"k": "order", "g": "g_dui", "t": ["運動", "對身體", "很好", "，", "吃", "太多甜點", "對身體", "不好"], "a": ["運動對身體很好，吃太多甜點對身體不好"], "en": "Exercise is good for you; eating too many sweets is bad for you."},
 {"k": "order", "g": "g_dui", "t": ["李太太", "對", "李先生", "很好", "，", "常常要他", "下班", "以後", "多休息"], "a": ["李太太對李先生很好，常常要他下班以後多休息"], "en": "Mrs. Li is very good to Mr. Li; she often tells him to rest more after work."},
 {"k": "choose", "g": "g_guo", "q": "A：我記得你今天有中文課，你＿＿嗎？ B：還沒，我上的是晚上的課。", "o": ["上過課了", "上課過了", "沒上過課"], "a": 0},
 {"k": "choose", "g": "g_guo", "q": "A：你很不舒服吧？要不要去看醫生？ B：我＿＿，醫生給了我三天的藥。", "o": ["看過醫生了", "看醫生過了", "沒看過醫生"], "a": 0},
 {"k": "choose", "g": "g_guo", "q": "媽媽：我今天晚上要跟朋友去吃飯，不能做晚飯了。 中明：媽，妳＿＿，妳忘記了嗎？", "o": ["說過了", "過說了", "說了過"], "a": 0},
 {"k": "fix", "g": "g_guo", "o": ["我吃過早飯了。", "我沒吃過早飯了。", "我過吃早飯了。"], "a": 0},
 # 了 (completed)
 {"k": "choose", "g": "g_le_done", "q": "我昨天喝＿＿兩杯咖啡。", "o": ["了", "過", "的"], "a": 0},
 {"k": "choose", "g": "g_le_done", "q": "我已經學了四百多個中國字＿＿。", "o": ["了", "的", "過"], "a": 0},
 {"k": "fix", "g": "g_le_done", "o": ["我昨天喝兩杯咖啡了。", "我昨天喝了兩杯咖啡。", "我昨天了喝兩杯咖啡。"], "a": 1},
 {"k": "order", "g": "g_le_done", "t": ["我", "上個禮拜", "學了", "十個", "中國字"], "a": ["我上個禮拜學了十個中國字"], "en": "I learned ten characters last week."},
 {"k": "order", "g": "g_le_done", "t": ["爸爸", "已經", "買了", "一輛", "新車了"], "a": ["爸爸已經買了一輛新車了"], "en": "Dad has already bought a new car."},
 # 沒 / 還沒 / 已經 — the slides' fill-ins
 {"k": "choose", "g": "g_mei_haimei", "q": "A：現在已經十二點了，你吃午餐了嗎？　B：＿＿，所以我有一點兒餓。", "o": ["還沒", "已經", "沒有了"], "a": 0},
 {"k": "choose", "g": "g_mei_haimei", "q": "A：你寫完今天的功課了嗎？　B：我＿＿寫完了，可以休息了。", "o": ["已經", "還沒", "沒"], "a": 0},
 {"k": "choose", "g": "g_mei_haimei", "q": "電影七點開始，現在才六點半，電影＿＿開始。", "o": ["還沒", "已經", "就"], "a": 0},
 {"k": "choose", "g": "g_mei_haimei", "q": "妹妹＿＿起床，現在還在睡覺。", "o": ["還沒", "已經", "再"], "a": 0},
 {"k": "choose", "g": "g_mei_haimei", "q": "爸爸＿＿下班回家了，正在客廳看電視。", "o": ["已經", "還沒", "沒"], "a": 0},
 {"k": "choose", "g": "g_mei_haimei", "q": "A：昨天他來上課了沒有？　B：＿＿來，因為他生病了。", "o": ["沒", "還沒", "不"], "a": 0},
 {"k": "choose", "g": "g_mei_haimei", "q": "A：哥哥吃早飯了沒有？　B：＿＿，他要先運動再吃。", "o": ["還沒", "沒有了", "已經"], "a": 0},
 {"k": "fix", "g": "g_mei_haimei", "o": ["他昨天沒來了。", "他昨天沒來。", "他昨天不來了。"], "a": 1},
 {"k": "choose", "g": "g_mei_haimei", "q": "你作業寫完＿＿？", "o": ["了沒有", "沒有了", "還沒"], "a": 0},
 # 是…的
 {"k": "choose", "g": "g_shi_de", "q": "A：你們是怎麼認識的？　B：我們是上網認識＿＿。", "o": ["的", "了", "過"], "a": 0},
 {"k": "choose", "g": "g_shi_de", "q": "他＿＿坐火車去台北的，他是坐高鐵去的。", "o": ["不是", "沒", "不"], "a": 0},
 {"k": "fix", "g": "g_shi_de", "o": ["我們是上網認識。", "我們是上網認識的。", "我們上網是認識的。"], "a": 1},
 {"k": "fix", "g": "g_shi_de", "o": ["我坐火車不是來的。", "我不是坐火車來的。", "我是不坐火車來的。"], "a": 1},
 {"k": "order", "g": "g_shi_de", "t": ["我", "是", "在夜市", "買", "這件衣服的"], "a": ["我是在夜市買這件衣服的"], "en": "It was at the night market that I bought this."},
 {"k": "order", "g": "g_shi_de", "t": ["他", "是", "騎機車", "去上班的"], "a": ["他是騎機車去上班的"], "en": "He went to work by scooter."},
 # 等…再… / 先…等…再…
 {"k": "choose", "g": "g_deng_zai", "q": "我們＿＿老師來了，再開始上課。", "o": ["等", "先", "就"], "a": 0},
 {"k": "choose", "g": "g_deng_zai", "q": "我現在沒空，晚上＿＿告訴你。", "o": ["再", "又", "才"], "a": 0},
 {"k": "order", "g": "g_deng_zai", "t": ["你們", "先練習", "等老師來了", "再上課"], "a": ["你們先練習等老師來了再上課"], "en": "Practise first; class starts when the teacher arrives."},
 {"k": "order", "g": "g_deng_zai", "t": ["等", "妳決定了", "再給我", "打電話吧"], "a": ["等妳決定了再給我打電話吧"], "en": "Call me once you've decided."},
 # 給 + 人 + V
 {"k": "choose", "g": "g_gei_prep", "q": "明天是媽媽的生日，我想＿＿媽媽買一個生日禮物。", "o": ["給", "跟", "對"], "a": 0},
 {"k": "choose", "g": "g_gei_prep", "q": "如果你有問題，可以給老師＿＿。", "o": ["打電話", "說話", "回答"], "a": 0},
 {"k": "fix", "g": "g_gei_prep", "o": ["我給她不寫信。", "我不給她寫信。", "我給不她寫信。"], "a": 1},
 {"k": "order", "g": "g_gei_prep", "t": ["媽媽", "給我", "買了", "我最愛吃的", "冰淇淋"], "a": ["媽媽給我買了我最愛吃的冰淇淋"], "en": "Mom bought me my favorite ice cream."},
 # 再 / 又 — the slides' fill-ins
 {"k": "choose", "g": "g_zai_you", "q": "這個字的意思我不懂，請老師＿＿說一次。", "o": ["再", "又", "也"], "a": 0},
 {"k": "choose", "g": "g_zai_you", "q": "他上個星期感冒，這個星期＿＿生病了。", "o": ["又", "再", "才"], "a": 0},
 {"k": "choose", "g": "g_zai_you", "q": "這杯奶茶很好喝，我想＿＿喝一杯。", "o": ["再", "又", "也"], "a": 0},
 {"k": "choose", "g": "g_zai_you", "q": "你怎麼＿＿忘記帶鉛筆了？", "o": ["又", "再", "還"], "a": 0},
 {"k": "choose", "g": "g_zai_you", "q": "我昨天去了百貨公司，今天＿＿去了。", "o": ["又", "再", "就"], "a": 0},
 {"k": "choose", "g": "g_zai_you", "q": "我還沒寫完功課，寫完＿＿出去玩。", "o": ["再", "又", "了"], "a": 0},
 {"k": "fix", "g": "g_zai_you", "o": ["昨天下雨，今天再下雨了。", "昨天下雨，今天又下雨了。", "昨天下雨，今天下雨又了。"], "a": 1},
 # 認識 / 知道 — the slides' fill-in
 {"k": "choose", "g": "g_zhidao_renshi", "q": "你＿＿今天晚上有考試嗎？", "o": ["知道", "認識", "懂"], "a": 0},
 {"k": "choose", "g": "g_zhidao_renshi", "q": "我不＿＿那個女生，她是誰？", "o": ["認識", "知道", "記得"], "a": 0},
 {"k": "choose", "g": "g_zhidao_renshi", "q": "你＿＿火車站在哪裡嗎？", "o": ["知道", "認識", "見面"], "a": 0},
 # 送 / 給 / 送給
 {"k": "choose", "g": "g_song", "q": "這是他＿＿我的卡片。", "o": ["送", "給了", "對"], "a": 0},
 {"k": "choose", "g": "g_song", "q": "我＿＿你回家吧，天已經黑了。", "o": ["送", "給", "帶給"], "a": 0},
 # 用 — the book's exercise
 {"k": "choose", "g": "g_yong_prep", "q": "我沒有照相機，我都＿＿手機照相。", "o": ["用", "給", "對"], "a": 0},
 {"k": "choose", "g": "g_yong_prep", "q": "今天放假，我＿＿早起。", "o": ["不用", "沒用", "好用"], "a": 0},
 {"k": "choose", "g": "g_yong_prep", "q": "這支筆很＿＿，寫字很舒服。", "o": ["好用", "不用", "沒用"], "a": 0},
 {"k": "fix", "g": "g_yong_prep", "o": ["我寫信用中文。", "我用中文寫信。", "我中文用寫信。"], "a": 1},
 # 以前 / 以後 — the slides' fill-in (also Lesson 8)
 {"k": "choose", "g": "g_yiqian_yihou", "q": "我每天早上七點起床，吃早餐＿＿才去上課。", "o": ["以後", "以前", "的時候"], "a": 0},
 {"k": "choose", "g": "g_yiqian_yihou", "q": "我來臺灣＿＿，不會說中文。", "o": ["以前", "以後", "然後"], "a": 0},
 {"k": "choose", "g": "g_yiqian_yihou", "q": "睡覺＿＿，我都會刷牙。", "o": ["以前", "以後", "然後"], "a": 0},
 {"k": "choose", "g": "g_yiqian_yihou", "q": "畢業＿＿，我想在臺灣工作。", "o": ["以後", "以前", "的"], "a": 0},
 {"k": "choose", "g": "g_yiqian_yihou", "q": "他三年＿＿開始學中文了。", "o": ["以前", "以後", "了"], "a": 0},
 {"k": "choose", "g": "g_yiqian_yihou", "q": "我＿＿住在韓國，現在住在臺灣。", "o": ["以前", "以後", "然後"], "a": 0},
 # 當
 {"k": "choose", "g": "g_dang", "q": "我知道友美想＿＿護理師。", "o": ["當", "做", "是"], "a": 0},
 {"k": "choose", "g": "g_dang", "q": "＿＿我小的時候，我住在台北。", "o": ["當", "等", "從"], "a": 0},
 {"k": "fix", "g": "g_dang", "o": ["我以後想當記者。", "我以後想記者。", "我以後當想記者。"], "a": 0},
 # 對
 {"k": "choose", "g": "g_dui", "q": "我很喜歡這個工作，而且同事也都＿＿我很好。", "o": ["對", "給", "跟"], "a": 0},
 {"k": "choose", "g": "g_dui", "q": "我妹妹＿＿音樂特別有興趣。", "o": ["對", "給", "用"], "a": 0},
 {"k": "choose", "g": "g_dui", "q": "對我＿＿，家人最重要。", "o": ["來說", "說來", "說"], "a": 0},
 {"k": "fix", "g": "g_dui", "o": ["我有興趣中文。", "我對中文有興趣。", "我中文對有興趣。"], "a": 1},
 # 過
 {"k": "choose", "g": "g_guo", "q": "我以前在餐廳上＿＿班。", "o": ["過", "了", "的"], "a": 0},
 {"k": "choose", "g": "g_guo", "q": "A：你去過日本嗎？　B：我沒去＿＿。", "o": ["過", "了", "的"], "a": 0},
 {"k": "fix", "g": "g_guo", "o": ["我沒去過了日本。", "我沒去過日本。", "我過去日本沒。"], "a": 1},
 # 夠
 {"k": "choose", "g": "g_gou", "q": "因為太累了，常常睡得不＿＿。", "o": ["夠", "多", "好"], "a": 0},
 {"k": "choose", "g": "g_gou", "q": "這些菜＿＿了，不用再點了。", "o": ["夠", "多", "完"], "a": 0},
 # 事情 / 有事 / 沒事
 {"k": "choose", "g": "g_shiqing", "q": "他下午＿＿，不能來上課。", "o": ["有事", "沒事", "事情"], "a": 0},
 {"k": "choose", "g": "g_shiqing", "q": "A：你怎麼了？　B：＿＿，我只是有點累。", "o": ["沒事", "有事", "事情"], "a": 0},
 {"k": "choose", "g": "g_shiqing", "q": "我有一＿＿事情想告訴你。", "o": ["件", "個", "張"], "a": 0},
 # 而且
 {"k": "choose", "g": "g_erqie", "q": "這家餐廳的東西很好吃，＿＿不貴。", "o": ["而且", "但是", "所以"], "a": 0},
 {"k": "order", "g": "g_erqie", "t": ["上課", "遲到了", "而且", "沒時間", "準備考試"], "a": ["上課遲到了而且沒時間準備考試"], "en": "I was late for class and had no time to prepare for tests."},
 # 怎麼 = why (how come)
 {"k": "choose", "g": "g_zenme_more", "q": "你昨天＿＿沒來上課？", "o": ["怎麼", "怎麼樣", "什麼"], "a": 0},
]

READING += [
 {"text": "L12-6", "q": "他去過法國嗎？", "o": ["去過", "沒去過", "還沒決定"], "a": 0},
 {"text": "L12-6", "q": "他學過印尼文嗎？", "o": ["學過一點兒", "沒學過", "說得很好"], "a": 0},
 {"text": "L12-6", "q": "他當過記者嗎？", "o": ["沒有，他希望以後當記者", "當過，他是有名的記者", "當過，可是不喜歡"], "a": 0},
 {"text": "L11-0", "q": "友美現在在做什麼？", "o": ["寫卡片", "寫功課", "上網聊天"], "a": 0},
 {"text": "L11-0", "q": "友美跟新朋友是怎麼認識的？", "o": ["上網認識的", "在學校認識的", "在餐廳認識的"], "a": 0},
 {"text": "L11-0", "q": "他們差不多什麼時候聊天？", "o": ["每個晚上", "每個週末", "每天早上"], "a": 0},
 {"text": "L11-0", "q": "友美要跟他見面嗎？", "o": ["她還沒決定", "她已經見面了", "她不想見面"], "a": 0},
 {"text": "L11-1", "q": "友美為什麼覺得有點兒奇怪？", "o": ["她以前沒有這種經驗", "新朋友很奇怪", "她不喜歡他"], "a": 0},
 {"text": "L11-1", "q": "宜文有什麼辦法？", "o": ["跟友美一起去", "給新朋友打電話", "幫友美寫卡片"], "a": 0},
 {"text": "L11-1", "q": "友美打算什麼時候跟他見面？", "o": ["可能這個週末", "明天", "下個月"], "a": 0},
 {"text": "L11-2", "q": "小林友美是哪國人？", "o": ["日本人", "韓國人", "台灣人"], "a": 0},
 {"text": "L11-2", "q": "他們是怎麼認識的？", "o": ["在網路上認識的", "在學校認識的", "在餐廳認識的"], "a": 0},
 {"text": "L11-2", "q": "上個星期他寄了什麼給小林友美？", "o": ["一張卡片", "一封信", "一些照片"], "a": 0},
 {"text": "L11-2", "q": "他為什麼寄卡片給小林友美？", "o": ["約她見面", "謝謝她", "祝她生日快樂"], "a": 0},
 {"text": "L11-2", "q": "誰跟小林友美一起去約會？", "o": ["友美的同學", "她媽媽", "國安"], "a": 0},
 {"text": "L11-2", "q": "他們去的那家餐廳怎麼樣？", "o": ["很有名，菜單也很特別", "很便宜", "很遠"], "a": 0},
 {"text": "L11-2", "q": "他們在餐廳做了哪些事？", "o": ["點菜、聊天、照相", "看電影、唱歌", "寫卡片、寫功課"], "a": 0},
 {"text": "L11-2", "q": "他今天的心情為什麼很好？", "o": ["因為友美太可愛了", "因為菜很便宜", "因為考試考得很好"], "a": 0},
 {"text": "L11-2", "q": "他希望以後怎麼樣？", "o": ["有機會常常跟她見面、聊天", "不要再見面", "去日本工作"], "a": 0},
 {"text": "L12-0", "q": "國安昨天為什麼沒來上課？", "o": ["他去參加畫畫比賽", "他生病了", "他去麵包店工作"], "a": 0},
 {"text": "L12-0", "q": "友美想做什麼工作？", "o": ["護理師", "記者", "醫生"], "a": 0},
 {"text": "L12-0", "q": "宜文為什麼想當記者？", "o": ["她希望可以用中文和英文工作", "記者很有錢", "她喜歡照相"], "a": 0},
 {"text": "L12-0", "q": "中明現在覺得當什麼比較好？", "o": ["醫生", "老闆", "老師"], "a": 0},
 {"text": "L12-0", "q": "國安想要什麼樣的工作？", "o": ["每天可以準時上班、下班", "很忙的工作", "在銀行工作"], "a": 0},
 {"text": "L12-1", "q": "國安為什麼喜歡在麵包店工作？", "o": ["可以學做麵包，同事也對他很好", "錢很多", "工作時間很長"], "a": 0},
 {"text": "L12-1", "q": "國安的成績為什麼沒有問題？", "o": ["他都先做功課，再去工作", "他不寫功課", "他不上課"], "a": 0},
 {"text": "L12-1", "q": "中明以前為什麼不在餐廳工作了？", "o": ["太累了，睡得不夠，上課遲到", "老闆對他不好", "餐廳關門了"], "a": 0},
 {"text": "L12-1", "q": "國安幾點上班？", "o": ["下午四點到六點", "早上八點", "晚上九點"], "a": 0},
 {"text": "L12-2", "q": "這些父母在節目裡談什麼？", "o": ["自己的孩子", "他們的工作", "結婚的經驗"], "a": 0},
 {"text": "L12-2", "q": "現在年輕人覺得什麼比較重要？", "o": ["快樂", "結婚", "錢"], "a": 0},
 {"text": "L12-2", "q": "找工作的時候，什麼最重要？", "o": ["喜不喜歡這個工作", "錢多不多", "辦公室大不大"], "a": 0},
 {"text": "L12-2", "q": "現在年輕人喜歡在哪裡工作？", "o": ["有冷氣的辦公室", "工廠", "麵包店"], "a": 0},
 {"text": "L12-2", "q": "為什麼工廠的工人常常不夠？", "o": ["工廠裡辛苦的工作沒人要做", "工廠太遠", "工廠沒有冷氣"], "a": 0},
]

MNEMO += """
"""
