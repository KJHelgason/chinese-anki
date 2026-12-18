# Topic Decks:
# 1) FRUITS_VEGGIES: 36 commonly used fruits & vegetables
# 2) COLORS: 26 colors & color-related words
# 3) BEIJING_SLANG: 15 Beijing slang & popular colloquial expressions
#
# Tuple format:
#   (hanzi, pinyin, meaning, note, sentence, sentence_pinyin, sentence_english, tts_override)
#   If tts_override is "", TTS reads `hanzi` directly.

FRUITS_VEGGIES = [
 # --- Common Fruits (16) ---
 ("苹果","píngguǒ","apple","Fruit","我每天吃一个苹果。","Wǒ měitiān chī yí ge píngguǒ.","I eat an apple every day.",""),
 ("香蕉","xiāngjiāo","banana","Fruit","早饭我吃了一根香蕉。","Zǎofàn wǒ chīle yì gēn xiāngjiāo.","I ate a banana for breakfast.",""),
 ("橙子","chéngzi","orange","Fruit","这个橙子很甜。","Zhège chéngzi hěn tián.","This orange is very sweet.",""),
 ("橘子","júzi","tangerine; mandarin orange","Fruit","冬天橘子特别好吃。","Dōngtiān júzi tèbié hǎochī.","Tangerines are especially tasty in winter.",""),
 ("草莓","cǎoméi","strawberry","Fruit","我最喜欢吃草莓！","Wǒ zuì xǐhuan chī cǎoméi!","Strawberries are my favorite!",""),
 ("葡萄","pútao","grape","Fruit","我买了一些新鲜的葡萄。","Wǒ mǎile yìxiē xīnxiān de pútao.","I bought some fresh grapes.",""),
 ("西瓜","xīguā","watermelon","Fruit","夏天吃西瓜最舒服。","Xiàtiān chī xīguā zuì shūfu.","Eating watermelon in summer feels the best.",""),
 ("桃子","táozi","peach","Fruit","这个桃子又大又甜。","Zhège táozi yòu dà yòu tián.","This peach is both big and sweet.",""),
 ("梨","lí","pear","Fruit","感冒了可以多吃点儿梨。","Gǎnmào le kěyǐ duō chī diǎnr lí.","You can eat more pears when you have a cold.",""),
 ("芒果","mángguǒ","mango","Fruit","我很喜欢喝芒果汁。","Wǒ hěn xǐhuan hē mángguǒzhī.","I really like drinking mango juice.",""),
 ("柠檬","níngméng","lemon","Fruit","水里加一片柠檬很好喝。","Shuǐ li jiā yí piàn níngméng hěn hǎohē.","Water with a slice of lemon tastes great.",""),
 ("菠萝","bōluó","pineapple","Fruit","这个菠萝非常新鲜。","Zhège bōluó fēicháng xīnxiān.","This pineapple is super fresh.",""),
 ("樱桃","yīngtáo","cherry","Fruit","樱桃有点儿贵，但是很好吃。","Yīngtáo yǒudiǎnr guì, dànshì hěn hǎochī.","Cherries are a bit pricey, but delicious.",""),
 ("蓝莓","lánméi","blueberry","Fruit","我早上喜欢吃蓝莓。","Wǒ zǎoshang xǐhuan chī lánméi.","I like eating blueberries in the morning.",""),
 ("猕猴桃","míhóutáo","kiwi","Fruit","超市里的猕猴桃很便宜。","Chāoshì li de míhóutáo hěn piányi.","Kiwis at the supermarket are very cheap.",""),
 ("水果","shuǐguǒ","fruit (general)","Category","你最喜欢吃什么水果？","Nǐ zuì xǐhuan chī shénme shuǐguǒ?","What fruit do you like eating most?",""),

 # --- Common Vegetables (20) ---
 ("蔬菜","shūcài","vegetables (general)","Category","每天都要多吃蔬菜。","Měitiān dōu yào duō chī shūcài.","You should eat plenty of vegetables every day.",""),
 ("西红柿","xīhóngshì","tomato","Vegetable","西红柿炒鸡蛋很好吃！","Xīhóngshì chǎo jīdàn hěn hǎochī!","Stir-fried tomato and eggs is delicious!",""),
 ("土豆","tǔdòu","potato","Vegetable","我非常喜欢吃土豆。","Wǒ fēicháng xǐhuan chī tǔdòu.","I really love eating potatoes.",""),
 ("黄瓜","huángguā","cucumber","Vegetable","夏天吃黄瓜很清爽。","Xiàtiān chī huángguā hěn qīngshuǎng.","Cucumber is so refreshing in summer.",""),
 ("胡萝卜","húluóbo","carrot","Vegetable","兔子最喜欢吃胡萝卜。","Tùzi zuì xǐhuan chī húluóbo.","Rabbits love eating carrots.",""),
 ("白菜","báicài","napa cabbage / Chinese cabbage","Vegetable","冬天中国人常吃白菜。","Dōngtiān Zhōngguórén cháng chī báicài.","In winter Chinese people often eat napa cabbage.",""),
 ("生菜","shēngcài","lettuce","Vegetable","我买了一颗新鲜的生菜。","Wǒ mǎile yì kē xīnxiān de shēngcài.","I bought a fresh head of lettuce.",""),
 ("洋葱","yángcōng","onion","Vegetable","切洋葱的时候眼睛会疼。","Qiē yángcōng de shíhou yǎnjing huì téng.","Cutting onions makes your eyes sting.",""),
 ("大蒜","dàsuàn","garlic","Vegetable","做中国菜经常用大蒜。","Zuò Zhōngguó cài jīngcháng yòng dàsuàn.","Chinese cooking often uses garlic.",""),
 ("生姜","shēngjiāng","ginger (also 姜)","Vegetable","做鱼的时候放点儿生姜。","Zuò yú de shíhou fàng diǎnr shēngjiāng.","Add a bit of ginger when cooking fish.",""),
 ("辣椒","làjiāo","chili pepper","Vegetable","我不太能吃辣椒。","Wǒ bú tài néng chī làjiāo.","I can't handle chili peppers very well.",""),
 ("茄子","qiézi","eggplant","Vegetable","这家店的茄子做得特别香。","Zhè jiā diàn de qiézi zuò de tèbié xiāng.","This restaurant makes amazing eggplant.",""),
 ("西兰花","xīlánhuā","broccoli","Vegetable","晚饭我做了西兰花。","Wǎnfàn wǒ zuòle xīlánhuā.","I made broccoli for dinner.",""),
 ("蘑菇","mógu","mushroom","Vegetable","这个汤里有很多蘑菇。","Zhège tāng li yǒu hěn duō mógu.","There are lots of mushrooms in this soup.",""),
 ("玉米","yùmǐ","corn","Vegetable","我喜欢吃甜玉米。","Wǒ xǐhuan chī tián yùmǐ.","I like eating sweet corn.",""),
 ("青菜","qīngcài","greens / bok choy","Vegetable","老板，再来一盘青菜！","Lǎobǎn, zài lái yì pán qīngcài!","Excuse me, one more plate of greens please!",""),
 ("菠菜","bōcài","spinach","Vegetable","菠菜对身体很好。","Bōcài duì shēntǐ hěn hǎo.","Spinach is very good for your health.",""),
 ("葱","cōng","green onion / scallion","Vegetable","面条里放点儿葱很好吃。","Miàntiáo li fàng diǎnr cōng hěn hǎochī.","Noodles taste great with a bit of green onion.",""),
 ("香菜","xiāngcài","cilantro / coriander","Vegetable","不好意思，我不要香菜！","Bù hǎoyìsi, wǒ bú yào xiāngcài!","Excuse me, no cilantro for me please!",""),
 ("南瓜","nánguā","pumpkin; squash","Vegetable","秋天喝南瓜汤很暖和。","Qiūtiān hē nánguātāng hěn nuǎnhuo.","Pumpkin soup is so warming in autumn.",""),
]

COLORS = [
 # --- Core Colors (14) ---
 ("颜色","yánsè","color","Core word","你最喜欢什么颜色？","Nǐ zuì xǐhuan shénme yánsè?","What color do you like best?",""),
 ("红色","hóngsè","red","Color","春节大家喜欢穿红色。","Chūnjié dàjiā xǐhuan chuān hóngsè.","Everyone likes wearing red for Chinese New Year.",""),
 ("蓝色","lánsè","blue","Color","今天的天是蓝色的。","Jīntiān de tiān shì lánsè de.","The sky is blue today.",""),
 ("绿色","lǜsè","green","Color","春天树叶都是绿色的。","Chūntiān shùyè dōu shì lǜsè de.","In spring all the leaves are green.",""),
 ("黄色","huángsè","yellow","Color","秋天树叶变成黄色。","Qiūtiān shùyè biànchéng huángsè.","In autumn leaves turn yellow.",""),
 ("白色","báisè","white","Color","下雪以后外面全是白色的。","Xiàxuě yǐhòu wàimiàn quán shì báisè de.","After snow it's all white outside.",""),
 ("黑色","hēisè","black","Color","我平时喜欢穿黑色衣服。","Wǒ píngshí xǐhuan chuān hēisè yīfu.","I usually like wearing black clothes.",""),
 ("橙色","chéngsè","orange (color)","Color","这个橙色的包很好看。","Zhège chéngsè de bāo hěn hǎokàn.","This orange bag looks great.",""),
 ("紫色","zǐsè","purple","Color","她喜欢紫色的花。","Tā xǐhuan zǐsè de huā.","She likes purple flowers.",""),
 ("粉色","fěnsè","pink","Color","这件粉色衬衫很漂亮。","Zhè jiàn fěnsè chènshān hěn piàoliang.","This pink shirt is very pretty.",""),
 ("灰色","huīsè","gray","Color","今天阴天，天空是灰色的。","Jīntiān yīntiān, tiānkōng shì huīsè de.","It's overcast today; the sky is gray.",""),
 ("棕色","zōngsè","brown","Color","我买了一双棕色的鞋。","Wǒ mǎile yì shuāng zōngsè de xié.","I bought a pair of brown shoes.",""),
 ("金色","jīnsè","gold; golden","Color","她的手表是金色的。","Tā de shǒubiǎo shì jīnsè de.","Her watch is gold.",""),
 ("银色","yínsè","silver","Color","我有一台银色的电脑。","Wǒ yǒu yì tái yínsè de diànnǎo.","I have a silver laptop.",""),

 # --- Color Shades, Patterns & Related Words (12) ---
 ("深","shēn","dark / deep (shade)","e.g. 深蓝 dark blue, 深绿 dark green","我喜欢深蓝色的衣服。","Wǒ xǐhuan shēnlánsè de yīfu.","I like dark blue clothes.",""),
 ("浅","qiǎn","light / pale (shade)","e.g. 浅蓝 light blue, 浅灰 light gray","这件浅绿色的不错。","Zhè jiàn qiǎnlǜsè de búcuò.","This light green one is nice.",""),
 ("亮","liàng","bright","Used for bright colors or light","这个颜色很亮，很好看！","Zhège yánsè hěn liàng, hěn hǎokàn!","This color is really bright and nice!",""),
 ("暗","àn","dark; dim","Opposite of 亮","房间有点儿暗，开灯吧。","Fángjiān yǒudiǎnr àn, kāidēng ba.","The room is a bit dark—turn on the light.",""),
 ("彩色","cǎisè","colorful; multicolored","Multiple bright colors","她画了一幅彩色的画。","Tā huàle yì fú cǎisè de huà.","She painted a colorful picture.",""),
 ("纯色","chúnsè","solid color (no pattern)","Clothes / design","我比较喜欢纯色的衣服。","Wǒ bǐjiào xǐhuan chúnsè de yīfu.","I prefer solid-colored clothes.",""),
 ("透明","tòumíng","transparent; clear","Glass, water, plastic","这个杯子是透明的。","Zhège bēizi shì tòumíng de.","This glass is transparent.",""),
 ("条纹","tiáowén","stripes; striped","e.g. 黑白条纹 black-and-white stripes","他穿了一件条纹衬衫。","Tā chuānle yì jiàn tiáowén chènshān.","He wore a striped shirt.",""),
 ("花纹","huāwén","pattern; decorative design","Fabric, ceramics, etc.","这个碗上的花纹很漂亮。","Zhège wǎn shang de huāwén hěn piàoliang.","The pattern on this bowl is very pretty.",""),
 ("搭配","dāpèi","to match / pair (colors or outfits)","Everyday fashion/design word","黑色和白色很好搭配。","Hēisè hé báisè hěn hǎo dāpèi.","Black and white are super easy to match.",""),
 ("褪色","tuìsè","to fade (color)","Washing clothes","这件红衣服洗了会褪色吗？","Zhè jiàn hóng yīfu xǐle huì tuìsè ma?","Will this red shirt fade when washed?",""),
 ("变色","biànsè","to change color","Nature, leaves, objects","到了秋天，树叶就开始变色。","Dàole qiūtiān, shùyè jiù kāishǐ biànsè.","When autumn arrives, the leaves start changing color.",""),
]

BEIJING_SLANG = [
 ("哎哟喂（AUV）","āi yōu wēi","Oh my God! / Oh wow!","Used to express surprise or annoyance.","哎哟喂，今天怎么这么冷啊！","Āi yōu wēi, jīntiān zěnme zhème lěng a!","Oh my gosh, how is it so cold today!","哎哟喂"),
 ("吃了吗您内？","chī le ma nín nei","Have you eaten?","A traditional Beijing greeting.","张叔叔，吃了吗您内？","Zhāng shūshu, chī le ma nín nei?","Uncle Zhang, have you eaten?","吃了吗您内？"),
 ("嘛呢您？","má ne nín","What are you up to?","Classic casual Beijing/Tianjin greeting.","早啊，嘛呢您？","Zǎo a, má ne nín?","Morning, what are you up to?",""),
 ("得嘞！","dé lei","Alright! / OK! / Sure thing!","Upbeat Beijing way to say 'you got it!'","来一碗面条！——得嘞！","Lái yì wǎn miàntiáo! — Dé lei!","One bowl of noodles! — Coming right up!",""),
 ("真地道！","zhēn dì dao","That's really authentic! / Just like a local!","Great compliment for food or someone's Mandarin.","你这句北京话说得真地道！","Nǐ zhè jù Běijīnghuà shuō de zhēn dìdao!","That Beijing slang sounded so authentic!",""),
 ("太牛了！","tài niú le","That's awesome! / That's impressive!","High praise for someone's skill or achievement.","你中文学得这么快，太牛了！","Nǐ Zhōngwén xué de zhème kuài, tài niú le!","Learning Chinese this fast—that's awesome!",""),
 ("笑死我了","xiào sǐ wǒ le","I'm dying of laughter. / That's hilarious!","Super common casual reaction.","你刚才说的话笑死我了！","Nǐ gāngcái shuō de huà xiào sǐ wǒ le!","What you just said cracked me up!",""),
 ("我服了","wǒ fú le","I can't believe this.","Can express admiration, frustration or disbelief.","又下雨了，我真是服了！","Yòu xiàyǔ le, wǒ zhēn shì fú le!","Raining again—I can't believe this!",""),
 ("无语","wú yǔ","I'm speechless. / I have no words.","Short, deadpan reaction to something absurd.","他迟到了一个小时，真是无语。","Tā chídàole yí ge xiǎoshí, zhēn shì wúyǔ.","He was an hour late—I'm speechless.",""),
 ("我无语了","wǒ wú yǔ le","I can't even.","Used when something is so ridiculous or annoying that you don't know what to say.","手机刚出门就没电了，我无语了！","Shǒujī gāng chūmén jiù méi diàn le, wǒ wúyǔ le!","My phone died the second I walked out—I can't even!",""),
 ("不可能难吃","bù kě néng nán chī","There's no way this could taste bad. / This has to be delicious.","Enthusiastic vote of confidence in food.","这么多本地人排队，不可能难吃！","Zhème duō běndìrén páiduì, bù kěnéng nánchī!","With this many locals in line, there's no way it tastes bad!",""),
 ("完蛋了","wán dàn le","Oh no! / I'm screwed!","Dramatic/humorous panic when you mess up or forget something.","完蛋了，我忘了带钥匙！","Wándàn le, wǒ wàngle dài yàoshi!","Oh no, I'm screwed—I forgot my keys!",""),
 ("恭喜发财","gōng xǐ fā cái","Wishing you wealth and prosperity.","A popular Chinese New Year greeting.","新年快乐，恭喜发财！","Xīnnián kuàilè, gōng xǐ fā cái!","Happy New Year, wishing you wealth and prosperity!",""),
 ("误闯天家","wù chuǎng tiān jiā","Literally, accidentally entering the realm of the gods.","Used jokingly when you find yourself somewhere far more luxurious or impressive than you're used to.","这家饭店也太豪华了吧，感觉误闯天家了！","Zhè jiā fàndiàn yě tài háohuá le ba, gǎnjué wù chuǎng tiān jiā le!","This restaurant is way too fancy—feels like I stumbled into heaven!",""),
 ("666","liù liù liù","Amazing! / Well played!","Used to praise someone's skills or achievements (sounds like 溜 liù = slick/skilled).","这个问题你五分钟就搞定了，666！","Zhège wèntí nǐ wǔ fēnzhōng jiù gǎodìng le, liù liù liù!","You solved that in five minutes—666 / well played!","六六六"),
]
