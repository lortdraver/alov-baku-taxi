 
var REG=(()=>{let r='';try{r=localStorage.getItem('alov-region')||''}catch(e){r=window.name==='alov-seabreeze'?'seabreeze':''}return r==='seabreeze'?'sb/':''})();
 
(()=>{
const TXT=`Забирай людей у метро, вези через город, пока не вышло время, и зарабатывай манаты.|Metrodan sərnişin götür, vaxt bitməmiş şəhərin o başına çatdır və manat qazan.|Pick people up at the metro, get them across town before time runs out, and earn manats.
Старт|Başlanğıc|Start
Точка на карте|Xəritədə nöqtə|Point on the map
Вишнёвый|Vişnə rəngi|Cherry
В пути…|Yoldayıq…|On the way…
Вся территория|Bütün ərazi|Whole area
Ты здесь|Buradasan|You are here
Отсюда|Buradan|From here
Весь город: центр, бульвар, спальные районы, метро|Bütün şəhər: mərkəz, bulvar, yaşayış massivləri, metro|The whole city: centre, boulevard, housing districts, metro
Набережная|Sahil gəzintisi|The promenade
Sea Breeze, въезд|Sea Breeze girişi|Sea Breeze entrance
Маяк Nardaran|Nardaran mayakı|Nardaran lighthouse
Круг Sea Breeze|Sea Breeze dairəsi|Sea Breeze circle
Синий|Göy|Blue
Серебристый|Gümüşü|Silver
Морская волна|Dəniz rəngi|Deep teal
Апшерон|Abşeron|Absheron
Баку|Bakı|Baku
Аэропорт|Hava limanı|Airport
Открыто|Açıqdır|Open
Скоро|Tezliklə|Soon
В разработке|Hazırlanır|In the works
Отправиться|Yola düş|Set off
От центра|Mərkəzdən|From the centre:
км|km|km
Сюда пока нельзя|Hələ ora getmək olmaz|You can't go there yet
Курорт в Нардаране: пляж, виллы, башни у моря|Nardaranda kurort: çimərlik, villalar, dəniz kənarında qüllələr|A resort in Nardaran: beach, villas, towers by the sea
Сесть в поезд, 1 ₼|Qatara min, 1 ₼|Board the train, 1 ₼
Выйти из поезда|Qatardan düş|Leave the train
Не хватает на проезд|Yol pulu çatmır|Not enough for the fare
Поезд отправится через несколько секунд|Qatar bir neçə saniyəyə yola düşür|The train leaves in a few seconds
Поехали|Getdik|Off we go
Станция|Stansiya|Station
Байраг мейданы|Bayraq meydanı|Flag Square
Выбери станцию или нажми любую точку на карте|Stansiyanı seç və ya xəritədə istənilən yerə toxun|Pick a station or tap any point on the map
Тут море. Выбери точку на берегу|Bura dənizdir. Sahildə nöqtə seç|That is the sea. Pick a point on land
Сначала выйди на улицу|Əvvəlcə küçəyə çıx|Go outside first
Поехали|Getdik|Let's go
Полиция прекратила погоню|Polis təqibi dayandırdı|The police gave up the chase
Метро и переход|Metro və keçid|Metro and underpass
Отсюда можно сесть в метро или выйти на другой стороне||You can take the metro from here or come out on the other side
В метро|Metroya|To the metro
Выход *|Çıxış *|Exit *
Не сейчас|İndi yox|Not now
Ближе|Yaxınlaşdır|Zoom in
Дальше|Uzaqlaşdır|Zoom out
Весь город|Bütün şəhər|Whole city
Центр|Mərkəz|Centre
Спальные районы|Yaşayış rayonları|Residential districts
Загрузка|Yüklənir|Loading
Рисую карту города|Şəhərin xəritəsini çəkirəm|Drawing the city map
Собираю фасады и людей|Fasadları və insanları yığıram|Gathering façades and people
Расставляю дома, машины и деревья|Evləri, maşınları və ağacları düzürəm|Placing houses, cars and trees
Баку готов|Bakı hazırdır|Baku is ready
Совет: газ и дрифт с места ставят машину на задние колёса|Məsləhət: yerindən qaz və drift maşını arxa təkərlərin üstünə qaldırır|Tip: gas and drift from a standstill lift the front wheels
Совет: от полиции можно спрятаться в метро, в подъезде или во дворах|Məsləhət: polisdən metroda, blokda və ya həyətlərdə gizlənmək olar|Tip: hide from the police in the metro, a stairwell or the backyards
Совет: подойди пешком к медленной машине, и её можно угнать|Məsləhət: yavaş gedən maşına piyada yaxınlaş, onu qaçırmaq olar|Tip: walk up to a slow car and you can steal it
Совет: в İçərişəhər сиди с дядьками за нардами и пей чай|Məsləhət: İçərişəhərdə dayılarla nərd oyna və çay iç|Tip: play backgammon and drink tea with the old men in İçərişəhər
Совет: вечером загляни на Торговую, там горят люстры и гирлянды|Məsləhət: axşam Torqovıya bax, orada çilçıraqlar yanır|Tip: visit the Nizami pedestrian street in the evening, the chandeliers are lit
Совет: помял машину, жми «Починить»|Məsləhət: maşını əzmisən, «Təmir et» düyməsini bas|Tip: dented the car? Press “Repair”
Машина|Maşın|Car
Цвет|Rəng|Colour
Красный|Qırmızı|Red
Бирюзовый|Firuzəyi|Turquoise
Белый|Ağ|White
Чёрный|Qara|Black
Персонаж|Personaj|Character
Время|Vaxt|Time
Идёт само|Özü keçir|Runs by itself
День|Gündüz|Day
Закат|Qürub|Sunset
Вечер|Axşam|Evening
Дождь|Yağış|Rain
Графика|Qrafika|Graphics
Громкость радио|Radionun səsi|Radio volume
Фуникулёр, 1 ₼|Funikulyor, 1 ₼|Funicular, 1 ₼
Не ждать кабину|Vaqonu gözləmə|Stop waiting
Кабина подъезжает|Vaqon gəlir|The car is on its way
Не хватает на билет|Bilet üçün pul çatmır|Not enough for a ticket
Билет 1 ₼. Поехали|Bilet 1 ₼. Getdik|Ticket 1 ₼. Off we go
Мотор и звуки города|Mühərrik və şəhər səsləri|Engine and city sounds
Телефону не хватило памяти, включил облегчённый режим|Telefonun yaddaşı çatmadı, yüngül rejim açıldı|The phone ran out of memory, switched to a lighter mode
Максимум|Maksimum|Maximum
Высокая|Yüksək|High
Лёгкая|Yüngül|Light
Язык|Dil|Language
Экран телефона|Telefon ekranı|Phone screen
Горизонтально|Üfüqi|Landscape
Как держишь|Tutduğun kimi|As you hold it
Строю Баку…|Bakını qururam…|Building Baku…
Свободная езда|Sərbəst sürüş|Free drive
Продолжить|Davam et|Continue
Играть с друзьями|Dostlarla oyna|Play with friends
Твоё имя|Adın|Your name
Код комнаты|Otaq kodu|Room code
Войти|Daxil ol|Join
Выйти|Çıx|Get out
Придумай код и скажи его друзьям: кто ввёл один и тот же код, тот в одном городе. Другие игроки видят твоё имя, машину и где ты едешь.|Bir kod fikirləş və dostlarına de: eyni kodu yazanlar eyni şəhərdə olur. Başqa oyunçular adını, maşınını və harada getdiyini görür.|Make up a code and tell your friends: everyone with the same code is in the same city. Other players see your name, your car and where you drive.
Нужно войти в Claude, и друзей нужно пригласить по почте через «Поделиться».|Claude hesabına daxil olmaq və dostları «Paylaş» vasitəsilə e-poçtla dəvət etmək lazımdır.|You need to be signed in to Claude, and friends must be invited by email through “Share”.
Моя музыка в радио|Radioda mənim musiqim|My music on the radio
Станция|Stansiya|Station
Добавить файлы|Fayl əlavə et|Add files
Убрать мои|Mənimkiləri sil|Remove mine
Файлы остаются только на твоём устройстве, другим игрокам они не видны.|Fayllar yalnız sənin cihazında qalır, başqa oyunçular onları görmür.|The files stay on your device only, other players do not see them.
Стрелки или WASD, пробел для дрифта, E выйти или сесть, F вызвать машину, X починить машину, T радио, H сигнал, J сесть к другу, G друзья. Пешком: Q поговорить, 1 чётки, 2 нож, 3 семечки, 4 пистолет (мышь стреляет), Shift бег, мышь поворачивает камеру. R если застрял, C камера. Газ с дрифтом с места ставит машину на задние колёса.|Oxlar və ya WASD, drift üçün boşluq, E düş və ya min, F maşını çağır, X maşını təmir et, T radio, H siqnal, J dostun yanına min, G dostlar. Piyada: Q danış, 1 təsbeh, 2 bıçaq, 3 tum, 4 tapança (siçanla atəş), Shift qaçış, siçan kameranı döndərir. İlişmisənsə R, kamera C. Yerindən qaz və drift maşını arxa təkərlərin üstünə qaldırır.|Arrows or WASD, space to drift, E get in or out, F call the car, X repair the car, T radio, H horn, J ride with a friend, G friends. On foot: Q talk, 1 prayer beads, 2 knife, 3 seeds, 4 pistol (mouse fires), Shift run, mouse turns the camera. R if stuck, C camera. Gas with drift from a standstill lifts the front wheels.
Левым пальцем руль, правым газ и тормоз. Держи тормоз, чтобы ехать назад. Кнопка «Выйти» выпускает пешком: слева джойстик, справа бег, экран вращает камеру.|Sol barmaq sükan, sağ barmaq qaz və əyləc. Geri getmək üçün əyləci basılı saxla. «Çıx» düyməsi piyada buraxır: solda coystik, sağda qaçış, ekran kameranı döndərir.|Left thumb steers, right thumb is gas and brake. Hold the brake to reverse. “Get out” lets you walk: joystick on the left, run on the right, drag the screen to turn the camera.
3D-вид на машину в Баку|Bakıda maşının 3D görünüşü|3D view of the car in Baku
Карта Баку со станциями метро. Старт выбирается ниже.|Metro stansiyaları ilə Bakı xəritəsi. Başlanğıc aşağıda seçilir.|Map of Baku with metro stations. Choose the start below.
Карта|Xəritə|Map
Друзья|Dostlar|Friends
Радио|Radio|Radio
Звук вкл|Səs açıq|Sound on
Звук выкл|Səs bağlı|Sound off
Застрял|İlişdim|Stuck
Починить|Təmir et|Repair
Вызвать машину|Maşını çağır|Call the car
Бег|Qaç|Run
Джойстик ходьбы|Yerimə coystiki|Walking joystick
км/ч|km/saat|km/h
Сигнал|Siqnal|Horn
Руль влево|Sola|Steer left
Руль вправо|Sağa|Steer right
Дрифт|Drift|Drift
Тормоз|Əyləc|Brake
Газ|Qaz|Gas
Пропустить|Keç|Skip
Полиция ищет тебя|Polis səni axtarır|The police are looking for you
Бульвар|Bulvar|Bulvar
Старый пирс|Köhnə körpü|Old pier
Полумесяц|Aypara|Crescent
Белый город|Ağ Şəhər|White City
Венеция|Venesiya|Venice
Маленькая Венеция|Kiçik Venesiya|Little Venice
Его начали сажать в 1909 году, а землю сюда везли издалека.|Onu 1909-cu ildə salmağa başlayıblar, torpağı isə uzaqdan gətirirdilər.|Planting began in 1909, and the soil was brought from far away.
Девичья башня|Qız Qalası|Maiden Tower
Старше неё в городе спорят только о том, сколько ей лет.|Şəhərdə ondan qədim yalnız onun yaşı haqqında mübahisədir.|The only thing older in town is the argument about its age.
Пламенные башни|Alov Qüllələri|Flame Towers
Самая высокая 182 метра. Ночью горят огнём.|Ən hündürü 182 metrdir. Gecə od kimi yanır.|The tallest is 182 metres. At night they burn.
Похож на раскрытый цветок. Отсюда его видно лучше всего.|Açılmış çiçəyə bənzəyir. Ən yaxşı buradan görünür.|It looks like an open flower. This is the best view of it.
Колесо обозрения|Şeytan çarxı|Ferris wheel
Шестьдесят метров, весь залив как на ладони.|Altmış metr, bütün buxta ovucun içi kimi.|Sixty metres up, the whole bay in your palm.
Открытое море|Açıq dəniz|Open sea
Там дальше Наргин, остров с маяком.|Orada, uzaqda Nargin, mayaklı ada.|Further out is Nargin, the island with a lighthouse.
Морской вокзал|Dəniz vağzalı|Sea terminal
Отсюда ходят паромы на ту сторону Каспия.|Buradan bərələr Xəzərin o tayına gedir.|Ferries leave from here for the other side of the Caspian.
Дома встали у самой воды.|Evlər suyun lap kənarında durub.|The houses stand right by the water.
Раньше тут коптили нефтяные заводы, его звали Чёрным.|Əvvəllər burada neft zavodları tüstüləyirdi, ona Qara Şəhər deyirdilər.|Oil refineries used to smoke here, and it was called the Black City.
Прогулка по бухте|Buxtada gəzinti|Trip round the bay
Ты за штурвалом|Sükan səndədir|You have the helm
Подойди ближе к берегу|Sahilə yaxınlaş|Get closer to the shore
За штурвал|Sükana keç|Take the helm
Сойти на берег|Sahilə düş|Go ashore
Катер|Kater|Boat
Выйдем в море?||Shall we go out to sea?
Прогулка по бухте, 3 ₼|Buxtada gəzinti, 3 ₼|Bay trip, 3 ₼
Не хватает|Çatmır|Not enough money
Сам за штурвал, 5 ₼|Özüm sürüm, 5 ₼|I'll steer, 5 ₼
Потом|Sonra|Later
Приехали. Подойди к берегу и сойди|Çatdıq. Sahilə yaxınlaş və düş|We're here. Come alongside and step off
Восьмой, 8-ci km dairəsi|8-ci km dairəsi|8th km roundabout
Восьмой базар|8-ci km bazarı|8th km bazaar
Парк на Восьмом|8-ci km parkı|8th km park
ТЦ Laçın|Laçın TM|Laçın mall
Круг Neftçilər|Neftçilər dairəsi|Neftçilər roundabout
Кинотеатр Bakı, Əhmədli|Bakı kinoteatrı, Əhmədli|Bakı cinema, Əhmədli
Парк Гейдара, Əhmədli|Heydər parkı, Əhmədli|Heydar Park, Əhmədli
Центр Гейдара Алиева|Heydər Əliyev Mərkəzi|Heydar Aliyev Center
Дом правительства|Hökumət Evi|Government House
Музей ковра|Xalça Muzeyi|Carpet Museum
Стадион Бахрамова|Bəhramov stadionu|Bahramov Stadium
Мечеть Тезепир|Təzəpir məscidi|Taza Pir Mosque
Филармония|Filarmoniya|Philharmonic Hall
Театр оперы|Opera teatrı|Opera House
Цирк|Sirk|Circus
Парламент|Milli Məclis|Parliament
Арена гимнастики|Gimnastika Arenası|Gymnastics Arena
Бампер отвалился|Bamper düşdü|The bumper came off
Двигатель горит. Жми «Починить»|Mühərrik yanır. «Təmir et» düyməsini bas|The engine is on fire. Press “Repair”
Недоступно|Əlçatmaz|Unavailable
3D-библиотека не загрузилась. Проверь интернет и открой страницу заново.|3D kitabxana yüklənmədi. İnterneti yoxla və səhifəni yenidən aç.|The 3D library did not load. Check your internet and open the page again.
Этот браузер не показывает 3D. Попробуй другой браузер или устройство.|Bu brauzer 3D göstərmir. Başqa brauzer və ya cihaz yoxla.|This browser cannot show 3D. Try another browser or device.
Едем: *|Gedirik: *|Going to: *
+* ₼, из них чаевые *|+* ₼, bunun * çaypuludur|+* ₼, including a * tip
Не успел. Пассажир уехал на метро.|Çatmadın. Sərnişin metro ilə getdi.|Too late. The passenger took the metro.
Забрать: *|Götür: *|Pick up: *
Оплата * ₼ и чаевые|Ödəniş * ₼ və çaypulu|Fare * ₼ plus tip
Остановись в круге|Dairənin içində dayan|Stop inside the ring
* ₼, рекорд * ₼|* ₼, rekord * ₼|* ₼, best * ₼
Ты на катере|Katerdəsən|You are on the boat
Ты вышел из машины|Maşından düşmüsən|You are on foot
Катайся где хочешь|Harda istəyirsən sür|Drive wherever you like
Радио выключено|Radio söndürüldü|Radio off
Ты уже в машине|Artıq maşındasan|You are already in the car
Сначала остановись|Əvvəlcə dayan|Stop first
Машина едет! Нажми ещё раз, чтобы выпрыгнуть|Maşın gedir! Tullanmaq üçün bir də bas|The car is moving! Press again to jump out
Машина перевернулась. Ставлю на колёса|Maşın aşdı. Təkərlərin üstünə qoyuram|The car rolled over. Putting it back on its wheels
Вы играете вместе: время и погода теперь общие|Birlikdə oynayırsınız: vaxt və hava indi ortaqdır|You are playing together: time and weather are now shared
У водителя играет радио. Включи звук, чтобы слышать|Sürücünün radiosu işləyir. Eşitmək üçün səsi aç|The driver's radio is on. Turn the sound on to hear it
У водителя своя песня с телефона, её слышит только он|Sürücü öz telefonundan mahnı dinləyir, onu yalnız o eşidir|The driver is playing a song of his own, only he can hear it
Прыжок|Tullan|Jump
Здесь дверь не открыть|Burada qapı açılmır|No room to open the door here
Сяду, как только подъедет|Gələn kimi minəcəyəm|I'll get in as soon as it arrives
Машина далеко. Вызови её|Maşın uzaqdadır. Çağır onu|The car is far away. Call it
Машина рядом|Maşın yaxındadır|The car is right here
Мастер всё поправил, машина как новая|Usta düzəltdi, maşın təzə kimidir|All fixed, the car is like new
Сюда машина не проедет|Maşın bura gələ bilmir|The car can't get here
Ближе не подъехать, машина ждёт на улице|Daha yaxın gəlmək olmur, maşın küçədə gözləyir|It can't get any closer, the car is waiting in the street
Машина едет к тебе|Maşın sənə tərəf gəlir|The car is on its way
Машина подана|Maşın gəldi|Your car is here
Машина как новая|Maşın təzə kimidir|The car is like new
Сесть|Min|Get in
Едет…|Gəlir…|Coming…
Каспий|Xəzər|Caspian Sea
Полностью включится после обновления страницы|Səhifə yenilənəndən sonra tam işləyəcək|Fully applied after you reload the page
Войти в подъезд|Bloka gir|Enter the building
Войти: *|Gir: *|Enter: *
Вход закрыт|Giriş bağlıdır|Closed
Вход только по пропускам.||Entry by pass only.
Метро|Metro|Metro
Куда едем? Проезд 0,5 ₼||Where to? The fare is 0.5 ₼
Не хватает на проезд|Yol pulu çatmır|Not enough for the fare
Не еду|Getmirəm|I'm not going
Купить семечки, 1 ₼|Tum al, 1 ₼|Buy seeds, 1 ₼
Денег нет|Pul yoxdur|No money
Свежие семечки, на здоровье!||Fresh seeds, enjoy!
Твоих песен: *|Sənin mahnıların: *|Your songs: *
Своих песен пока нет|Hələ öz mahnın yoxdur|No songs of your own yet
Добавлено: *. Включи «*» в машине|Əlavə olundu: *. Maşında «*» stansiyasını aç|Added: *. Tune to “*” in the car
Это не аудиофайлы|Bunlar audio fayl deyil|These are not audio files
Туда не попасть|Ora düşmək olmur|Can't get there
Ты рядом с другом|Dostunun yanındasan|You are next to your friend
Зайти в *|* mağazasına gir|Go into *
Добро пожаловать! Что нужно?||Welcome! What do you need?
Семечки, 1 ₼|Tum, 1 ₼|Seeds, 1 ₼
Семечек стало больше|Tum artdı|More seeds in your pocket
Пахлава дядькам, 4 ₼|Dayılara paxlava, 4 ₼|Baklava for the old men, 4 ₼
Тебя зауважали|Sənə hörmət artdı|They respect you now
Чай в стакане, 1 ₼|Armudu çay, 1 ₼|A glass of tea, 1 ₼
Хороший чай|Yaxşı çaydı|Good tea
Ничего|Heç nə|Nothing
Начать смену|Növbəyə başla|Start your shift
Карта: * из 4.9 МБ|Xəritə: * / 4.9 MB|Map: * of 4.9 MB
Гружу фасады…|Fasadlar yüklənir…|Loading façades…
Карта города не загрузилась. Проверь интернет и открой страницу заново.|Şəhər xəritəsi yüklənmədi. İnterneti yoxla və səhifəni yenidən aç.|The city map did not load. Check your internet and open the page again.
Игра не запустилась на этом устройстве.|Oyun bu cihazda işə düşmədi.|The game did not start on this device.
Салам, рада видеть!||Hi, nice to see you!
Салам... Мы знакомы?||Hi... Do we know each other?
Салам! Спешу, извини.||Hi! In a hurry, sorry.
Салам алейкум, брат!||Salam aleykum, brother!
Как ты, брат?||How are you, bro?
Салам, дорогой!||Hello, my dear!
Алейкум салам, сынок.||Aleykum salam, son.
Спасибо, сынок. Откуда ты?||Thank you, son. Where are you from?
Осторожнее!||Careful!
Не видишь, что ли?!||Can't you see?!
Брат, глаза открой!||Open your eyes, brother!
Спокойно, куда бежишь?||Easy, where are you running?
Сынок, потише!||Slow down, son!
В наше время так не было...||It wasn't like this in our day...
Ой! Езжай потише!||Oh! Drive slower!
С ума сошёл?!||Are you crazy?!
Э, куда едешь?!||Hey, where are you going?!
Тише, брат, тише!||Easy, brother, easy!
Кто же так водит, сынок?!||Who drives like that, son?!
Боже, боже...||Lord, lord...
Ой, большое спасибо!||Oh, thank you so much!
Нет, не нужно. Спасибо!||No need. Thank you!
Спасибо, брат! Чай с меня!||Thanks, brother! Tea's on me!
Уважаю!||Respect!
Да хранит тебя Аллах, сынок.||God keep you, son.
Живи долго, сынок!||Live long, son!
Ха-ха! Это я запомню!||Ha-ha! I'll remember that one!
Это что сейчас было?||What was that just now?
Ха-ха-ха! Убил меня!||Ha-ha-ha! You kill me!
Шутка старая, брат.||Old joke, brother.
Ха-ха! Ну ты даёшь!||Ha-ha! Look at you!
Это ещё мой дед рассказывал.||My grandfather used to tell that one.
Ой! Убери это!||Oh! Put that away!
Брат, не играйся с этим...||Brother, don't play with that...
Сынок, убери-ка это!||Put that away, son!
Красивые чётки.||Beautiful beads.
Чётки хорошие, брат.||Nice beads, brother.
Янтарь? Вот это другое дело.||Amber? Now that's something.
Брат, уйди с дороги!||Get off the road, brother!
Чего встал посередине?!||Why are you standing in the middle?!
Езжай давай, брат!||Drive on, brother!
Дай дорогу, спешу!||Let me through, I'm late!
Тут что, твой двор?!||Is this your backyard?!
Прохожая|Yoldan keçən|Passer-by
Дядька|Dayı|Old man
Прохожий|Yoldan keçən|Passer-by
Да, сынок?||Yes, son?
Да?||Yes?
Да, брат?||Yes, brother?
Как пройти?|Yolu necə tapım?|Which way?
Дать 1 ₼|1 ₼ ver|Give 1 ₼
Пошутить|Zarafat et|Tell a joke
Уважение *|Hörmət *|Respect *
Деньги|Pul|Money
Чётки|Təsbeh|Prayer beads
Карманный нож|Cib bıçağı|Pocket knife
Пистолет|Tapança|Pistol
Огонь|Atəş|Fire
Перезарядка|Doldurulur|Reloading
Выбрать папку с песнями|Mahnı qovluğunu seç|Choose a folder of songs
Семечки|Tum|Seeds
* ₼ · уважение *|* ₼ · hörmət *|* ₼ · respect *
уважение *|hörmət *|respect *
Гагаш Рашад|Qaqaş Rəşad|Qaqash Rashad
Гагаш Эльнур|Qaqaş Elnur|Qaqash Elnur
Эй, брат, на минутку. Ты откуда?||Hey bro, a minute. Where are you from?
С Советской|Sovetskidən|From Sovetski
С Советской? О, наш человек! Молодец!||Sovetski? One of ours! Good man!
С Монтина|Montindən|From Montin
А тебе зачем?|Sənə nə var?|Why do you ask?
Спокойно, брат. По-человечески же спрашиваю.||Easy, bro. I'm asking nicely.
Монтин? Там есть один Рашад, знаешь его?||Montin? There's a Rashad there, know him?
Конечно, знаю|Əlbəttə, tanıyıram|Of course I do
Да? Тогда привет передай! Скажи, гагаш ждёт.||Yeah? Say hi then! Tell him his bro is waiting.
Первый раз слышу|Birinci dəfədir eşidirəm|Never heard of him
Как это? Рашада весь Баку знает!||What? All Baku knows Rashad!
Брат, дай пять манатов в долг, завтра верну. Слово!||Bro, lend me five manats, I'll pay back tomorrow. My word!
Дать 5 ₼|5 ₼ ver|Give 5 ₼
Ой, брат, да ты беднее меня...||Oh bro, you're poorer than me...
Братан! Слово мужчины, верну.||Brother! A man's word, I'll return it.
Самому бы кто дал|Mənə kim versin?|I wish someone lent me
Ха-ха! Верно говоришь, брат!||Ha-ha! True, brother!
Работать не пробовал?|İşləməyi yoxlamısan?|Ever tried working?
Э, ты что говоришь? Я бизнесмен!||Hey, what are you saying? I'm a businessman!
Брат! Держи долг. И два маната сверху. Слово мужчины!||Bro! Here's your money. Plus two manats. A man's word!
Спасибо, брат|Sağ ol, qardaş|Thanks, brother
Я же говорил! Слово гагаша крепкое.||I told you! My word is solid.
Оставь себе|Özündə qalsın|Keep it
Ого, брат... Ты настоящий мужик.||Wow, bro... You're a real man.
Брат, та машина твоя? Сколько жрёт?||Bro, is that car yours? How much does it drink?
Сколько нальёшь|Nə qədər töksən|As much as you pour
Ха-ха! Моя такая же!||Ha-ha! Mine too!
Прокатить?|Gəzdirim?|Want a ride?
Спасибо, брат. Моя в ремонте... уже три года.||Thanks, bro. Mine's at the garage... for three years.
Не продаётся|Satılmır|Not for sale
Да кто покупает? Просто спросил.||Who's buying? Just asking.
Чётки нужны? Янтарь, настоящий товар! Десять манатов.||Need beads? Amber, the real thing! Ten manats.
Взять за 10 ₼|10 ₼-a al|Take it for 10 ₼
Дорого, давай за 5|Bahadı, 5-ə ver|Too much, make it 5
Не надо|Lazım deyil|No thanks
Как знаешь. Потом не жалей!||Your call. Don't regret it later!
Ай, брат, ты меня без дома оставишь! Ладно, семь.||Oh bro, you'll leave me homeless! Fine, seven.
Взять за 7 ₼|7 ₼-a al|Take it for 7 ₼
Пойду я|Mən getdim|I'm off
Иди, иди... А торговаться умеешь!||Go, go... You can haggle though!
Ого, брат, что это в руке? Убери, тут дети.||Whoa bro, what's in your hand? Put it away, there are kids.
Убрал|Yığışdırdım|Put it away
Вот так. Умный человек.||There you go. Smart man.
Это для арбуза|Bu qarpız üçündür|It's for watermelon
Ха-ха! Тогда арбуз вместе едим!||Ha-ha! Then we eat it together!
Ого, янтарные чётки! Брат, ты серьёзный человек.||Wow, amber beads! Bro, you're a serious man.
Есть вкус|Zövqüm var|I have taste
Вижу, вижу. Моё уважение!||I see, I see. Respect!
Подарок деда|Babamın hədiyyəsi|My grandfather's gift
Царство небесное, мужик был.||God rest him, he was a real man.
Э, да это же Тохуджу! Брат, давай сфоткаемся!||Hey, it's Toxucu! Bro, let's take a picture!
Давай!|Gəl!|Let's!
Вааай! Никто же не поверит!||Waaay! Nobody will believe it!
Тохуджу спешит|Toxucu tələsir|Toxucu is in a hurry
Беги, беги, спасай город!||Run, run, save the city!
Салам, брат! Если какая проблема, скажи нам.||Salam bro! Any problem, tell us.
Салам, братва|Salam, uşaqlar|Salam, boys
Главное, чтоб здоровье было!||Health is what matters!
Дай пройти|Yol ver|Let me through
Дорога твоя, брат!||The road is yours, bro!
Без денег товара нет, брат.||No money, no goods, bro.
Поздравляю! Из рук не выпустишь.||Congratulations! You won't put them down.
Эй, брат!||Hey, bro!
Брат, постой-ка!||Bro, hold on!
Э, глянь сюда!||Hey, look here!
Ладно, иди, иди...||Fine, go, go...
Спешит, видишь?||In a hurry, see?
Брат, ты куда?||Bro, where are you going?
Мы же разговаривали!||We were talking!
Иди, сынок, садись. Чаю выпей.||Come sit, son. Have some tea.
Играть умеешь? Ну давай посмотрим!||Can you play? Let's see!
Нарды|Nərd|Backgammon
До двух побед, ставка 1 ₼. У кого больше, тот и взял.||First to two wins, 1 ₼ stake. Higher roll takes it.
Бросить кости|Zər at|Roll the dice
Выпить чаю|Çay iç|Drink tea
Не чай, а дыхание!||Not tea, a breath of life!
На здоровье, сынок!||Enjoy, son!
Встать|Dur|Stand up
Ты: *||You: *
Дядька: *||Old man: *
+* ₼, выиграл в нарды|+* ₼, nərddə uddun|+* ₼, won at backgammon
-* ₼, проиграл в нарды|-* ₼, nərddə uduzdun|-* ₼, lost at backgammon
+* ₼, долг вернули|+* ₼, borc qaytarıldı|+* ₼, the debt was repaid
Молодец! Не малец, а мастер!||Well done! Not a boy, a master!
Кости тебя любят, сынок.||The dice love you, son.
Тебе ещё играть и играть!||You have a lot of playing to do!
Нарды не игра костей, а игра ума.||Backgammon is not a game of dice but of mind.
Семечки кончились. Их продают в ларьках|Tum qurtardı. Köşklərdə satılır|Out of seeds. Kiosks sell them
Bakı. Город ветров|Bakı. Küləklər şəhəri|Bakı. City of winds
Qız Qalası помнит его ещё крепостью|Qız Qalası onu hələ qala kimi xatırlayır|Qız Qalası remembers when it was a fortress
А за Qoşa Qala начинается твоя история|Qoşa Qalanın arxasında isə sənin hekayən başlayır|And beyond Qoşa Qala your story begins
Гагаши. Без них ни одна улица не обходится|Qaqaşlar. Onlarsız heç bir küçə olmur|The qaqash boys. No street is complete without them
Да еду я!||I'm going, I'm going!
Куда спешишь?||What's the rush?
Шашки ×* +* ₼|Şaşka ×*  +* ₼|Weaving ×*  +* ₼
Поговорить|Danış|Talk
Погладить кота|Pişiyi sığalla|Pet the cat
Мурчит||Purring
Доволен||Happy
Сесть за нарды|Nərdə otur|Sit down to backgammon
Куртка|Gödəkçə|Jacket
Спортивка|İdman geyimi|Tracksuit
Костюм|Kostyum|Suit
Девушка|Qız|Girl
Отправь другу ссылку. Он нажмёт «Играть онлайн», и вы в одном городе. Аккаунт не нужен.|Dostuna linki göndər. O, «Onlayn oyna» düyməsini basacaq və eyni şəhərdə olacaqsınız. Hesab lazım deyil.|Send your friend the link. They press “Play online” and you are in the same city. No account needed.
Сервер игры не ответил. Проверь интернет и нажми ещё раз. [*]|Oyun serveri cavab vermədi. İnterneti yoxla və yenidən bas. [*]|The game server did not answer. Check the internet and press again. [*]
Микрофон|Mikrofon|Microphone
Микрофон вкл|Mikrofon açıq|Mic on
Сначала нажми «Онлайн»|Əvvəlcə «Onlayn» bas|Press “Online” first
Этот браузер не даёт микрофон. Открой игру в Safari или Chrome.|Bu brauzer mikrofonu vermir. Oyunu Safari və ya Chrome-da aç.|This browser gives no microphone. Open the game in Safari or Chrome.
Микрофон включён. Слышит твоя компания|Mikrofon açıqdır. Səni öz dostların eşidir|Mic is on. Your group can hear you
Микрофон включён. Слышат те, кто рядом|Mikrofon açıqdır. Səni yaxındakılar eşidir|Mic is on. People nearby can hear you
Микрофон запрещён. Разреши его для этого сайта в настройках браузера.|Mikrofona icazə yoxdur. Brauzer ayarlarında bu sayt üçün icazə ver.|The mic is blocked. Allow it for this site in the browser settings.
Микрофон не найден|Mikrofon tapılmadı|No microphone found
Микрофон не включился. Попробуй ещё раз.|Mikrofon açılmadı. Yenidən yoxla.|The mic did not start. Try again.
Заглушить: *|Səsini kəs: *|Mute: *
Слышать: *|Səsini aç: *|Unmute: *
Claude не пустил в онлайн. Войди в свой аккаунт Claude. Если игра не твоя, попроси владельца пригласить тебя по почте через «Поделиться». [*]|Claude onlayna buraxmadı. Claude hesabına daxil ol. Oyun sənin deyilsə, sahibindən xahiş et ki, səni «Paylaş» ilə e-poçtla dəvət etsin. [*]|Claude did not let you online. Sign in to your Claude account. If the game is not yours, ask its owner to invite you by email through “Share”. [*]
Claude не ответил. Проверь интернет, войди в аккаунт Claude и нажми ещё раз. [*]|Claude cavab vermədi. İnterneti yoxla, Claude hesabına daxil ol və yenidən bas. [*]|Claude did not answer. Check the internet, sign in to Claude and press again. [*]
Онлайн работает только в игре, открытой на claude.ai или в приложении Claude. [*]|Onlayn yalnız claude.ai-də və ya Claude tətbiqində işləyir. [*]|Online works only when the game is open on claude.ai or in the Claude app. [*]
Играть онлайн|Onlayn oyna|Play online
Ты онлайн|Onlaynsan|You are online
Онлайн|Onlayn|Online
Выйти из онлайна|Onlayndan çıx|Leave online
Позвать друга|Dostunu çağır|Invite a friend
Скопировать приглашение|Dəvəti kopyala|Copy the invitation
Скопировано|Kopyalandı|Copied
Играть только своими: одинаковый код|Yalnız özünüz üçün: eyni kod|Just your group: the same code
Все, кто нажал эту кнопку, оказываются в одном городе. Другие видят твоё имя, машину и где ты едешь.|Bu düyməni basan hamı eyni şəhərdə olur. Başqaları adını, maşınını və hara sürdüyünü görür.|Everyone who presses this button is in the same city. Others see your name, your car and where you drive.
Друг должен войти в Claude. Владелец игры приглашает его по почте через «Поделиться».|Dostun Claude hesabına daxil olmalıdır. Oyunun sahibi onu «Paylaş» ilə e-poçtla dəvət edir.|Your friend has to sign in to Claude. The owner of the game invites them by email through “Share”.
Онлайн готов. Нажми кнопку, и ты в общем городе.|Onlayn hazırdır. Düyməni bas və ümumi şəhərdəsən.|Online is ready. Press the button and you are in the shared city.
Общий город. Пока никого. Пусть друг тоже нажмёт «Играть онлайн».|Ümumi şəhər. Hələ heç kim yoxdur. Dostun da «Onlayn oyna» bassın.|Shared city. Nobody yet. Ask your friend to press “Play online” too.
Общий город. С тобой: *|Ümumi şəhər. Səninlə: *|Shared city. With you: *
Что сказать?|Nə deyək?|What to say?
Включаю свет|İşıqları yandırıram|Turning on the lights
Сесть в чайхане|Çayxanada otur|Sit in the tea house
Что принести?|Nə gətirim?|What shall I bring?
Чай, 1 ₼|Çay, 1 ₼|Tea, 1 ₼
Чай с вареньем, 3 ₼|Mürəbbəli çay, 3 ₼|Tea with jam, 3 ₼
Кутабы, 2 ₼|Qutab, 2 ₼|Qutab, 2 ₼
Пахлава, 2 ₼|Paxlava, 2 ₼|Pakhlava, 2 ₼
Поболтать|Söhbət et|Chat
Посидеть|Otur|Sit down
Скамейка|Skamya|Bench
Семечки|Tum|Seeds
Семечек нет, купи у тележки|Tum yoxdur, arabadan al|No seeds, buy some at a cart
Танцевать вместе|Birlikdə rəqs et|Dance together
Сфоткать их|Onları çək|Take their photo
Уважение +1|Hörmət +1|Respect +1
Уважение −2|Hörmət −2|Respect −2
Поднять кошелёк|Pul kisəsini götür|Pick up the purse
Кошелёк|Pul kisəsi|Purse
Внутри 15 ₼. Хозяин где-то рядом.|İçində 15 ₼ var. Sahibi yaxındadır.|15 ₼ inside. The owner is somewhere near.
Найти хозяина|Sahibini tap|Find the owner
Оставить себе|Özünə götür|Keep it
Ищи человека, который говорит о кошельке|Pul kisəsini axtaran adamı tap|Find the person asking about a purse
Отдать кошелёк|Pul kisəsini qaytar|Give it back
за честность|dürüstlüyə görə|for honesty
за помощь|köməyə görə|for helping
за подсказку|yol göstərdiyinə görə|for the directions
за пять голов|beş qola görə|for five goals
Помочь с сумками|Çantalara kömək et|Help with the bags
Донеси сумки до оранжевого круга|Çantaları narıncı dairəyə apar|Carry the bags to the orange circle
Подсказать дорогу|Yol göstər|Give directions
Турист|Turist|Tourist
Какая станция метро ближе всего?|Ən yaxın metro hansıdır?|Which metro station is the nearest?
Гол! Счёт: *|Qol! Hesab: *|Goal! Score: *
Ближе всего *|Ən yaxını *|The nearest is *
Добро пожаловать! Что принести?||Welcome! What shall I bring?
Салам! Есть чай, кутабы, пахлава.||Hi! We have tea, qutab, pakhlava.
Есть чай, нет печали.||Where there is tea, there is no sorrow.
Лето в этом году будет жаркое.||The summer will be hot this year.
«Карабах» вчера хорошо сыграл!||“Qarabağ” played well yesterday!
Про пробки молчи, два часа ехал.||Don't mention traffic, I drove for two hours.
Варенье ешь с чаем, сынок.||Have the jam with your tea, son.
Бакинский ветер суровый.||The Baku wind is fierce.
Пожалуйста, ваш чай!||Here is your tea!
С вареньем из белой черешни!||With white cherry jam!
Горячие кутабы, приятного!||Hot qutab, enjoy!
Бакинская пахлава, свежая!||Baku pakhlava, fresh!
Салам, сынок. Сиди, отдыхай.||Hello, son. Sit, have a rest.
Раньше тут все друг друга знали.||Everyone here used to know each other.
Погода какая хорошая, а?||Lovely weather, isn't it?
Внука жду, с уроков выходит.||Waiting for my grandson after school.
Морем пахнет...||It smells of the sea...
Убери телефон, посмотри вокруг.||Put the phone away, look around.
Гооол!||Goooal!
Молодец, брат! Месси!||Well done, brother! Messi!
Ой, пропустил...||Oh, missed it...
Ударь ещё раз!||Shoot again!
Поймал!||Got it!
Не пройдёт!||Not today!
Слабо ударил!||Weak shot!
Иди к нам, брат, потанцуем!||Join us, brother, let's dance!
Не свадьба, просто настроение хорошее!||Not a wedding, we just feel good!
Извините, сфоткаете нас?||Excuse me, could you take our photo?
Большое спасибо! Супер вышло!||Thank you so much! It came out great!
Где мой кошелёк?! Потерял...||Where is my purse?! I lost it...
Кошелёк мой никто не видел?||Has anyone seen my purse?
Дай Бог тебе здоровья! Держи, это тебе.||God bless you! Here, this is for you.
Сынок, помоги, тяжело!||Son, help me, it's heavy!
Спасибо, сынок! Мой дом вон там.||Thank you, son! My house is over there.
Дай Бог здоровья, сынок! Заходи на чай.||God bless you, son! Come in for tea.
Извините! Где метро?||Excuse me! Where is the metro?
Спасибо! Баку прекрасен!||Thank you! Baku is beautiful!
Хм... на карте по-другому.||Hmm... the map says otherwise.
Молодец! Танцуй, брат!||Well done! Dance, brother!
Ай, машаллах!||Oh, mashallah!
Классно танцует!||Great moves!
Гуляем!||Let's party!
Ха-ха! Это что?||Ha-ha! What is that?
Брат, ты артист!||Brother, you're a showman!
Салам, как ты?||Hi, how are you?
И меня сними!||Take one of me too!
Красиво вышло?||Did it come out nice?
за танец|rəqs üçün|for the dance
Движение не загрузилось|Hərəkət yüklənmədi|The move did not load
Чоха с папахой|Çuxa və papaq|Chokha and papakha
Футболист|Futbolçu|Footballer
Дядя в кепке|Kepkalı dayı|Uncle in a flat cap
Девушка в куртке|Gödəkçəli qız|Girl in a jacket
Эмоции|Emosiyalar|Emotions
Салам|Salam|Hello
Танец|Rəqs|Dance
Медленный танец|Yavaş rəqs|Slow dance
Лезгинка|Ləzginka|Lezginka
Дурачиться|Dəcəllik|Goof around
Хлопать|Əl çal|Clap
Ура!|Ura!|Hooray!
Не знаю|Bilmirəm|Shrug
Селфи|Selfi|Selfie
Звонок|Zəng|Phone call
Потянуться|Gərnəş|Stretch
Смех|Gülüş|Laugh
На корточки|Çömbəl|Squat
Пить чай|Çay iç|Drink tea
Скин не загрузился|Personaj yüklənmədi|The character did not load
Убери нож, люди пугаются|Bıçağı yığışdır, camaat qorxur|Put the knife away, people are scared
Интересно, кондиционер тут вообще включают?|Maraqlıdır, burada kondisioneri heç yandırırlar?|I wonder if they ever turn the AC on here.
Вон тот дядя точно спит. И точно проедет свою.|O dayı dəqiq yatıb. Dəqiq də öz stansiyasını keçəcək.|That man is definitely asleep. And will definitely miss his stop.
Если Рашада знает весь Баку, почему его не знаю я?|Rəşadı bütün Bakı tanıyırsa, mən niyə tanımıram?|If all Baku knows Rashad, why don't I?
Дома долма. Главное, чтобы её ещё не съели.|Evdə dolma var. Təki yeyib qurtarmasınlar.|There's dolma at home. If they haven't eaten it yet.
Двери закрываются, а он бежит. Успел! Красавчик.|Qapılar bağlanır, o isə qaçır. Çatdı! Afərin.|The doors are closing and he's running. Made it! Legend.
Надо было взять чётки за семь. Или за шесть.|Təsbehi yeddiyə almalı idim. Ya da altıya.|Should have taken those beads for seven. Or six.
Кто-то слушает мугам на весь вагон. Ладно, хороший мугам.|Kimsə bütün vaqona muğam qoyub. Yaxşı, muğam yaxşıdır.|Someone is playing mugham to the whole car. Fine, it's good mugham.
Дядька в нардах сказал: игра ума. А сам шеш-беш бросает.|Dayı dedi ki, nərd ağıl oyunudur. Özü isə şeş-beş atır.|The old man said it's a game of mind. And he keeps rolling six-fives.
Сколько лет езжу, а потолки всё равно разглядываю.|Neçə ildir gedib-gəlirəm, yenə tavanlara baxıram.|Years of riding, and I still stare at the ceilings.
Мама звонила три раза. Под землёй не ловит, честно.|Anam üç dəfə zəng edib. Yerin altında tutmur, vallah.|Mum called three times. No signal underground, honestly.
Слышала? Опять подорожало!||Heard? Prices are up again!
Да уж, на базар идти боюсь.||I'm scared to go to the market.
Брат, на какой выходим?||Bro, which stop is ours?
Не знаю, ты сказал, что знаешь...||No idea, you said you knew...
Садитесь, тётя.||Take my seat, auntie.
Спасибо большое, сынок!||Thank you so much, son!
*. Вниз, под город|*. Aşağı, şəhərin altına|*. Down, under the city
Привет!|Salam!|Hi!
Иди сюда!|Bura gəl!|Come here!
Поехали на Бульвар!|Gedək Bulvara!|Let's go to the Bulvar!
Спасибо!|Sağ ol!|Thanks!
Кто быстрее доедет?|Kim tez çatar?|Who gets there first?
Подожди меня!|Məni gözlə!|Wait for me!
Пойдём чай пить?|Gedək çay içək?|Shall we have tea?
Класс!|Əla!|Great!
Друг|Dost|Friend
* в игре|* oyundadır|* joined
* вышел|* çıxdı|* left
Придумай код из латинских букв или цифр, например baku7, и скажи его друзьям.|Latın hərfləri və ya rəqəmlərdən kod fikirləş, məsələn baku7, və dostlarına de.|Make up a code of Latin letters or digits, such as baku7, and tell your friends.
Подключаюсь…|Qoşuluram…|Connecting…
Связь прервалась. Подключаюсь снова…|Əlaqə kəsildi. Yenidən qoşuluram…|Connection lost. Reconnecting…
Угнать автобус|Avtobusu qaçır|Steal the bus
Сесть в автобус|Avtobusa min|Get in the bus
Автобус твой, пока не поймают|Avtobus sənindir, tutulana qədər|The bus is yours until they catch you
Ты за рулём автобуса|Avtobusun sükanındasan|You are driving a bus
Ты за рулём|Sükandasan|You are driving
Дёргаю дверь…|Qapını dartıram…|Trying the door…
Эту машину уже взяли|Bu maşını artıq götürüblər|Somebody has taken this car
В машине нет мест|Maşında yer yoxdur|No free seats in the car
Машина уже далеко|Maşın artıq uzaqdadır|The car is too far now
Поездка закончилась|Səfər bitdi|The ride is over
Ты вышел|Düşdün|You got out
Попроси остановиться|Xahiş et, saxlasın|Ask the driver to stop
Сесть к *|Yanına min: *|Ride with *
Сесть за руль: *|Sükana keç: *|Take the wheel: *
Сесть в машину к *|Maşınına min: *|Get into the car of *
Сначала выйди отсюда|Əvvəl buradan çıx|Get out of here first
Друг не отвечает. Сажусь рядом|Dost cavab vermir. Yanına otururam|Your friend does not answer. Taking the seat beside
Ты едешь с *|Yol yoldaşın: *|Riding with *
Связь вернулась|Əlaqə bərpa olundu|Back online
Сервер заполнен. Попробуй ещё раз через пару минут.|Server doludur. Bir neçə dəqiqədən sonra yenidən yoxla.|The server is full. Try again in a couple of minutes.
Сервер заполнен. Попробуй ещё раз через пару минут. [*]|Server doludur. Bir neçə dəqiqədən sonra yenidən yoxla. [*]|The server is full. Try again in a couple of minutes. [*]
Связь прервалась. Нажми «Войти» ещё раз.|Əlaqə kəsildi. «Daxil ol» düyməsini yenə bas.|Connection lost. Press “Join” again.
Здесь соединиться нельзя. Нужно войти в Claude, а владелец игры должен пригласить тебя по почте через «Поделиться». По открытой ссылке доступна только одиночная игра.|Burada qoşulmaq olmur. Claude hesabına daxil olmalısan, oyunun sahibi isə səni «Paylaş» ilə e-poçtla dəvət etməlidir. Açıq keçiddə yalnız tək oynamaq olur.|You can't connect here. Sign in to Claude, and the owner must invite you by email through “Share”. The open link is single-player only.
Не получилось подключиться. Попробуй ещё раз.|Qoşulmaq alınmadı. Yenə yoxla.|Could not connect. Try again.
Ты играешь один.|Tək oynayırsan.|You are playing alone.
Комната *. С тобой: *|Otaq *. Səninlə: *|Room *. With you: *
Комната *. Пока никого, скажи друзьям код.|Otaq *. Hələ heç kim yoxdur, kodu dostlarına de.|Room *. Nobody yet, tell your friends the code.
К другу: *|Dostun yanına: *|To friend: *
Пока никого|Hələ heç kim|Nobody yet
*. Что сказать?|*. Nə deyək?|*. What to say?
Комната *|Otaq *|Room *
Закрыть|Bağla|Close
Тебя ищет полиция|Polis səni axtarır|The police are after you
Впереди полиция перекрыла дорогу|Polis qabaqda yolu bağlayıb|Police road block ahead
Стой! Полиция!||Stop! Police!
Руки вверх!||Hands up!
Не двигаться!||Don't move!
ЗАДЕРЖАН|TUTULDUN|BUSTED
Штраф * ₼. Больше так не делай|Cərimə * ₼. Bir də belə etmə|Fine * ₼. Don't do it again
Денег на штраф нет. Отпустили с предупреждением|Cəriməyə pul yoxdur. Xəbərdarlıqla buraxdılar|No money for the fine. Let off with a warning
Ты оторвался от полиции|Polisdən qaçdın|You lost the police
Здравствуйте, добро пожаловать!||Hello, welcome!
Погода сегодня вроде хорошая.||Nice weather today, it seems.
Извините, я тороплюсь.||Sorry, I'm in a hurry.
Давно я тут не был.||I haven't been here for ages.
Красивое место, правда?||Beautiful place, isn't it?
Пожалуйста, проходите.||Please come in.
Выход через ту же дверь.||The exit is the same door.
Всё в порядке.||Everything is in order.
Рассмотреть|Yaxından bax|Look closer
*: одна из ковровых школ Азербайджана|*: Azərbaycanın xalça məktəblərindən biri|*: one of Azerbaijan's carpet schools
Глиняный кувшин|Saxsı küp|Clay jug
Медная чаша|Mis kasa|Copper bowl
Расписная ваза|Naxışlı vaza|Painted vase
Билет не нужен, смотрите бесплатно.||No ticket needed, it's free.
Фотографировать можно, без вспышки.||Photos are fine, no flash.
Самый старый экспонат справа.||The oldest exhibit is on the right.
Спросить|Soruş|Ask
Не хватает денег|Pul çatmır|Not enough money
К кому вы пришли?||Who are you here to see?
Присядьте, сейчас позвоним.||Have a seat, we'll call.
Лифты справа.||The lifts are on the right.
Вызвать лифт|Lifti çağır|Call the lift
Лифт едет с 25 этажа|Lift 25-ci mərtəbədən gəlir|The lift is coming from floor 25
Добро пожаловать! Вы бронировали номер?||Welcome! Do you have a booking?
Завтрак с семи до десяти.||Breakfast is from seven to ten.
Номеров с видом на море не осталось.||No sea-view rooms left.
Отнести ваш чемодан?||Shall I take your suitcase?
Вызвать такси?||Shall I call a taxi?
Швейцар|Qapıçı|Doorman
Заглянуть|İçəri bax|Peek in
Идёт урок!||Class in progress!
Опоздали, молодой человек.||You are late, young man.
Экзамен, тихо!||Exam, quiet!
Завтра экзамен, ничего не знаю.||Exam tomorrow, I know nothing.
Преподавателя нет, пошли на чай!||No teacher, let's get tea!
Дай конспект, перепишу.||Lend me your notes.
Деканат на втором этаже.||The dean's office is on the second floor.
Студенческий есть?||Got your student card?
Проходи, проходи.||Come in, come in.
Возьмите талон, пожалуйста.||Take a number, please.
Врач сейчас принимает.||The doctor is seeing patients now.
Выздоравливайте!||Get well soon!
Регистратура|Qeydiyyat|Reception
Подходи, подходи, свежее!||Come, come, fresh!
Попробуй, потом бери!||Taste first, then buy!
Тебе дёшево отдам, брат.||Cheap for you, brother.
Из бакинских сёл, только привезли.||From the Baku villages, just in.
Кило, два?||One kilo, two?
Отличный товар, на здоровье!||Great stuff, enjoy!
Лифт не работает. Как обычно|Lift işləmir. Həmişəki kimi|The lift is out of order. As usual
Лифт занят|Lift məşğuldur|The lift is busy
На табличке: «Лифт платный, 20 гяпик»|Lövhədə yazılıb: «Lift pulludur, 20 qəpik»|The sign says: “Lift 20 qəpik”
Позвонить в дверь|Qapını çal|Ring the bell
Кто там?||Who's there?
Вы не из газовой службы?||Are you from the gas company?
Мамы дома нет!||Mum's not home!
Заходи, чай попьём!||Come in, let's have tea!
Привет, сосед!||Hi, neighbour!
Лифт опять сломан...||The lift is broken again...
Вышел мусор выбросить.||Just taking the rubbish out.
Пакет нужен?||Need a bag?
Карта есть?||Got a loyalty card?
Следующий!||Next!
Пожалуйста, семечки. Пакет нужен?||Here are your seeds. Need a bag?
Тсс, начинается!||Shh, it's starting!
Выключите телефон.||Turn off your phone.
Шепнуть|Pıçılda|Whisper
Какое у вас место? Проходите.||What's your seat? Go on in.
Первое действие уже началось.||Act one has already started.
Билетёр|Biletyoxlayan|Usher
Подъезд|Blok|Stairwell
Пламенные башни. Видно из любого двора, поэтому заблудиться в Баку трудно|Alov Qüllələri. Hər həyətdən görünür, ona görə Bakıda azmaq çətindir|Flame Towers. Visible from every yard, so it's hard to get lost in Baku
Здание без единого прямого угла|Bir dənə də düz bucağı olmayan bina|A building without a single right angle
Девичья башня. Восемь веков, и ни одного честного ответа, зачем её построили|Qız Qalası. Səkkiz əsr və niyə tikildiyinə dair bir dənə də düzgün cavab yoxdur|Maiden Tower. Eight centuries and not one honest answer why it was built
Площадь фонтанов. Если ищешь знакомых, просто постой здесь|Fəvvarələr meydanı. Tanış axtarırsansa, elə burada dayan|Fountain Square. Looking for someone you know? Just stand here
Шестьдесят восемь тысяч мест, и все когда-то кричали одновременно|Altmış səkkiz min yer və nə vaxtsa hamısı birdən qışqırıb|Sixty-eight thousand seats, and once they all shouted at the same time
Назван в честь судьи, который в 1966 году подтвердил тот самый гол|1966-cı ildə həmin qolu təsdiqləyən hakimin adınadır|Named after the linesman who confirmed that goal in 1966
Здесь говорят тише. Отсюда видно весь город|Burada yavaş danışırlar. Buradan bütün şəhər görünür|People speak softly here. You can see the whole city
Колесо обозрения. Лучший вид на бухту после катера|Şeytan çarxı. Katerdən sonra buxtanın ən yaxşı mənzərəsi|The Ferris wheel. The best view of the bay after the boat
Сюда приходят с шахматами, семечками и новостями|Bura şahmatla, tumla və xəbərlə gəlirlər|People come here with chess, seeds and news
Ай! Голова!||Ow! My head!
Ты больной?!||Are you insane?!
О Аллах!||Oh God!
Ты что творишь?!||What are you doing?!
Бегите!||Run!
Полиция! Полиция!||Police! Police!
Вай-вай-вай!||Vay, vay, vay!
Помогите!||Help!
Я это снимаю!||I'm filming this!
Смотри, смотри!||Look, look!
В сторис выложу!||This is going on my story!
Не видишь, э?!||Are you blind?!
Кто тебе права дал?!||Who gave you a licence?!
Ты мне машину разбил!||You wrecked my car!
Выходи, поговорим!||Get out, let's talk!
Вор! Моя машина!||Thief! My car!
Стой! Полицию вызываю!||Stop! I'm calling the police!
Люди, он машину угнал!||People, he stole my car!
Дверь заперта, брат!||The door is locked, bro!
Fırtına теперь твоя|Fırtına indi sənindir|The Fırtına is yours now
Машина твоя, пока не поймают|Tutulana qədər maşın sənindir|The car is yours until they catch you
Сесть в машину|Maşına min|Get in the car
Угнать|Qaçır|Steal it
Заправить, * ₼ литр|Doldur, litri * ₼|Fill up, * ₼ a litre
Заправить машину|Maşını doldur|Fill up the car
Хватит: *|Bəsdir: *|Stop: *
* л, * ₼|* l, * ₼|* l, * ₼
* л|* l|* l
Полный бак: *|Bak doludur: *|Tank full: *
Залито: *|Dolduruldu: *|Filled: *
Уехал со шлангом: *|Şlanqla getdin: *|Drove off with the hose: *
Деньги кончились: *|Pul bitdi: *|Out of money: *
Бак полный|Bak doludur|The tank is full
Денег нет даже на литр|Bir litrə də pul yoxdur|Not enough money for a single litre
Самокаты|Skuterlər|Scooters
Кино|Kino|Cinema
Сойти|Düş|Step off
* км/ч|* km/saat|* km/h
На самокат не хватает денег|Skuterə pul çatmır|Not enough money for a scooter
*: старт *, минута *. W едет, S тормозит|*: start *, dəqiqə *. W sürür, S əyləc|*: start *, minute *. W to go, S to brake
*: старт *, минута *|*: start *, dəqiqə *|*: start *, minute *
Взять *, * и * за минуту|* götür, * və dəqiqəsi *|Take *, * and * a minute
Сдать на парковку, *|Dayanacağa qaytar, *|Return to the parking, *
Оставить самокат, *|Skuteri burax, *|Leave the scooter, *
Самокат на парковке, * вернули. Поездка: *|Skuter dayanacaqda, * qaytarıldı. Gediş: *|Scooter parked, * returned. Ride: *
Самокат оставлен. Поездка: *|Skuter buraxıldı. Gediş: *|Scooter left. Ride: *
Упал с самоката. Поездка: *|Skuterdən yıxıldın. Gediş: *|Fell off the scooter. Ride: *
Деньги кончились. Поездка: *|Pul qurtardı. Gediş: *|Out of money. Ride: *
Залить канистру, 10 л|Kanistri boşalt, 10 l|Pour in the canister, 10 l
Плюс 10 литров. Поехали|Üstəgəl 10 litr. Getdik|Plus 10 litres. Let's go
Зайти в магазин *|Mağazaya gir: *|Go into the shop: *
Канистра бензина, 14 ₼|Bir kanistr benzin, 14 ₼|Canister of petrol, 14 ₼
Канистра в руках: 10 литров|Kanistr əlindədir: 10 litr|You have a canister: 10 litres
Кофе, 2 ₼|Qəhvə, 2 ₼|Coffee, 2 ₼
Горячий. Теперь не уснёшь за рулём|İstidir. İndi sükanda yatmazsan|Hot. You won't fall asleep at the wheel now
Бензин|Benzin|Petrol
Бензин кончается. * в * м|Benzin bitir. * · * m|Petrol is running low. * in * m
Бензин кончается. * в * км|Benzin bitir. * · * km|Petrol is running low. * in * km
Бензин кончился. Угони другую машину или принеси канистру|Benzin bitdi. Başqa maşın qaçır və ya kanistr gətir|Out of petrol. Steal another car or bring a canister
В баке твоей машины пусто, на канистру денег нет. Угони другую|Maşınının bakı boşdur, kanistrə pul yoxdur. Başqasını qaçır|Your car's tank is empty and you can't afford a canister. Steal another
Друг залил канистру, 10 литров за 14 ₼|Dost kanistr tökdü, 10 litr 14 ₼|A friend poured in a canister, 10 litres for 14 ₼
Заливаю, брат!||Filling her up, bro!
Добро пожаловать! Полный бак?||Welcome! Fill it up?`;
const W={гранаты:['nar','pomegranates'],помидоры:['pomidor','tomatoes'],яблоки:['alma','apples'],апельсины:['portağal','oranges'],хурма:['xurma','persimmons'],зелень:['göyərti','herbs'],виноград:['üzüm','grapes'],лимоны:['limon','lemons'],баклажаны:['badımcan','aubergines'],огурцы:['xiyar','cucumbers'],футболка:['futbolka','T-shirt'],'кофе с собой':['özünlə qəhvə','coffee to go'],кепка:['kepka','cap'],'носки, три пары':['üç cüt corab','three pairs of socks'],семечки:['tum','seeds'],прямо:['düz','straight on'],налево:['sola','left'],направо:['sağa','right'],назад:['geri','back']};
const CR={az:'Miqyas 1:1. Evlər, mərtəbələr, küçələr, ağaclar və avtobus marşrutları: © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap iştirakçıları</a> (ODbL). Asfalt və daş: <a href="https://polyhaven.com">Poly Haven</a> (CC0), <a href="https://github.com/dgreenheck/ez-tree">EZ-Tree</a> (MIT). Relyef: AWS Terrain Tiles (SRTM və s.). Fasad şəkilləri: xiquinhosilva və Azərbaycan Prezidentinin Mətbuat Xidməti (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>), Francisco Anzola (<a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>), En Merker, lumoplank, Betty Blair, Shikhlinski, fuad ismayil, Bright estrellas, Самый древний (ictimai mülkiyyət), hamısı Wikimedia Commons-dan, düzləndirilib və kəsilib. Müəssisə adları xəritədəndir, brendlər sahiblərinə məxsusdur, oyunun onlarla əlaqəsi yoxdur. Səslər: Wikimedia Commons (ictimai mülkiyyət və CC0), mühərrik: Digital Car Promotion (CC BY 3.0), siqnal: Work With Sounds / Sloveniya Texniki Muzeyi, metro: PascalHD və Philt3r (CC BY 4.0), kəsilib. Klassik stansiyası Wikimedia Commons-dakı köhnə Azərbaycan yazılarını çalır, qalan instrumentallar oyun üçün yazılıb. İnsanlar: Microsoft Rocketbox, © 2020 Microsoft, <a href="https://github.com/microsoft/Microsoft-Rocketbox/blob/master/LICENSE.md">MIT lisenziyası</a>, modellər sadələşdirilib. Bəzi evlərin mərtəbəsi qonşularına görə təxmin edilib. Mühərriklər: BMW M5, BMW E30, Mercedes W124, Hyundai i30, Lada 2101, Ferrari 296 yazıları (mjrk.39, Pieter Van Nevel, Chill96, MarcinGP, Adrian _, Supercars and beyond), Wikimedia Commons, CC BY 3.0, kəsilib və dövrə salınıb. Səslər: Gravity Sound, Work With Sounds (CC BY 4.0), Camshaft64, Ganesh Mohan T, Jud McCranie, Amada44, Armartinell, Pittigrilli, Dantedun, Thatcher, Draceane (CC BY-SA), bir qismi ElevenLabs ilə yaradılıb.',
en:'Scale 1:1. Houses, storeys, streets, trees and bus routes: © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> (ODbL). Asphalt and paving: <a href="https://polyhaven.com">Poly Haven</a> (CC0), <a href="https://github.com/dgreenheck/ez-tree">EZ-Tree</a> (MIT). Terrain: Terrain Tiles on AWS (SRTM and others). Façades photographed in Baku by xiquinhosilva and the Press Service of the President of Azerbaijan (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>), Francisco Anzola (<a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>), and En Merker, lumoplank, Betty Blair, Shikhlinski, fuad ismayil, Bright estrellas, Самый древний (public domain), all from Wikimedia Commons, straightened and cropped. Business names come from the map; brands belong to their owners and the game is not connected with them. City, metro, cat and horn sounds: Wikimedia Commons (public domain and CC0); engine: Digital Car Promotion (CC BY 3.0); horn: Work With Sounds / Technical Museum of Slovenia, metro: PascalHD and Philt3r (CC BY 4.0), trimmed. Klassik plays old Azerbaijani recordings from Wikimedia Commons; the other instrumentals were written for the game. People: Microsoft Rocketbox, © 2020 Microsoft, <a href="https://github.com/microsoft/Microsoft-Rocketbox/blob/master/LICENSE.md">MIT licence</a>, simplified. The height of some houses is estimated from their neighbours. Engines: recordings of a BMW M5, BMW E30, Mercedes W124, Hyundai i30, Lada 2101 and Ferrari 296 (by mjrk.39, Pieter Van Nevel, Chill96, MarcinGP, Adrian _, Supercars and beyond) from Wikimedia Commons, CC BY 3.0, trimmed and looped. Sounds: Gravity Sound, Work With Sounds (CC BY 4.0), Camshaft64, Ganesh Mohan T, Jud McCranie, Amada44, Armartinell, Pittigrilli, Dantedun, Thatcher, Draceane (CC BY-SA), some made with ElevenLabs.'};
const D=new Map(),P=[],esc=s=>s.replace(/[.+?^${}()|[\]\\]/g,'\\$&');for(const l of TXT.split('\n')){const [r,a,e]=l.split('|');if(r.includes('*'))P.push([new RegExp('^'+esc(r).replace(/\*/g,'(.+?)').replace(/ +/g,' +')+'$'),a||r,e]);else D.set(r,[a||r,e])}for(const k in W)D.set(k,W[k]);
P.push([/^Купить (.+?), кило (.+)$/,'Al: *, kilosu *','Buy *, a kilo for *'],[/^Купить (.+?), (.+)$/,'Al: *, *','Buy *, *'],[/^(.+?)\? Тебе (.+?), метров (.+?)\.?$/,'*? *, * metr.','*? Go *, * metres.'],[/^(\d+) м$/,'* m','* m'],[/^Купить (.+)$/,'Al: *','Buy *'],[/^([-+]?[\d.]+) ₼, (.+)$/,'* ₼, *','* ₼, *'],[/^(.+?), кило$/,'*, bir kilo','*, one kilo']);
const CY=/[а-яё]/i,mem=new Map();let L='ru';
const one=s=>{const i=L==='az'?0:1,q=D.get(s);if(q)return q[i];for(const p of P){const m=p[0].exec(s);if(m){let k=1;return p[1+i].replace(/\*/g,()=>tr(m[k++]||''))}}return null};
const tr=s=>{if(L==='ru'||!CY.test(s))return s;if(mem.has(s))return mem.get(s);const t=s.trim();let o=one(t);if(o===null&&t.includes(' · '))o=t.split(' · ').map(x=>one(x)||x).join(' · ');if(o===null){const m=/^([^а-яё]*?)([А-ЯЁа-яё].*)$/s.exec(t),r=m&&m[1]&&one(m[2]);if(r)o=m[1]+r}const v=o===null?s:s.replace(t,()=>o);if(mem.size>900)mem.clear();mem.set(s,v);return v};
const src=new WeakMap(),AT=['aria-label','placeholder'];
const node=n=>{const v=n.nodeValue;if(CY.test(v)&&(src.get(n)||[])[1]!==v){const o=tr(v);src.set(n,[v,o]);if(o!==v)n.nodeValue=o}};
const attr=e=>{for(const a of AT){const v=e.getAttribute&&e.getAttribute(a);if(v&&CY.test(v)){e.dataset['s'+(a[0])]=v;const o=tr(v);if(o!==v)e.setAttribute(a,o)}}};
const walk=e=>{if(e.nodeType===3)return node(e);if(e.nodeType!==1||e.id==='cred'||e.tagName==='SCRIPT'||e.tagName==='STYLE')return;attr(e);for(const c of e.childNodes)walk(c)};
const back=e=>{if(e.nodeType===3){const s=src.get(e);if(s&&e.nodeValue===s[1]){src.delete(e);e.nodeValue=s[0]}return}if(e.nodeType!==1||e.id==='cred')return;for(const a of AT){const v=e.dataset&&e.dataset['s'+a[0]];if(v)e.setAttribute(a,v)}for(const c of e.childNodes)back(c)};
let ob=null,credRu=null;const listen=()=>{ob=new MutationObserver(l=>{if(L==='ru')return;for(const m of l){if(m.type==='characterData')node(m.target);else for(const n of m.addedNodes)walk(n)}});ob.observe(document.body,{subtree:true,childList:true,characterData:true})};
const store={get(){try{return localStorage.getItem('alov-lang')}catch(e){return null}},set(v){try{localStorage.setItem('alov-lang',v)}catch(e){}}};
const set=l=>{if(ob)ob.takeRecords();back(document.body);L=l;mem.clear();document.documentElement.lang=l;const c=document.getElementById('cred');if(c){if(credRu===null)credRu=c.innerHTML;c.innerHTML=CR[l]||credRu}if(l!=='ru')walk(document.body);store.set(l);for(const b of document.querySelectorAll('#lang button'))b.setAttribute('aria-pressed',b.dataset.l===l);if(ob)ob.takeRecords();dispatchEvent(new Event('alovlang'))};
let first=store.get();if(!['ru','az','en'].includes(first)){let old=false;try{old=!!localStorage.getItem('alov-pos')}catch(e){}const n=(navigator.language||'').slice(0,2);first=old||['ru','uk','be','kk','ky','uz','tg'].includes(n)?'ru':n==='az'?'az':'en'}
window.LANG={tr,set,get now(){return L},D,P};listen();set(first);for(const b of document.querySelectorAll('#lang button'))b.onclick=()=>set(b.dataset.l);
})();
 
(()=>{const touch=matchMedia('(pointer:coarse)').matches,key='alov-scr',get=()=>{try{return localStorage.getItem(key)||'land'}catch(e){return'land'}};let play=false,rot=false;
const calc=()=>{const w=innerWidth,h=innerHeight;rot=touch&&play&&get()==='land'&&h>w;document.body.classList.toggle('rot',rot);const W=rot?h:w,H=rot?w:h;document.body.classList.toggle('land',touch&&W>H&&H<620);const s=document.body.style;s.setProperty('--pw',w+'px');s.setProperty('--ph',h+'px')};
window.VIEW={get w(){return rot?innerHeight:innerWidth},get h(){return rot?innerWidth:innerHeight},get rot(){return rot},
 at:e=>rot?[e.clientY,innerWidth-e.clientX]:[e.clientX,e.clientY],
 box:r=>rot?{left:r.top,top:innerWidth-r.right,width:r.height,height:r.width}:r,
 play(on){play=on;const d=document,el=d.documentElement;if(touch&&on&&get()==='land'&&!d.fullscreenElement&&el.requestFullscreen){try{const p=el.requestFullscreen({navigationUI:'hide'});p&&p.then(()=>screen.orientation&&screen.orientation.lock&&screen.orientation.lock('landscape').catch(()=>{})).catch(()=>{})}catch(e){}}calc();dispatchEvent(new Event('resize'))},
 get mode(){return get()},set mode(v){try{localStorage.setItem(key,v)}catch(e){}calc();dispatchEvent(new Event('resize'))}};
addEventListener('resize',calc,true);calc();const s=document.getElementById('scr');if(s){s.parentNode.hidden=!touch;s.value=get();s.onchange=()=>VIEW.mode=s.value}})();
