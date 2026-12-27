"""ページの中身。build.py が読む。"""
MAIL = "rintaro.sakino@process-craft-ai.com"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"

JA_INDEX = """<h1>ピンポンへいき<br><span style="font-size:1.1rem">インターホンで吠える犬の練習</span></h1>
<p class="lead">ピンポンが鳴るたびに玄関へ走って吠える。会議中も、夜の宅配も気が気じゃない。ピンポンへいきは、iPhone をチャイムのそばに置くだけで、愛犬がチャイムの音に少しずつ慣れる練習ができる iPhone アプリです。</p>
<img class="hero" src="shot-ja.jpg" alt="練習中の画面。「いま、ほめて」と表示されている">
<div class="card"><h2 style="margin-top:0">吠えたら iPhone が聞き分けて、自動で小さく</h2>
<p>チャイムをごく小さな音で鳴らし、愛犬が吠えたかを iPhone が聞き分けます。吠えたら音を止めて 2 段小さく。10 秒静かにいられたら「いま、ほめて」とお知らせし、次は 1 段大きく。音量の上げ下げを人が付きっきりでやる必要はありません。</p></div>
<div class="card"><h2 style="margin-top:0">わが家のチャイムで練習</h2><p>玄関のチャイムを録音すれば、いつもの音でそのまま練習できます。ピンポン・オートロックの呼び出し音・ノックなど、このアプリで作った音も選べます。</p></div>
<div class="card"><h2 style="margin-top:0">へいき音量が上がっていくのが見える</h2><p>その日いちばん大きく、吠えずにいられた音量を「へいき音量」として残し、2 週間の変化を折れ線で見られます。1 回の練習は 5 分まで。</p></div>
<div class="card"><h2 style="margin-top:0">プライバシー</h2><p>吠えの聞き分けは iPhone の中だけで行い、音を保存・送信しません。アカウント登録もいりません。</p></div>
<p class="muted">震える・隠れる・パニックになるなど、強く怖がる様子があるときは、獣医師や動物の行動の専門家にご相談ください。このアプリは病気や不安の治療をするものではありません。</p>
"""

EN_INDEX = """<h1>Pinpon Heiki<br><span style="font-size:1.1rem">Doorbell calm practice for barking dogs</span></h1>
<p class="lead">Does your dog run to the door barking every time the doorbell rings? Pinpon Heiki helps your dog get used to the doorbell, one quiet step at a time. Just place your iPhone near the door and press Start.</p>
<img class="hero" src="../shot-en.jpg" alt="Practice screen showing Reward now">
<div class="card"><h2 style="margin-top:0">It listens for barking and turns the chime down by itself</h2>
<p>The app plays the chime very softly and listens on-device for barking. If your dog barks, it stops and drops two steps. After 10 quiet seconds it tells you "Reward now" and goes up one step next time.</p></div>
<div class="card"><h2 style="margin-top:0">Practice with your own doorbell</h2><p>Record your real doorbell, or pick one of the chimes and knocks made for this app.</p></div>
<div class="card"><h2 style="margin-top:0">Watch the calm level rise</h2><p>See the loudest step your dog stayed quiet at each day, over two weeks. Sessions last up to 5 minutes.</p></div>
<div class="card"><h2 style="margin-top:0">Private by design</h2><p>Barking is detected on your iPhone only. Nothing is recorded or sent. No account needed.</p></div>
<p class="muted">If your dog trembles, hides or panics, please talk to a veterinarian or a behavior professional. This app does not treat illness or anxiety.</p>
"""

JA_PRIVACY = f"""<h1>プライバシーポリシー</h1><p class="muted">最終更新日: 2026年12月28日</p>
<p>Process Craft AI（以下「私たち」）は、iPhone アプリ「ピンポンへいき」（以下「本アプリ」）での情報の取り扱いを次のとおり定めます。</p>
<h2>1. 集める情報</h2><p>本アプリは、利用者を特定できる情報を私たちのサーバーに集めません。アカウント登録はなく、外部の分析・広告の仕組みも使っていません。</p>
<h2>2. マイク</h2><p>練習中とマイクの確認の画面を開いている間だけ、マイクの音を使って愛犬が吠えたかを判定します。判定は iPhone の中（Apple の音の分類の機能）だけで行い、音は録音・保存・送信しません。</p>
<h2>3. 端末に残るもの</h2><p>愛犬の名前、選んだ音、練習の記録（日時・段・鳴らした回数・吠えた回数）、録音した玄関のチャイムの音は、iPhone の中だけに保存します。本アプリを削除すると消えます。</p>
<h2>4. 購入</h2><p>プレミアムの購入と管理は Apple の App Store が行います。私たちがお支払いの情報を受け取ることはありません。</p>
<h2>5. 第三者への提供</h2><p>上のとおり情報を集めないため、第三者に提供することはありません。</p>
<h2>6. 変更</h2><p>内容を変える場合は、このページでお知らせします。</p>
<h2>7. お問い合わせ</h2><p>Process Craft AI　<a href="mailto:{MAIL}">{MAIL}</a></p>
"""

EN_PRIVACY = f"""<h1>Privacy Policy</h1><p class="muted">Last updated: December 28, 2026</p>
<p>This policy explains how Process Craft AI ("we") handles information in the iPhone app Pinpon Heiki (the "App").</p>
<h2>1. Information we collect</h2><p>The App does not collect personally identifiable information on our servers. There is no account, and no third-party analytics or advertising SDK is used.</p>
<h2>2. Microphone</h2><p>Only while the practice or microphone check screen is open, the App uses microphone audio to detect whether your dog barks. Detection runs entirely on your iPhone (Apple's on-device sound classification). Audio is never recorded, stored or sent.</p>
<h2>3. Data stored on your device</h2><p>Your dog's name, chosen sound, practice history (date, step, number of chimes and barks) and any doorbell sound you record are stored only on your iPhone and are removed when you delete the App.</p>
<h2>4. Purchases</h2><p>Premium purchases are processed and managed by Apple's App Store. We do not receive your payment information.</p>
<h2>5. Sharing</h2><p>Because we collect no information, we do not share any with third parties.</p>
<h2>6. Changes</h2><p>We will post any changes on this page.</p>
<h2>7. Contact</h2><p>Process Craft AI　<a href="mailto:{MAIL}">{MAIL}</a></p>
"""

JA_TERMS = f"""<h1>利用規約</h1><p class="muted">最終更新日: 2026年12月28日</p>
<p>この規約は、Process Craft AI（以下「私たち」）が提供する iPhone アプリ「ピンポンへいき」（以下「本アプリ」）の利用条件を定めます。本アプリを使った時点で、この規約に同意したものとします。</p>
<h2>1. 本アプリの内容</h2><p>本アプリは、チャイムの音を小さな音から鳴らし、愛犬が吠えたかを iPhone で判定して音量を変える、音に慣れる練習を手伝う道具です。獣医療・病気や不安の治療を行うものではなく、吠えが止むことを約束するものでもありません。吠えの判定は周りの音などで外れることがあります。</p>
<h2>2. 安全について</h2><p>愛犬が強く怖がる様子（震える・隠れる・パニックになるなど）を見せたら練習をやめ、獣医師や動物の行動の専門家にご相談ください。練習の音量は、ご家族や近所に配慮してお使いください。</p>
<h2>3. プレミアム（自動更新のサブスクリプション）</h2>
<ul><li>年額 2,800 円（はじめての方は 7 日間無料）と月額 480 円があります。価格は App Store に表示される額が優先します。</li>
<li>お支払いは購入の確定時に Apple ID に請求されます。無料期間がある場合は、無料期間が終わった時点で請求されます。</li>
<li>期間が終わる 24 時間前までに解約しない限り、同じ期間で自動的に更新され、更新前の 24 時間以内に請求されます。</li>
<li>解約と管理は、iPhone の設定アプリ →［Apple ID］→［サブスクリプション］から行えます。期間の途中で解約しても、その期間の終わりまで使えます。</li>
<li>返金は Apple の定めに従います。</li></ul>
<p>本規約に定めのないことは、Apple の標準使用許諾契約（<a href="{EULA}">Licensed Application End User License Agreement</a>）に従います。</p>
<h2>4. 禁止すること</h2><p>本アプリを分解・改変・再配布すること、法令や公序良俗に反する使い方をすること。</p>
<h2>5. 免責</h2><p>私たちは、本アプリの利用によって生じた損害について、私たちの故意または重大な過失による場合を除き、責任を負いません。</p>
<h2>6. 変更</h2><p>規約を変える場合は、このページでお知らせします。</p>
<h2>7. 準拠法</h2><p>この規約は日本法に従います。</p>
<h2>お問い合わせ</h2><p><a href="mailto:{MAIL}">{MAIL}</a></p>
"""

EN_TERMS = f"""<h1>Terms of Use</h1><p class="muted">Last updated: December 28, 2026</p>
<p>These terms govern your use of the iPhone app Pinpon Heiki (the "App") provided by Process Craft AI ("we"). By using the App, you agree to these terms.</p>
<h2>1. What the App does</h2><p>The App helps with doorbell desensitization practice: it plays a chime starting very softly and changes the volume based on on-device bark detection. It is not veterinary care, does not treat illness or anxiety, and does not guarantee that barking will stop. Bark detection can be wrong in noisy environments.</p>
<h2>2. Safety</h2><p>If your dog shows strong fear (trembling, hiding, panicking), stop practicing and consult a veterinarian or a behavior professional. Please be considerate of family and neighbors when choosing the volume.</p>
<h2>3. Premium (auto-renewing subscription)</h2>
<ul><li>Premium is available yearly (with a 7-day free trial for new subscribers) or monthly. Prices shown in the App Store apply.</li>
<li>Payment is charged to your Apple ID when you confirm the purchase, or at the end of the free trial if one applies.</li>
<li>The subscription renews automatically for the same period unless cancelled at least 24 hours before the end of the current period. The renewal is charged within 24 hours before the period ends.</li>
<li>Manage or cancel in Settings → [your name] → Subscriptions. If you cancel, you keep access until the end of the current period.</li>
<li>Refunds are handled by Apple under its policies.</li></ul>
<p>Anything not covered here is governed by Apple's <a href="{EULA}">Licensed Application End User License Agreement</a>.</p>
<h2>4. Prohibited use</h2><p>Reverse engineering, modifying or redistributing the App, or using it in violation of law.</p>
<h2>5. Disclaimer</h2><p>Except for our willful misconduct or gross negligence, we are not liable for damages arising from use of the App.</p>
<h2>6. Changes</h2><p>We will post any changes on this page.</p>
<h2>7. Governing law</h2><p>These terms are governed by the laws of Japan.</p>
<h2>Contact</h2><p><a href="mailto:{MAIL}">{MAIL}</a></p>
"""

JA_SUPPORT = f"""<h1>サポート</h1>
<p>ご質問・不具合のご連絡は、メールでお送りください。2〜3 日以内にお返事します。</p>
<div class="card"><a href="mailto:{MAIL}?subject=%E3%83%94%E3%83%B3%E3%83%9D%E3%83%B3%E3%81%B8%E3%81%84%E3%81%8D">{MAIL}</a></div>
<h2>よくある質問</h2>
<h3>吠えても音が下がりません</h3><p>iPhone が愛犬から遠すぎるか、周りの音が大きい可能性があります。iPhone を愛犬がいつもいる場所から 2〜3 m ほどに置き、テレビなどを消してお試しください。設定の「マイクの聞き取りを確かめる」で、吠えたときに輪が赤くなるかを確かめられます。</p>
<h3>練習のたびに音の大きさが違う気がします</h3><p>段の大きさは iPhone 本体の音量を基準にしています。練習の前の画面に前回の音量が出るので、同じ音量にそろえてください。</p>
<h3>練習中に画面を閉じたら止まりました</h3><p>吠えを聞くために、練習は画面を開いている間だけ続きます。練習中は画面が消えないようにしています。</p>
<h3>プレミアムを解約したい</h3><p>iPhone の設定アプリ →［Apple ID］→［サブスクリプション］→「ピンポンへいき」から解約できます。</p>
<h3>機種を変えたらプレミアムが消えました</h3><p>同じ Apple ID でサインインし、アプリの設定かプレミアムの画面の「購入を復元」を押してください。練習の記録は端末の中だけにあるため、新しい機種には移りません。</p>
"""

EN_SUPPORT = f"""<h1>Support</h1>
<p>For questions or bug reports, please email us. We usually reply within 2–3 days.</p>
<div class="card"><a href="mailto:{MAIL}?subject=Pinpon%20Heiki">{MAIL}</a></div>
<h2>FAQ</h2>
<h3>The volume doesn't go down when my dog barks</h3><p>Your iPhone may be too far from your dog, or the room may be noisy. Place it about 2–3 m (6–10 ft) from where your dog usually is and turn off the TV. In Settings, "Check the microphone" shows a red ring when barking is heard.</p>
<h3>The steps sound different each time</h3><p>Steps are measured from your iPhone's volume. The screen before practice shows last time's volume, so match it.</p>
<h3>Practice stopped when I left the screen</h3><p>To listen for barking, practice only runs while the screen is open. The screen stays on during practice.</p>
<h3>How do I cancel Premium?</h3><p>Go to Settings → [your name] → Subscriptions → Pinpon Heiki.</p>
<h3>Premium is missing on my new iPhone</h3><p>Sign in with the same Apple ID and tap "Restore Purchases" in Settings or on the Premium screen. Practice history stays on your old device and does not transfer.</p>
"""

PAGES = {
    ("ja", "index"): ("ピンポンへいき - インターホンで吠える犬の練習", "愛犬が吠えたら iPhone が聞き分けて、チャイムを自動で小さくする音慣らしの練習アプリ。", JA_INDEX),
    ("ja", "privacy"): ("ピンポンへいき - プライバシーポリシー", "ピンポンへいきのプライバシーポリシー。音は iPhone の中だけで判定し、保存も送信もしません。", JA_PRIVACY),
    ("ja", "terms"): ("ピンポンへいき - 利用規約", "ピンポンへいきの利用規約とプレミアム（自動更新のサブスクリプション）の条件。", JA_TERMS),
    ("ja", "support"): ("ピンポンへいき - サポート", "ピンポンへいきのお問い合わせ先とよくある質問。", JA_SUPPORT),
    ("en", "index"): ("Pinpon Heiki - Doorbell Calm for Barking Dogs", "Your iPhone hears your dog bark and turns the doorbell chime down by itself. Doorbell desensitization practice, one quiet step at a time.", EN_INDEX),
    ("en", "privacy"): ("Pinpon Heiki - Privacy Policy", "Pinpon Heiki privacy policy. Barking is detected on your iPhone only; nothing is recorded or sent.", EN_PRIVACY),
    ("en", "terms"): ("Pinpon Heiki - Terms of Use", "Pinpon Heiki terms of use and Premium subscription terms.", EN_TERMS),
    ("en", "support"): ("Pinpon Heiki - Support", "Contact and FAQ for Pinpon Heiki.", EN_SUPPORT),
}
