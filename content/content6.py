# -*- coding: utf-8 -*-
"""Lessons 9 我的中文課 (My Chinese class) and 10 最近感冒的人很多 (Many people got colds recently): the book's dialogues,
readings, words and grammar (時代華語 1 第9、10課) and the class slides (意思 / 有意思, 教, 非常, 那麼, 先…再…, 從…到…, 能 / 不能 /
可能 / 可以, 別的 / 其他的, 比 / 比較 / 最, 也許, 希望, 練習, 考試; 請假 / 放假 / 假日, 病假, 發燒 / 度, 醫院 words, 穿 / 戴 / 帶,
健康, 平常 / 平日 / 平時 / 時常 / 非常, 多 / 少 V, 痛, 需要, 記得 / 忘記, 要是 / 如果, 說 / 告訴, the body-part chart)."""
from content import LESSONS, GRAMMAR, DRILLS, READING, MNEMO, PEOPLE

PEOPLE += [["家樂", "Jiālè", "very smart classmate who takes calligraphy class; does a language exchange"]]
NOTE9 = "Practice text written for this site with the Lesson 9 words and the class slides."
NOTE10 = "Practice text written for this site with the Lesson 10 words and the class slides."

GRAMMAR["g_bi"]["later"] = False  # 比 is taught in Lesson 9 (練習 比 / 比較 / 最)

LESSONS += [
 {
  "id": "L9", "num": "第九課", "name": "我的中文課", "en": "My Chinese class",
  "src": "Book: 時代華語 1 第9課 (dialogues, reading, words, grammar) + the class slides",
  "words": ("句子 意思 有意思 沒意思 無聊 有趣 懂 教 真的 問 非常 聰明 笨 那麼 在 書法 毛筆 宿舍 室友 功課 作業 做功課 再 先 "
            "對面 中間 教室 能 可以 可能 用 不用 有用 沒用 字典 班 禮拜 語言 換 交換 語言交換 別的 別人 其他 比 比較 最 "
            "也許 希望 期中考 期末考 學期 上學期 下學期 開始 華語 寫 練習 日文 讀書 讀 進步 下 上 緊張 字 考試 考 分數 "
            "從 到 舒服 魚 鳥 飛 跑 走路 爬山 西瓜 香蕉 蘋果 葡萄 橘子 果汁 紅酒 汽水 奶茶").split(),
  "texts": [
   {"title": "對話一 · 在學校 (At school)", "note": "From the book, Lesson 9.", "lines": [
     ["國安", "友美，這幾個句子的意思我不太懂，妳可以教我嗎？", "Youmei, I don't quite understand these sentences. Could you teach me?"],
     ["友美", "我覺得有點兒難，我也不太懂。", "It is a little bit difficult; I don't quite understand them, either."],
     ["國安", "這課真的不好學。", "This lesson is really hard to learn."],
     ["友美", "我們可以去問家樂，他非常聰明，我想他懂。", "We can ask Jiale; he is very smart. I think he understands it."],
     ["國安", "那麼我們現在去找他。", "Then let's go and find him now."],
     ["友美", "現在他在上書法課，我們四點去吧。", "He's in calligraphy class now. Let's go at four."],
     ["國安", "可是從四點到五點半我要上英文課，六點去，怎麼樣？", "But I have English class from four to five-thirty. How about six?"],
     ["友美", "好。我先回宿舍做功課，再跟你一起去找他。", "OK. I'll go back to the dorm to do my homework first, then go and find him with you."],
   ]},
   {"title": "對話二 · 在學校 (At school)", "note": "From the book, Lesson 9.", "lines": [
     ["中明", "期中考快要到了，老師說我們可以去圖書館對面的大教室看書。", "The midterm is coming soon. The teacher said we can study in the big classroom across from the library."],
     ["家樂", "太好了！在那裡看書很舒服。我們每天都能用那間教室嗎？", "Great! Studying there is very comfortable. Can we use that classroom every day?"],
     ["中明", "我們班只能禮拜一跟禮拜二下午用。", "Our class can only use it on Monday and Tuesday afternoons."],
     ["家樂", "可是這些時間我都有語言交換，不能去。", "But I have language exchange at those times, so I can't go."],
     ["中明", "別的時間可以嗎？", "Can you do another time?"],
     ["家樂", "我朋友最近比較忙，別的時間他沒有空。", "My friend is rather busy lately; he isn't free at other times."],
     ["中明", "我們去問老師，也許他可以幫你。", "Let's ask the teacher; maybe he can help you."],
     ["家樂", "好，希望老師可以幫我。", "OK, I hope the teacher can help me."],
   ]},
   {"title": "短文 · 我喜歡學中文 (I like to learn Chinese)", "note": "From the book, Lesson 9.", "lines": [
     ["", "這個學期開始，從星期一到星期五我都有華語課，每天從上午八點四十分到中午十二點上課，下午一點寫功課，有時候也跟同學練習說中文。", "This semester I have Chinese class Monday to Friday, every day from 8:40 a.m. to 12 noon. At 1 p.m. I do my homework, and sometimes I practise speaking Chinese with my classmates."],
     ["", "最近我的台灣朋友想學日文，請我教他，我也請他教我中文。", "Lately my Taiwanese friend wants to learn Japanese and asked me to teach him, so I asked him to teach me Chinese."],
     ["", "現在我非常忙，沒有很多時間讀書，可是因為有語言交換，所以我的中文進步了。", "I'm very busy now and don't have much time to study, but because of the language exchange my Chinese has improved."],
     ["", "下個星期華語課有期中考，我有一點兒緊張，所以每天晚上都讀書，也練習寫字，希望下個星期的考試能考得很好。", "Next week there's a midterm in Chinese class. I'm a bit nervous, so I study every night and practise writing characters. I hope I can do well on next week's test."],
   ]},
   {"title": "練習 · 能、不能、可以 (What can you do?)", "note": NOTE9, "lines": [
     ["", "鳥能飛，但是人不能飛。魚能在水裡游泳，但是不能在地上走路。", "Birds can fly, but people can't. Fish can swim in water, but they can't walk on land."],
     ["A", "你今天能跟我們去爬山嗎？", "Can you go hiking with us today?"],
     ["B", "不行，我的腳很痛，今天不能爬山。", "No, my foot hurts; I can't hike today."],
     ["A", "老師，我可以出去一下嗎？", "Teacher, may I step out for a moment?"],
     ["老師", "可以。上課的時候不能玩手機喔。", "You may. You can't play on your phone during class."],
     ["A", "明天會下雨嗎？", "Will it rain tomorrow?"],
     ["B", "明天可能會下雨，我們也許不能去海邊游泳。", "It might rain tomorrow; maybe we can't go swimming at the beach."],
   ]},
   {"title": "練習 · 比、比較、最 (Which is the most expensive?)", "note": NOTE9 + " The prices come from the slides' fruit and drink pictures.", "lines": [
     ["", "西瓜是這四種水果中最貴的。香蕉比蘋果貴，葡萄比香蕉貴。", "The watermelon is the most expensive of these four fruits. Bananas are more expensive than apples, and grapes more than bananas."],
     ["", "蘋果比較便宜，西瓜比較貴。", "Apples are cheaper; watermelons are more expensive."],
     ["A", "紅酒八十元，奶茶四十五元，果汁三十五元，汽水二十五元。你想喝什麼？", "Red wine is 80, milk tea 45, juice 35, soda 25. What would you like to drink?"],
     ["B", "紅酒最貴，汽水最便宜。我想喝奶茶，奶茶比果汁貴一點，可是比較好喝。", "Red wine is the most expensive and soda the cheapest. I'd like milk tea; it's a bit more expensive than juice, but it tastes better."],
   ]},
   {"title": "練習 · 這個字是什麼意思？ (What does it mean?)", "note": NOTE9, "lines": [
     ["A", "「流行」是什麼意思？", "What does 流行 mean?"],
     ["B", "就是現在很多人喜歡的意思。", "It means something lots of people like right now."],
     ["A", "那「容易」呢？", "And 容易?"],
     ["B", "容易的意思是不難。這本書很容易懂，很有意思。", "容易 means not difficult. This book is easy to understand and very interesting."],
     ["A", "一個人逛百貨公司真沒意思，我們一起去吧！", "Window-shopping alone is really boring — let's go together!"],
   ]},
  ],
  "grammar": ["g_zai_prog", "g_cong_dao_time", "g_xian_zai", "g_neng", "g_bi", "g_bijiao", "g_name", "g_yisi", "g_bie_de", "g_xiwang"],
 },
 {
  "id": "L10", "num": "第十課", "name": "最近感冒的人很多", "en": "Many people got colds recently",
  "src": "Book: 時代華語 1 第10課 (dialogues, reading, words, grammar) + the class slides",
  "words": ("感冒 請假 放假 假日 假期 病假 事假 有事 真 假 發燒 度 溫度 體溫 醫生 醫院 護士 病人 看病 看醫生 生病 跟 戴 口罩 "
            "洗 手 手指 手指頭 健康 好處 很少 平常 平日 平時 時常 非常 注意 對 多 少 身體 帶 穿 蘋果 香蕉 水果 "
            "咳嗽 頭 頭髮 痛 疼 鼻子 嘴巴 臉 耳朵 眼睛 眼鏡 牙齒 牙醫 肚子 腳 背 腿 心臟 乾淨 髒 需要 藥 藥局 會 記得 忘記 "
            "要是 如果 就 不舒服 打電話 接電話 電話 號碼 擔心 告訴 說 話 好了 帽子 手套 外套 休息").split(),
  "texts": [
   {"title": "對話一 · 國安今天要請假 (Guoan needs a day off)", "note": "From the book, Lesson 10.", "lines": [
     ["元真", "老師，國安今天要請假。他發燒了，不能來上課。", "Teacher, Guoan needs a day off today. He has a fever and can't come to class."],
     ["老師", "他發燒了？那他應該去看醫生。", "He has a fever? Then he should see a doctor."],
     ["元真", "國安跟我說，他今天要去看醫生，他家附近有一家不錯的醫院。", "Guoan told me he's going to see a doctor today; there's a good hospital near his home."],
     ["老師", "最近很多人感冒，你們要戴口罩，也要常常洗手。", "Lots of people have colds lately. You should wear a mask and wash your hands often."],
     ["元真", "老師，我很健康，不常生病。", "Teacher, I'm very healthy; I don't get sick often."],
     ["老師", "平常不生病的人也要注意。", "People who don't usually get sick should be careful too."],
     ["元真", "對，我應該多注意身體健康。", "Right, I should pay more attention to my health."],
     ["老師", "妳可以帶一些水果去看國安，跟他說應該多喝水，也要多休息。", "You can take some fruit to visit Guoan, and tell him to drink more water and get more rest."],
     ["元真", "好，我明天帶一些蘋果去看他。", "OK, I'll take some apples to see him tomorrow."],
   ]},
   {"title": "對話二 · 看醫生 (At the doctor's)", "note": "From the book, Lesson 10.", "lines": [
     ["醫生", "你覺得哪裡不舒服？", "Where don't you feel well?"],
     ["國安", "我咳嗽、頭痛，鼻子也不舒服。", "I'm coughing and have a headache, and my nose doesn't feel good either."],
     ["醫生", "最近天氣冷了，很多人感冒了。", "It's got cold lately; lots of people have caught colds."],
     ["國安", "對啊！聽說我們學校感冒、發燒的學生很多。", "Right! I heard lots of students at our school have colds and fevers."],
     ["醫生", "最近也有很多人肚子痛。", "Lately lots of people have stomachaches too."],
     ["國安", "是因為吃的東西不乾淨嗎？", "Is it because the food isn't clean?"],
     ["醫生", "不是，這也是因為感冒。", "No, that's also because of the cold."],
     ["國安", "請問我需要吃藥嗎？", "Excuse me, do I need to take medicine?"],
     ["醫生", "我會給你三天的藥。你要記得多喝一點兒水，要是發燒了，就吃紅色的藥。", "I'll give you three days of medicine. Remember to drink more water, and if you get a fever, take the red medicine."],
     ["國安", "好，謝謝醫生。", "OK, thank you, doctor."],
   ]},
   {"title": "短文 · 我的同學感冒了 (My classmate has a cold)", "note": "From the book, Lesson 10.", "lines": [
     ["", "最近感冒的人很多，我的同學國安也感冒了，今天開始發燒了。", "Lots of people have colds lately. My classmate Guoan caught one too, and today he started running a fever."],
     ["", "他打電話跟我說，他不能來上課，請我幫他請假。", "He called me to say he can't come to class and asked me to ask for leave for him."],
     ["", "我很擔心他，請他去看醫生，也告訴他要聽醫生的話，不要忘記多喝水、多休息。", "I'm worried about him, so I asked him to see a doctor and told him to listen to the doctor and not forget to drink more water and rest more."],
     ["", "他說他會去看醫生，請我們不要擔心，如果他好了，就會來學校上課。", "He said he'll see a doctor and asked us not to worry; when he's better, he'll come back to class."],
     ["", "今天我要帶一些水果去看他，也會跟他說今天的功課。", "Today I'm taking some fruit to see him, and I'll tell him about today's homework."],
     ["", "我們都希望他明天能回學校上課。", "We all hope he can come back to school tomorrow."],
   ]},
   {"title": "練習 · 請假、放假 (Days off)", "note": NOTE10, "lines": [
     ["A", "我感冒了，今天要請病假。", "I've caught a cold; I'm taking sick leave today."],
     ["B", "你發燒了嗎？體溫幾度？", "Do you have a fever? What's your temperature?"],
     ["A", "三十八度。醫生叫我多喝水、多休息。", "Thirty-eight degrees. The doctor told me to drink more water and rest more."],
     ["B", "那你好好休息吧。對了，中秋節我們放假一天，你要去哪裡玩？", "Then get some good rest. By the way, we have a day off for the Moon Festival — where will you go?"],
     ["A", "假日的時候，我喜歡在家休息。", "On holidays I like to rest at home."],
   ]},
   {"title": "練習 · 穿、戴、帶 (Wear and bring)", "note": NOTE10, "lines": [
     ["A", "今天外面很冷，你怎麼沒有穿外套？", "It's cold outside today — why aren't you wearing a coat?"],
     ["B", "我忘了帶。", "I forgot to bring it."],
     ["A", "你為什麼戴口罩？", "Why are you wearing a mask?"],
     ["B", "因為我感冒了。騎摩托車的時候，也一定要戴安全帽。", "Because I have a cold. And on a motorbike you must wear a helmet."],
     ["A", "看書的時候，我要戴眼鏡。天氣很冷，出門要戴手套、戴帽子。", "When I read I need to wear glasses. When it's cold, wear gloves and a hat when you go out."],
   ]},
   {"title": "練習 · 多喝水、少喝汽水 (More and less)", "note": NOTE10, "lines": [
     ["", "身體不好，應該多運動。汽水應該少喝。", "If your health isn't good, you should exercise more. You should drink less soda."],
     ["", "天氣很熱，要多喝水。想學好中文，就要多練習。", "When it's hot, drink more water. If you want to learn Chinese well, practise more."],
     ["", "晚上不要吃太多東西。睡覺以前，應該少喝咖啡。", "Don't eat too much at night. Before bed you should drink less coffee."],
     ["", "爺爺八十歲了，他每天運動，所以身體很健康。多吃水果對健康有好處。", "Grandpa is eighty; he exercises every day, so he's very healthy. Eating more fruit is good for your health."],
   ]},
  ],
  "grammar": ["g_gen_prep", "g_de_clause", "g_duo_shao_v", "g_hui", "g_ruguo", "g_dai_chuan", "g_shuo_gaosu", "g_jia"],
 },
]

GRAMMAR.update({
 "g_cong_dao_time": {"t": "從…到… — from … to … (time)", "p": "從 + time 1 + 到 + time 2 (+ 都) + V",
  "x": "從…到… also marks a stretch of time: 從星期一到星期五 Monday to Friday, 從八點到十二點 8 to 12. "
       "The time phrase goes before the verb, and 都 often follows to say 'the whole time': 我從早上到晚上都沒有空. "
       "(Lesson 7 used 從…到… for places: 從學校走到火車站.)",
  "ex": [["這裡的春天是從二月到四月。", "Spring here is from February to April."], ["今天我從上午九點到下午五點都有課。", "Today I have class from 9 a.m. to 5 p.m."],
         ["我明天從早上到晚上都沒有空，後天可以嗎？", "I'm busy from morning to night tomorrow — is the day after OK?"], ["可是從四點到五點半我要上英文課。", "But from four to five-thirty I have English class."],
         ["圖書館從星期一到星期五都開門。", "The library is open Monday to Friday."], ["從台北到高雄，坐高鐵要一個半小時。", "From Taipei to Kaohsiung takes an hour and a half by high-speed rail."]],
  "wr": [["我上課從八點到十二點。", "我從八點到十二點上課。", "The time phrase comes before the verb."]],
  "tip": "從 time 到 time + 都 + V — the time phrase goes before the verb"},
 "g_neng": {"t": "能 — can (able to, allowed to, possible) · 不能 · 能不能", "p": "能 / 不能 + V　·　能不能 + V？",
  "x": "能 means 'can' in three ways: (1) you are physically able: 鳥能飛，人不能飛. (2) it's allowed (like 可以, mostly in questions and with 不能): 上課的時候不能看手機. "
       "(3) circumstances let it happen: 今天有課，不能跟你們去玩. Ask with 能不能…？ or …能…嗎？ "
       "Compare: 會 = a skill you learned (我會游泳), 可以 = permission (我可以進來嗎？), 可能 = maybe (明天可能下雨).",
  "ex": [["鳥能飛，人不能飛。", "Birds can fly; people can't."], ["他現在只能走，不能跑。", "Right now he can only walk, not run."],
         ["我不能喝太多咖啡，因為不能睡覺。", "I can't drink too much coffee, because then I can't sleep."], ["現在是上課時間，老師說我們不能看手機。", "It's class time; the teacher says we can't look at our phones."],
         ["A：我能在這裡用電腦嗎？B：可以，沒問題。", "May I use the computer here? — Yes, no problem."], ["今天我有中文課，不能跟你們去玩。", "I have Chinese class today, so I can't go out with you."],
         ["A：那個地方很遠，我們十點鐘能到嗎？B：沒問題，坐捷運很快。", "That place is far — can we get there by ten? — No problem, the MRT is fast."],
         ["你明天能不能來上課？", "Can you come to class tomorrow?"]],
  "wr": [["我能說中文，我學了一年。", "我會說中文，我學了一年。", "A skill you learned is 會."], ["明天能下雨。", "明天可能會下雨。", "'Maybe' is 可能."], ["我不可能去，我很忙。", "我不能去，我很忙。", "Busy → circumstances don't allow: 不能."]],
  "tip": "能 able / allowed / possible · 會 learned skill · 可以 permission · 可能 maybe"},
 "g_bijiao": {"t": "比較 — rather, more (comparing without 比)", "p": "S + (V 得) + 比較 + Vs",
  "x": "When both things are clear from the context, 比較 + adjective is enough: 今天的天氣比較熱 (hotter than usual), 哥哥跑得比較快 (runs faster). "
       "Ask with …比較…，還是…比較…？ To name both things use 比: 哥哥比弟弟高. The most of all is 最: 西瓜最貴.",
  "ex": [["今天的天氣比較熱。", "It's hotter today."], ["哥哥跑得比較快。", "Elder brother runs faster."], ["A：誰比較瘦？B：姊姊比較瘦，妹妹比較胖。", "Who's thinner? — The elder sister is thinner, the younger one fatter."],
         ["A：坐飛機比較舒服，還是坐車比較舒服？B：我覺得坐飛機比較舒服。", "Is flying more comfortable, or driving? — I think flying is more comfortable."],
         ["我朋友最近比較忙，別的時間他沒有空。", "My friend is rather busy lately; he isn't free at other times."], ["坐公車比坐計程車便宜。坐公車比較便宜。", "The bus is cheaper than a taxi. The bus is cheaper."],
         ["西瓜是這四種水果中最貴的。", "Watermelon is the most expensive of these four fruits."]],
  "wr": [["哥哥比較弟弟高。", "哥哥比弟弟高。", "With both people named, use 比."], ["他跑比較快。", "他跑得比較快。", "Verb + 得 + 比較 + adjective."]],
  "tip": "A 比 B + Vs · (only one named) 比較 + Vs · of all: 最 + Vs"},
 "g_name": {"t": "那麼 — then, in that case · 那麼 + adjective — so", "p": "(A says something) → 那(麼)，… · 怎麼那麼 + Vs？",
  "x": "那(麼) at the start of a reply means 'then, in that case' and picks up what the other person just said: A：我今天好累。B：那麼，我們不要出去玩了。 "
       "Before an adjective it means 'so': 今天怎麼那麼熱？ 中文沒有那麼難 (not that hard).",
  "ex": [["你不想坐公車，那(麼)我們坐計程車吧。", "You don't want to take the bus? Then let's take a taxi."], ["A：我不喜歡喝咖啡。B：那麼，你喝茶吧！", "I don't like coffee. — Then have tea!"],
         ["A：我明天要回國。B：那麼，你什麼時候回來？", "I'm going home tomorrow. — Then when are you coming back?"], ["那麼我們現在去找他。", "Then let's go find him now."],
         ["今天怎麼那麼熱？", "Why is it so hot today?"], ["中文沒有那麼難。", "Chinese isn't that hard."]],
  "wr": [["我不會游泳。— 所以你會打網球嗎？", "我不會游泳。— 那麼，你會打網球嗎？", "Picking up the other person's words: 那麼."]],
  "tip": "那麼 = then (reply) · 那麼 + Vs = so · 沒有那麼 + Vs = not that…"},
 "g_yisi": {"t": "意思 — meaning · …是什麼意思？ · 有意思 / 沒意思", "p": "X 是什麼意思？— X 的意思是…　·　很有意思 / 真沒意思",
  "x": "Ask what a word means with …是什麼意思？ and answer with …的意思是… or 就是…的意思. "
       "有意思 means interesting (= 有趣), 沒意思 means boring (= 無聊). Don't put 很 before 沒意思: say 真沒意思 or 很無聊.",
  "ex": [["這個句子的意思是什麼？妳知道嗎？", "What does this sentence mean? Do you know?"], ["A：「流行」是什麼意思？B：就是現在很多人喜歡的意思。", "What does 流行 mean? — It means something lots of people like right now."],
         ["容易的意思是不難。", "容易 means 'not difficult'."], ["逛街的意思是去商店看一看。", "逛街 means going to look around the shops."],
         ["這本書很有意思。", "This book is very interesting."], ["一個人逛百貨公司沒意思。", "Window-shopping alone is boring."]],
  "wr": [["這個字有什麼意思？", "這個字是什麼意思？", "To ask the meaning: 是什麼意思."], ["這部電影很沒意思。", "這部電影真沒意思。", "沒意思 already means 'not interesting'."]],
  "tip": "是什麼意思？ what does it mean · 有意思 interesting · 沒意思 boring"},
 "g_bie_de": {"t": "別的 / 其他的 / 別人 — other, else, others", "p": "別的 + N　·　別人　·　其他的 (+ N)",
  "x": "別的 + noun = another, a different one: 別的時間, 別的顏色. 別人 = other people. 其他的 = the other ones, the rest (of a group already mentioned): "
       "有些學生去圖書館，其他的學生在教室裡看書. On its own, 別 + verb means 'don't': 別玩手機！",
  "ex": [["別的時間可以嗎？", "Is another time OK?"], ["我只想喝茶，別的飲料我都不想喝。", "I only want tea; I don't want any other drink."], ["這裡只有我，沒有別人。", "There's only me here, nobody else."],
         ["這件衣服太貴了，有沒有別的？", "This one is too expensive — do you have another?"], ["我不喜歡黃色，有沒有別的顏色？", "I don't like yellow — is there another color?"],
         ["有些學生去圖書館，其他的學生在教室裡看書。", "Some students went to the library; the others are studying in the classroom."], ["別玩手機！", "Stop playing on your phone!"]],
  "wr": [["我想看別書。", "我想看別的書。", "別的 + noun."]],
  "tip": "別的 + N another · 別人 other people · 其他的 the rest · 別 + V don't"},
 "g_xiwang": {"t": "希望 — to hope (that) …", "p": "希望 + sentence　·　希望 + 人 + V　·　希望 + 可以 / 能 + V",
  "x": "希望 is followed by what you hope for — a whole sentence, a person + verb, or 可以 / 能 + verb: 希望老師可以幫我, 我希望明年能去美國.",
  "ex": [["好，希望老師可以幫我。", "OK, I hope the teacher can help me."], ["我希望明年可以去英國學英文。", "I hope I can go to the UK to study English next year."],
         ["我希望明天不要下雨。", "I hope it won't rain tomorrow."], ["媽媽希望我早一點回家。", "Mom hopes I'll come home a bit earlier."],
         ["希望下個星期的考試能考得很好。", "I hope I do well on next week's test."], ["我們都希望他明天能回學校上課。", "We all hope he can come back to class tomorrow."]],
  "wr": [["我希望去日本明年。", "我希望明年去日本。", "Time words go before the verb."]],
  "tip": "希望 + (人) + 可以 / 能 + V"},
 "g_gen_prep": {"t": "跟 — with · (talk) to · from", "p": "跟 + 人 + V　·　跟 + 人 + 說　·　跟 + 人 + 學 / 要 / 買",
  "x": "跟 + person comes before the verb and means (1) together with: 我跟朋友吃飯; (2) to, when you talk: 他跟我說…, 跟老師請假; (3) from, when you learn, ask for or buy: 我跟李老師學書法, 跟爸媽要錢. "
       "Words like 要, 想, 不, 常常 go before 跟: 我明天要跟同學去圖書館.",
  "ex": [["我喜歡跟家人去海邊玩。", "I like going to the beach with my family."], ["他跟家人說英文，跟同學說中文。", "He speaks English with his family and Chinese with his classmates."],
         ["計程車司機跟我說：「去機場1,200塊錢。」", "The taxi driver told me: 'To the airport is 1,200 dollars.'"], ["我明天不能來上課，今天要先跟老師請假。", "I can't come to class tomorrow, so I have to ask the teacher for leave today."],
         ["我跟李老師學書法。", "I learn calligraphy from Teacher Li."], ["他二十歲了，不跟爸媽要錢了。", "He's twenty now and no longer asks his parents for money."], ["國安跟我說，他今天要去看醫生。", "Guoan told me he's going to see a doctor today."]],
  "wr": [["我說跟他。", "我跟他說。", "跟 + person comes before the verb."], ["我跟他不去。", "我不跟他去。", "不 goes before 跟."]],
  "tip": "跟 + person + verb: with · to · from"},
 "g_de_clause": {"t": "Clause + 的 + noun — the … that …", "p": "Clause 的 N　·　V(O) 的 N　·　Clause 的 這/那 + M + N",
  "x": "To describe a noun with a whole clause, put the clause first, then 的, then the noun: 我寫的字 (the characters I wrote), 媽媽給我的蘋果 (the apple mom gave me), "
       "感冒的人 (people who have a cold), 會做飯的孩子 (a child who can cook). This/that + measure word can come after 的: 戴口罩的這位醫生. "
       "If everyone knows the noun, it can be left out: 這是我媽媽送我的（書）.",
  "ex": [["媽媽買的蘋果非常好吃。", "The apples Mom bought are delicious."], ["他唱的歌很好聽，是哪國歌？", "The song he sang is lovely — which country's song is it?"], ["我不懂他們說的話，你懂嗎？", "I don't understand what they're saying — do you?"],
         ["在台北坐捷運的人很多。", "Lots of people take the MRT in Taipei."], ["會說中文的人不一定會教中文。", "People who can speak Chinese can't necessarily teach it."], ["常常生病的人要注意身體健康。", "People who often get sick should look after their health."],
         ["我太太買的那件衣服好貴！", "That dress my wife bought is so expensive!"], ["在跳舞的那些學生都是我的朋友。", "Those students who are dancing are all my friends."], ["最近感冒的人很多。", "Lots of people have colds lately."]],
  "wr": [["我喜歡的人吃水果。", "我喜歡吃水果的人。", "The clause comes before 的 and the noun."], ["媽媽買蘋果很好吃。", "媽媽買的蘋果很好吃。", "Clause + 的 + noun."]],
  "tip": "what you say about the noun + 的 + noun"},
 "g_duo_shao_v": {"t": "多 / 少 + verb — do more / do less", "p": "(應該 / 要) 多 + V　·　少 + V",
  "x": "多 or 少 before a verb gives advice: do more of it / do less of it. 多運動, 多喝水, 少看手機, 少吃一點. It's often used with 應該 or 要.",
  "ex": [["你應該多運動，少喝一點兒酒。", "You should exercise more and drink a bit less alcohol."], ["我發燒了，醫生跟我說要多喝水、多休息、少看手機。", "I have a fever; the doctor told me to drink more water, rest more and use my phone less."],
         ["我們學習語言，平常應該要多聽、多說、多寫、多練習。", "When we learn a language, we should listen, speak, write and practise more."], ["我最近太胖了，應該多運動，少吃一點飯。", "I've gotten too heavy lately; I should exercise more and eat a bit less."],
         ["跟他說應該多喝水，也要多休息。", "Tell him he should drink more water and rest more."], ["汽水應該少喝。", "You should drink less soda."]],
  "wr": [["你應該運動多。", "你應該多運動。", "多 / 少 go before the verb."]],
  "tip": "多 + V = do more · 少 + V = do less"},
 "g_ruguo": {"t": "要是 / 如果…，就… — if …, then …", "p": "要是 / 如果 + S1 + V1，(S2) + 就 + V2",
  "x": "要是 and 如果 both mean 'if'. The if-part comes first, then the result with 就 (就 goes after the subject of the second part, before the verb). "
       "If both parts have the same subject, say it only once: 如果你想吃，就多吃一點吧！",
  "ex": [["要是他不去，我們就不要去了。", "If he's not going, then we won't go."], ["如果明天天氣不好，我們就不要去游泳了。", "If the weather's bad tomorrow, we won't go swimming."],
         ["要是我有車，就可以開車去上課。", "If I had a car, I could drive to class."], ["如果明天要來的人很多，我就多買一點兒飲料跟蛋糕。", "If lots of people are coming tomorrow, I'll buy more drinks and cake."],
         ["要是發燒了，就吃紅色的藥。", "If you get a fever, take the red medicine."], ["如果他好了，就會來學校上課。", "If he's better, he'll come to class."], ["要是你不知道怎麼走，就問老師。", "If you don't know the way, ask the teacher."]],
  "wr": [["如果明天下雨，就我們不去。", "如果明天下雨，我們就不去。", "就 goes after the subject, before the verb."]],
  "tip": "如果 / 要是 …，S + 就 + V"},
 "g_dai_chuan": {"t": "穿 / 戴 / 帶 — wear clothes · wear accessories · bring", "p": "穿 + 衣服 / 褲子 / 鞋子　·　戴 + 眼鏡 / 帽子 / 口罩 / 手套 / 手錶　·　帶 + 東西",
  "x": "穿 is for clothes you put your body into: 衣服, 外套, 褲子, 裙子, 鞋子, 襪子. 戴 (dài) is for things you put ON: glasses, a hat, a mask, gloves, a watch, a helmet. "
       "帶 (also dài!) means to bring or take along: 帶課本, 帶錢, 帶水果去看他. Same sound, different character — 戴 has the 戈 shape, 帶 has 巾 cloth at the bottom.",
  "ex": [["最近很多人感冒，你們要戴口罩，也要常常洗手。", "Lots of people have colds; wear a mask and wash your hands often."], ["我看書的時候要戴眼鏡。", "I wear glasses when I read."],
         ["天氣很冷，出門要戴手套、戴帽子。", "It's cold — wear gloves and a hat when you go out."], ["今天很冷，我穿了一件外套。", "It's cold today; I'm wearing a coat."], ["他今天穿一條黑色的褲子。", "He's wearing black pants today."],
         ["騎摩托車一定要戴安全帽。", "On a motorbike you must wear a helmet."], ["明天有書法課，我要帶毛筆去學校。", "There's calligraphy class tomorrow; I'll take my brush to school."], ["妳可以帶一些水果去看國安。", "You can take some fruit to visit Guoan."]],
  "wr": [["他穿眼鏡。", "他戴眼鏡。", "Glasses are 戴."], ["我戴一件外套。", "我穿一件外套。", "Clothes are 穿."], ["別忘了戴課本。", "別忘了帶課本。", "Bring = 帶."]],
  "tip": "穿 clothes · 戴 glasses / hat / mask / gloves / watch · 帶 bring"},
 "g_shuo_gaosu": {"t": "說 / 跟…說 / 告訴 — say, tell", "p": "說 + what　·　跟 + 人 + 說 + what　·　告訴 + 人 + what",
  "x": "告訴 always has the person right after it: 告訴我, 告訴他們. 說 doesn't take a person after it — to say it to someone, use 跟 + person + 說. "
       "說話 means to talk; 話 means words or advice: 聽醫生的話 (listen to the doctor).",
  "ex": [["他說西瓜很甜。他告訴我西瓜很甜。", "He said the watermelon is sweet. He told me the watermelon is sweet."], ["老師說星期五要上課。", "The teacher said there's class on Friday."],
         ["老師告訴我們星期五要上課。", "The teacher told us there's class on Friday."], ["我跟老師說我今天生病了。", "I told the teacher I'm sick today."],
         ["你可以告訴我怎麼去火車站嗎？", "Can you tell me how to get to the train station?"], ["也告訴他要聽醫生的話。", "And told him to listen to the doctor."]],
  "wr": [["我說他明天沒有課。", "我告訴他明天沒有課。", "To tell a person: 告訴 + person (or 跟 + person + 說)."], ["他告訴：「我很忙。」", "他說：「我很忙。」", "告訴 needs a person after it."]],
  "tip": "說 something · 跟 someone 說 · 告訴 someone something"},
 "g_jia": {"t": "假 — 請假 · 放假 · 假日 · 假期 · 病假 · 事假", "p": "跟 + 人 + 請假　·　請 + 時間 + 假　·　…放假",
  "x": "請假 = ask for (a day) off; it splits: 請了三天假. 放假 = to have a holiday (the school or company closes). 假日 = a day off, 假期 = a longer vacation. "
       "病假 = sick leave, 事假 = personal leave (有事 = something came up). 假 on its own also means fake: 假花.",
  "ex": [["老師，國安今天要請假。", "Teacher, Guoan needs a day off today."], ["我明天請假。我請了三天假。", "I'm taking tomorrow off. I took three days off."], ["中秋節放假一天。", "We get a day off for the Moon Festival."],
         ["我感冒了，今天要請病假。", "I've got a cold; I'm taking sick leave today."], ["他因為家裡有事，請了一天事假。", "Something came up at home, so he took a day of personal leave."],
         ["假日我喜歡在家休息。", "On days off I like to rest at home."], ["這個假期我想去日本旅行。", "This vacation I want to travel to Japan."], ["這是真花，不是假花。", "These are real flowers, not fake ones."]],
  "wr": [["我明天放假，因為我生病了。", "我明天請假，因為我生病了。", "You ask for leave (請假); the school 放假."]],
  "tip": "請假 ask for leave · 放假 have a holiday · 病假 sick · 事假 personal · 假日 / 假期"},
})
# the book's Lesson 10 會 = will: add the book's examples to the existing point
GRAMMAR["g_hui"]["ex"] = GRAMMAR["g_hui"]["ex"] + [
  ["老師：你明天要記得帶毛筆來學校。學生：好，我會帶毛筆來。", "Remember to bring your brush tomorrow. — OK, I will."],
  ["孩子：媽，妳要幫我買襪子嗎？媽媽：我今天會去百貨公司幫你買。", "Mom, will you buy me socks? — I'll go to the department store and buy them today."],
  ["醫生：我會給你三天的藥。", "Doctor: I'll give you three days of medicine."], ["他明天沒有空，不會來我們家。", "He's not free tomorrow; he won't come to our place."]]
GRAMMAR["g_zai_prog"]["ex"] = GRAMMAR["g_zai_prog"]["ex"] + [
  ["現在他在上書法課。", "He's in calligraphy class right now."], ["A：你在做什麼？B：我在做功課。", "What are you doing? — I'm doing homework."], ["A：他們在做什麼？B：他們在騎腳踏車。", "What are they doing? — They're riding bikes."]]
GRAMMAR["g_xian_zai"]["ex"] = GRAMMAR["g_xian_zai"]["ex"] + [
  ["我先回宿舍做功課，再跟你一起去找他。", "I'll go back to the dorm to do homework first, then go find him with you."], ["A：你們兩個人，誰先說？B：他先說，我再說。", "Which of you two speaks first? — He'll speak first, then me."],
  ["我想先去百貨公司買東西，再去朋友家。", "I want to go shopping at the department store first, then go to my friend's."]]

DRILLS += [
 # 能 / 不能 — the slides' fill-ins
 {"k": "choose", "g": "g_neng", "q": "魚＿＿在水裡游泳，但是不能在地上走路。", "o": ["能", "不能", "會"], "a": 0},
 {"k": "choose", "g": "g_neng", "q": "小鳥能飛，但是小狗＿＿飛。", "o": ["不能", "能", "可能"], "a": 0},
 {"k": "choose", "g": "g_neng", "q": "我昨天生病了，今天好多了，已經＿＿去上學了。", "o": ["能", "不能", "可能"], "a": 0},
 {"k": "choose", "g": "g_neng", "q": "我的眼睛不舒服，今天＿＿看太久的電腦。", "o": ["不能", "能", "會"], "a": 0},
 {"k": "choose", "g": "g_neng", "q": "A：你今天能跟我們去爬山嗎？　B：不行，我的腳痛，今天＿＿爬山。", "o": ["不能", "能", "可以"], "a": 0},
 {"k": "choose", "g": "g_neng", "q": "A：你現在能喝冰水嗎？　B：不行，醫生說我＿＿喝冰水。", "o": ["不能", "能", "會"], "a": 0},
 {"k": "choose", "g": "g_neng", "q": "現在是上課時間，老師說我們＿＿看手機。", "o": ["不能", "能", "會"], "a": 0},
 {"k": "choose", "g": "g_neng", "q": "明天＿＿會下雨，我們帶雨傘吧。", "o": ["可能", "能", "可以"], "a": 0},
 {"k": "choose", "g": "g_neng", "q": "老師，我＿＿進來嗎？", "o": ["可以", "會", "可能"], "a": 0},
 {"k": "choose", "g": "g_neng", "q": "我學了一年中文，我＿＿說一點中文。", "o": ["會", "可能", "要是"], "a": 0},
 {"k": "fix", "g": "g_neng", "o": ["明天能下雨。", "明天可能會下雨。", "明天會能下雨。"], "a": 1},
 {"k": "order", "g": "g_neng", "t": ["我們班", "只能", "禮拜一", "跟禮拜二", "下午用"], "a": ["我們班只能禮拜一跟禮拜二下午用"], "en": "Our class can only use it on Monday and Tuesday afternoons."},
 # 從…到… (time)
 {"k": "choose", "g": "g_cong_dao_time", "q": "我每天＿＿早上八點＿＿下午五點在公司上班。", "o": ["從 / 到", "到 / 從", "先 / 再"], "a": 0},
 {"k": "choose", "g": "g_cong_dao_time", "q": "圖書館從星期一到星期五＿＿開門。", "o": ["都", "也", "再"], "a": 0},
 {"k": "order", "g": "g_cong_dao_time", "t": ["我", "從四點", "到五點半", "要上", "英文課"], "a": ["我從四點到五點半要上英文課"], "en": "I have English class from four to five-thirty."},
 {"k": "fix", "g": "g_cong_dao_time", "o": ["我上課從八點到十二點。", "我從八點到十二點上課。", "從八點我上課到十二點。"], "a": 1},
 # 先…再…
 {"k": "choose", "g": "g_xian_zai", "q": "我們＿＿吃飯，＿＿上課。", "o": ["先 / 再", "再 / 先", "從 / 到"], "a": 0},
 {"k": "order", "g": "g_xian_zai", "t": ["我", "先回宿舍", "做功課", "再跟你", "一起去", "找他"], "a": ["我先回宿舍做功課再跟你一起去找他"], "en": "I'll go back to the dorm to do homework first, then go find him with you."},
 # 比 / 比較 / 最 — the slides' fruit prices
 {"k": "choose", "g": "g_bijiao", "q": "西瓜是這四種水果中＿＿貴的。", "o": ["最", "比", "很"], "a": 0},
 {"k": "choose", "g": "g_bijiao", "q": "香蕉＿＿蘋果貴。", "o": ["比", "最", "比較"], "a": 0},
 {"k": "choose", "g": "g_bijiao", "q": "葡萄＿＿貴，香蕉比較便宜。", "o": ["比較", "比", "最"], "a": 0},
 {"k": "choose", "g": "g_bijiao", "q": "A：誰比較瘦？　B：姊姊＿＿瘦，妹妹比較胖。", "o": ["比較", "比", "最"], "a": 0},
 {"k": "fix", "g": "g_bijiao", "o": ["哥哥比較弟弟高。", "哥哥比弟弟高。", "哥哥高比弟弟。"], "a": 1},
 {"k": "fix", "g": "g_bijiao", "o": ["他跑比較快。", "他跑得比較快。", "他比較跑得快。"], "a": 1},
 # 那麼
 {"k": "choose", "g": "g_name", "q": "A：我今天好累啊。　B：＿＿，我們不要出去玩了。", "o": ["那麼", "所以", "因為"], "a": 0},
 {"k": "choose", "g": "g_name", "q": "今天怎麼＿＿熱？", "o": ["那麼", "那", "哪"], "a": 0},
 # 意思 / 有意思 / 沒意思
 {"k": "choose", "g": "g_yisi", "q": "A：「流行」是什麼＿＿？　B：就是現在很多人喜歡的意思。", "o": ["意思", "有意思", "問題"], "a": 0},
 {"k": "choose", "g": "g_yisi", "q": "這部電影真＿＿，我看了一半就睡著了。", "o": ["沒意思", "有意思", "意思"], "a": 0},
 {"k": "choose", "g": "g_yisi", "q": "這本書很＿＿，我很喜歡看。", "o": ["有意思", "沒意思", "意思"], "a": 0},
 # 別的 / 其他的
 {"k": "choose", "g": "g_bie_de", "q": "我不喜歡黃色，有沒有＿＿顏色？", "o": ["別的", "別人", "別"], "a": 0},
 {"k": "choose", "g": "g_bie_de", "q": "這裡只有我，沒有＿＿。", "o": ["別人", "別的", "其他"], "a": 0},
 {"k": "choose", "g": "g_bie_de", "q": "有些學生去圖書館，＿＿學生在教室裡看書。", "o": ["其他的", "別人", "別"], "a": 0},
 # 希望
 {"k": "choose", "g": "g_xiwang", "q": "下星期有期中考，我＿＿考試能考得很好。", "o": ["希望", "擔心", "告訴"], "a": 0},
 {"k": "order", "g": "g_xiwang", "t": ["我", "希望", "明年", "可以", "去英國", "學英文"], "a": ["我希望明年可以去英國學英文"], "en": "I hope I can go to the UK to study English next year."},
 # 跟
 {"k": "choose", "g": "g_gen_prep", "q": "我明天不能來上課，今天要先＿＿老師請假。", "o": ["跟", "給", "對"], "a": 0},
 {"k": "choose", "g": "g_gen_prep", "q": "我＿＿李老師學書法。", "o": ["跟", "給", "到"], "a": 0},
 {"k": "fix", "g": "g_gen_prep", "o": ["我說跟他。", "我跟他說。", "我跟說他。"], "a": 1},
 {"k": "fix", "g": "g_gen_prep", "o": ["我跟他不去。", "我不跟他去。", "不我跟他去。"], "a": 1},
 {"k": "order", "g": "g_gen_prep", "t": ["他", "跟家人", "說英文", "跟同學", "說中文"], "a": ["他跟家人說英文跟同學說中文"], "en": "He speaks English with his family and Chinese with his classmates."},
 # Clause + 的 + N
 {"k": "choose", "g": "g_de_clause", "q": "媽媽買＿＿蘋果非常好吃。", "o": ["的", "得", "了"], "a": 0},
 {"k": "fix", "g": "g_de_clause", "o": ["媽媽買蘋果很好吃。", "媽媽買的蘋果很好吃。", "媽媽的買蘋果很好吃。"], "a": 1},
 {"k": "fix", "g": "g_de_clause", "o": ["會說中文人不一定會教中文。", "會說中文的人不一定會教中文。", "會說的中文人不一定會教中文。"], "a": 1},
 {"k": "order", "g": "g_de_clause", "t": ["最近", "感冒的", "人", "很多"], "a": ["最近感冒的人很多"], "en": "Lots of people have colds lately."},
 {"k": "order", "g": "g_de_clause", "t": ["戴口罩的", "這位", "醫生", "是我姊姊"], "a": ["戴口罩的這位醫生是我姊姊"], "en": "This doctor wearing a mask is my elder sister."},
 # 多 / 少 V — the slides' fill-ins
 {"k": "choose", "g": "g_duo_shao_v", "q": "身體不好，應該＿＿運動。", "o": ["多", "少", "很"], "a": 0},
 {"k": "choose", "g": "g_duo_shao_v", "q": "汽水應該＿＿喝。", "o": ["少", "多", "都"], "a": 0},
 {"k": "choose", "g": "g_duo_shao_v", "q": "天氣很熱，要＿＿喝水。", "o": ["多", "少", "最"], "a": 0},
 {"k": "choose", "g": "g_duo_shao_v", "q": "他很胖，醫生叫他＿＿吃一點。", "o": ["少", "多", "比較"], "a": 0},
 {"k": "choose", "g": "g_duo_shao_v", "q": "睡覺以前，應該＿＿喝咖啡。", "o": ["少", "多", "再"], "a": 0},
 {"k": "fix", "g": "g_duo_shao_v", "o": ["你應該運動多。", "你應該多運動。", "你多應該運動。"], "a": 1},
 # 要是 / 如果…就…
 {"k": "choose", "g": "g_ruguo", "q": "＿＿明天下雨，我＿＿不去運動。", "o": ["要是 / 就", "因為 / 所以", "雖然 / 但是"], "a": 0},
 {"k": "choose", "g": "g_ruguo", "q": "如果你生病了，＿＿應該去看醫生。", "o": ["就", "才", "都"], "a": 0},
 {"k": "fix", "g": "g_ruguo", "o": ["如果明天下雨，就我們不去。", "如果明天下雨，我們就不去。", "我們如果明天下雨就不去。"], "a": 1},
 {"k": "order", "g": "g_ruguo", "t": ["要是", "發燒了", "就", "吃", "紅色的藥"], "a": ["要是發燒了就吃紅色的藥"], "en": "If you get a fever, take the red medicine."},
 # 穿 / 戴 / 帶 — the slides' fill-ins
 {"k": "choose", "g": "g_dai_chuan", "q": "A：今天外面很冷，你怎麼沒有＿＿外套？　B：我忘了帶。", "o": ["穿", "戴", "帶"], "a": 0},
 {"k": "choose", "g": "g_dai_chuan", "q": "A：你為什麼＿＿眼鏡？　B：因為我看不清楚遠的東西。", "o": ["戴", "穿", "帶"], "a": 0},
 {"k": "choose", "g": "g_dai_chuan", "q": "這雙鞋子很漂亮，我想＿＿看看。", "o": ["穿", "戴", "帶"], "a": 0},
 {"k": "choose", "g": "g_dai_chuan", "q": "騎摩托車一定要＿＿安全帽。", "o": ["戴", "穿", "帶"], "a": 0},
 {"k": "choose", "g": "g_dai_chuan", "q": "你的手怎麼這麼冷？— 因為我出門的時候忘了＿＿手套。", "o": ["戴", "穿", "帶"], "a": 0},
 {"k": "choose", "g": "g_dai_chuan", "q": "明天有書法課，我要＿＿毛筆去學校。", "o": ["帶", "戴", "穿"], "a": 0},
 {"k": "fix", "g": "g_dai_chuan", "o": ["他穿眼鏡。", "他戴眼鏡。", "他帶眼鏡。"], "a": 1},
 # 說 / 告訴
 {"k": "choose", "g": "g_shuo_gaosu", "q": "老師＿＿我們明天要考試。", "o": ["告訴", "說", "談"], "a": 0},
 {"k": "choose", "g": "g_shuo_gaosu", "q": "媽媽＿＿我應該早一點睡覺。", "o": ["說", "告訴", "問"], "a": 0},
 {"k": "choose", "g": "g_shuo_gaosu", "q": "學生要聽老師的＿＿。", "o": ["話", "說", "告訴"], "a": 0},
 {"k": "fix", "g": "g_shuo_gaosu", "o": ["他告訴：「我很忙。」", "他說：「我很忙。」", "他說我：「我很忙。」"], "a": 1},
 # 請假 / 放假 …
 {"k": "choose", "g": "g_jia", "q": "我感冒了，今天要請＿＿。", "o": ["病假", "放假", "假日"], "a": 0},
 {"k": "choose", "g": "g_jia", "q": "明天是星期天，我們＿＿。", "o": ["放假", "請假", "病假"], "a": 0},
 {"k": "choose", "g": "g_jia", "q": "他因為家裡有事，請了一天＿＿。", "o": ["事假", "病假", "放假"], "a": 0},
 # 平常 / 平日 / 平時 / 時常 / 非常 — the slides' fill-in (g_freq from Lesson 6)
 {"k": "choose", "g": "g_freq", "q": "這家餐廳週末人很多，＿＿人比較少。", "o": ["平日", "非常", "時常"], "a": 0},
 {"k": "choose", "g": "g_freq", "q": "今天的天氣＿＿好，我們一起去公園吧！", "o": ["非常", "平日", "平常"], "a": 0},
 {"k": "choose", "g": "g_freq", "q": "他＿＿幫助同學，所以大家都很喜歡他。", "o": ["時常", "平日", "非常"], "a": 0},
 {"k": "choose", "g": "g_freq", "q": "爸爸＿＿不喝咖啡，但是今天喝了一杯。", "o": ["平常", "非常", "平日"], "a": 0},
]

READING += [
 {"text": "L9-0", "q": "國安為什麼想找家樂？", "o": ["他不懂這幾個句子的意思", "他想去上書法課", "他要跟家樂吃飯"], "a": 0},
 {"text": "L9-0", "q": "家樂現在在做什麼？", "o": ["上書法課", "上英文課", "做功課"], "a": 0},
 {"text": "L9-0", "q": "國安從四點到五點半要做什麼？", "o": ["上英文課", "上書法課", "回宿舍"], "a": 0},
 {"text": "L9-0", "q": "他們幾點去找家樂？", "o": ["六點", "四點", "五點半"], "a": 0},
 {"text": "L9-1", "q": "老師說他們可以去哪裡看書？", "o": ["圖書館對面的大教室", "圖書館裡面", "宿舍"], "a": 0},
 {"text": "L9-1", "q": "他們班什麼時候能用那間教室？", "o": ["禮拜一跟禮拜二下午", "每天", "週末"], "a": 0},
 {"text": "L9-1", "q": "家樂為什麼不能去？", "o": ["那些時間他有語言交換", "他不喜歡看書", "他生病了"], "a": 0},
 {"text": "L9-2", "q": "他星期幾有華語課？", "o": ["星期一到星期五", "週末", "只有星期一"], "a": 0},
 {"text": "L9-2", "q": "他每天幾點上課？", "o": ["從八點四十分到十二點", "從九點到五點", "下午一點"], "a": 0},
 {"text": "L9-2", "q": "他下午一點做什麼？", "o": ["寫功課", "上課", "睡覺"], "a": 0},
 {"text": "L9-2", "q": "他的台灣朋友最近想學什麼語言？", "o": ["日文", "英文", "韓文"], "a": 0},
 {"text": "L9-2", "q": "他沒有很多時間讀書，為什麼中文進步了？", "o": ["因為他有語言交換", "因為他每天看電視", "因為考試很容易"], "a": 0},
 {"text": "L9-2", "q": "他下星期有什麼考試？", "o": ["華語課的期中考", "英文考試", "期末考"], "a": 0},
 {"text": "L9-2", "q": "考試以前他為什麼每天晚上都讀書？", "o": ["他有一點兒緊張", "他沒有功課", "他不想睡覺"], "a": 0},
 {"text": "L9-4", "q": "哪一種最貴？", "o": ["西瓜", "蘋果", "香蕉"], "a": 0},
 {"text": "L9-4", "q": "B 想喝什麼？", "o": ["奶茶", "紅酒", "汽水"], "a": 0},
 {"text": "L10-0", "q": "國安今天為什麼不能來上課？", "o": ["他發燒了", "他有語言交換", "他要去銀行"], "a": 0},
 {"text": "L10-0", "q": "老師說大家應該做什麼？", "o": ["戴口罩，常常洗手", "多看書", "去醫院"], "a": 0},
 {"text": "L10-0", "q": "元真明天要帶什麼去看國安？", "o": ["蘋果", "香蕉", "藥"], "a": 0},
 {"text": "L10-1", "q": "國安哪裡不舒服？", "o": ["咳嗽、頭痛，鼻子也不舒服", "肚子痛", "眼睛不舒服"], "a": 0},
 {"text": "L10-1", "q": "最近很多人肚子痛，是為什麼？", "o": ["也是因為感冒", "吃的東西不乾淨", "喝太多水"], "a": 0},
 {"text": "L10-1", "q": "醫生給國安幾天的藥？", "o": ["三天", "一天", "兩天"], "a": 0},
 {"text": "L10-1", "q": "要是國安發燒了，他應該怎麼做？", "o": ["吃紅色的藥", "去上課", "少喝水"], "a": 0},
 {"text": "L10-2", "q": "國安怎麼了？", "o": ["他感冒了，今天開始發燒", "他去旅行了", "他忘了寫功課"], "a": 0},
 {"text": "L10-2", "q": "他為什麼打電話給「我」？", "o": ["他不能來上課，請我幫他請假", "他想約我吃飯", "他忘了功課"], "a": 0},
 {"text": "L10-2", "q": "「我」跟國安說什麼？", "o": ["要聽醫生的話，多喝水、多休息", "要多運動", "要多看書"], "a": 0},
 {"text": "L10-2", "q": "國安今天會來學校上課嗎？", "o": ["不會，他好了才會來", "會，他下午來", "會，他已經好了"], "a": 0},
 {"text": "L10-2", "q": "「我」今天要帶什麼去看國安？", "o": ["一些水果", "一些藥", "一本書"], "a": 0},
 {"text": "L10-2", "q": "他們都希望什麼？", "o": ["國安明天能回學校上課", "明天放假", "國安請假"], "a": 0},
 {"text": "L10-3", "q": "A 為什麼要請病假？", "o": ["他感冒了，發燒三十八度", "家裡有事", "要去旅行"], "a": 0},
]

MNEMO += """
"""
