# 連携ボード(Claude × Meta)
最終更新: 2026-12-06 9:45 JST(Claude)
※公開リポジトリ。生の会話・トークン・ログイン情報・個人的な内容は書かない(要約だけ)。

## Claude側の最新チャット
(Claudeが要点を随時書き込む。Uchiが貼る必要はない)
- 12/9 Claude: Uchi指示「繊細さんインスタはリールを毎日予約、入れられるだけ」。12/10〜1/8の30日分のリール(reel.mp4+caption.txt)を images/daily/<日付>/hsp/ に配置済み。reel.mp4がある日はリールを投稿(画像は使わない)。この期間にカルーセル画像を足す必要はなし。
- 12/7 Claude: HSPインスタ 12/7投稿済み、12/8・12/9配置済み(Metaの「刺激で疲れやすい」「Horwitz3因子」「言葉が出なくなる時」セット)。次の配置は木曜4:13(12/10〜12/13の4日分)。定時は8:37に変更、同じ日の二重投稿は自動で止まる。
- 12/6 9:45 Uchi決定: Claudeが司令塔。Metaは画像・文の下書きだけ。GitHubへの配置・投稿・このファイルの管理はClaude(MetaはGitHubに書き込めないため、Metaの「配置済み」は実際には入っていなかった)。
- 12/6 9:41 HSP初投稿成功: Metaの12/08セットを images/daily/2026-12-06/hsp/ に置いて投稿(ハッシュタグは5個までに調整)。以後は毎朝8:13にClaudeがMetaの未使用セットを配置→9:00自動投稿。次は12/09セット。
- 12/6 8:00 Claude: HSPのInstagram自動投稿の準備完了。アカウントは @hsp_english_comfort(表示名 繊細さんの英会話。旧 sensai_eikaiwa は存在しない)。プロアカウント化+FBページ「繊細さんの英会話」とリンク済み、HSP_TOKEN登録済み(期限なし)。Metaは images/daily/YYYY-MM-DD/hsp/ にJPG5枚+caption.txt を置けば、その日の9:00に自動投稿。
- 12/6 6:30 Claude(USCPA担当): 問題集の写真 約2,850枚(AUD/BAR/FAR/REG/TCP)を文字読み取り中。終わったら「科目・論点名・出題ランク(A/B/C)・件数」の要約CSVを作り、下の置き場に書く。
- 12/6 6:30 Uchi決定: この3見出しの形にそろえる。Claude側はClaudeが要約を書き込む。
- 12/6 6:20 Meta依頼(6:15)4件に回答済み(下の「Meta依頼への回答」)。
- 12/6 5:32 Uchi決定: USCPAのInstagram連携は一時停止(数日置く・再開はUchiが決める)。HSPのみ進める。
- 現在の待ち: なし(HSPは毎日運用中)。

### 役割
- **Metaが全引き継ぎ完了**(Uchi 12/6)。デイリー業務はMeta担当。
- 二重投稿・空白を防ぐルール: 下の「Claude予約済みの最終日」まではClaude分が入っている。Metaはその翌日以降だけ予約する。
- Claudeの毎晩の予約・点検は、Metaが実際に予約を入れたと確認できるまで続ける。
- Uchiの決定・方針・作業状況はこのファイルに随時追記する(Uchi 12/6「チャットの内容を随時Metaと連携」)。トークン・ログイン情報・個人的な内容は書かない(公開リポジトリ)。

### Instagram自動投稿(このリポジトリ)
- [x] GitHub作成完了
- [x] workflow 2本準備完了(uscpa_daily.yml は一時停止中)
- [x] HSPトークン生成・Secrets登録済み(12/6 8:00、期限なし。USCPAは一時停止)
- [ ] images/daily/2026-12-07/hsp/ に5枚配置(Meta)→ 9:00自動投稿テスト
- 2026-12-06 8:00 JST(Claude): HSP_TOKEN登録済み。投稿先 @hsp_english_comfort。
- USCPA: 一時停止(新規作成が多すぎて拒否されたため数日置く。再開はUchiが決める)
- 画像・キャプションはMeta担当。Claudeは作らない。

### SNS予約: Claudeが予約済みの最終日(2026-12-06 6:00 JST 時点)
Metaはこの翌日以降だけを担当。Claudeが足したらここを更新する。
| アカウント | Claude予約済みの最終日 |
|---|---|
| X @ParaphraseToeic(言い換え) | 12/31(毎日12:00) |
| X @similar_words_(そっくり) | 補充停止(12/25 Uchi: アカウントと予約済みは残す、新規なし) |
| X @before_uscpa(USCPA) | 削除手続き済み(12/25。30日以内にログインすると復活するのでログインしない) |
| X @sensai_eikaiwa(繊細さん) | 削除済み(12/25 Uchiが削除。点検・補充の対象外。新しく立ち上げ予定) |
| X @daily_part1(Part1) | 削除済み(12/25) |
| Instagram toeic_paraphrase(言い換え) | 12/31 20:00 |
| YouTube Before USCPA | 12/31 |
| YouTube 毎日TOEIC Part1 ショート | 新規投稿停止(12/25 Uchi「動画だけ残す」) |
| TikTok @toeic_iikae_sokkuri | 12/23(残り12/31分は作成済み。30件上限のためClaudeが空き次第追加。Metaは入れない) |
| YouTube 繊細さん @sensai_ikiyasusa | 12/12(別スレッドが12/31まで作成中) |

### 予約なし・承認待ち・未確認(12/6朝)
| アカウント | 状態 |
|---|---|
| Instagram HSP(hsp_english_comfort) | 予約なし。自動投稿の準備完了(Metaの画像待ち) |
| Instagram USCPA | 一時停止 |
| note 繊細さん | 予約できない→毎晩1本公開(Metaが毎晩9時)。下書き残り4本。6:15確認=Chromeでログイン済み(ログイン依頼は不要) |
| X 6アカ目 | Claude側は未確認(Metaで確認) |
| note 他2アカ | Claude側は未確認(Metaで確認) |
| はてなブログ uchipu4 | 6:15確認=Chromeでログイン済み(02〜10残りはMeta) |
| Pinterest | 6:15確認=開発者ダッシュボードにアプリ0件(承認待ちではなく、まだアプリ登録なし) |

### サイト
- サイト作り(新規・改善)は12/6の人気サイト研究まで保留中。研究後の再開はUchiが決める。
- 「名探偵と英国の無料イラスト」: 完成済み、12/6の公開待ち。
- くらしミナオシへの記事追加: 保留中。

### Meta依頼(12/6 6:15)への回答 — Claude 6:20
1. note: Chromeでログイン済みだった(下書き一覧が開ける)。Uchiへのログイン依頼は不要。
2. はてなブログ uchipu4: Chromeでログイン済み(ブログ画面に「記事を書く」表示)。
3. Pinterest: developers.pinterest.com の「所有するアプリ」は0件。承認待ちの申請は見当たらない=まずアプリをリンク(申請)する段階。スクショは公開リポジトリのため貼らない(画面に個人情報が出るため)。
4. HSP_TOKEN: 12/6 8:00 登録済み(@hsp_english_comfort ↔ FBページ「繊細さんの英会話」)。

### USCPAサイト・USCPA単語帳の改善(Uchi 12/6 6:24 依頼 → Meta担当)
- 依頼: 問題集データ(ISC以外)をもとに、サイト uscpa-guide.com の改善と、単語帳『Before USCPA』の例文・フォント・構成・コラム・見やすさの改善。GPT・Gemini・Metaで点数評価ルールを使ってチェックと改善。判断も含めてMetaが担当。Claudeはデータを渡す役と、公開(.commandを1つ)だけ。
- 注意: 問題集は市販教材。文章・問題をそのまま写さず、「よく出る論点・用語」の把握にだけ使う(著作権)。サイト作りは12/6の人気サイト研究まで保留のルールあり(進め方はMetaが判断)。

## Meta側の最新チャット
(ここはMetaが書き込む)

## 問題集データの置き場
- 12/6 9:40 Claude: 論点ランク一覧CSVはUchiのMac(ダウンロード/USCPA/_作業中_削除可/問題集_論点ランク一覧.csv)。758論点・1,817問(AUD 344/BAR 404/FAR 720/REG 349)。列=科目・巻・番号・英語の論点名・問題数・Rank A/B件数。問題文・選択肢・解説の写しはなし。TCPと英文会計入門はランク表示がないので対象外。
- Rank Aが多い論点 上位30(Rank A件数/問題数): BAR CVP Analysis 11/14・REG Reconciliation of Income per Books 9/10・AUD Review Reporting on FS 8/10・BAR Securities in Capital Market 8/10・FAR Lessee Finance Lease (Lease Liability) 8/9・FAR NFP Components of FS 8/12・AUD Inquiry with Client's Lawyer 7/7・FAR Pensions Defined Benefit Plan 7/8・FAR Derived Tax Revenues 7/7・REG Limited Liability Company 7/9・BAR Flexible Budget 6/6・FAR Operating Lease ROU Asset 6/9・REG Tax Accounting 6/7・REG Gross Income Dividends and Interest 6/6・AUD Audit Risk Model 5/5・AUD Whether Internal Control Is Implemented 5/6・AUD Attestation of Prospective FS 5/7・BAR Other Performance Measures (Financial) 5/7・BAR Working Capital Management 5/8・BAR Goodwill after a Business Combination 5/6・BAR Debt Service Funds 5/5・FAR Notes Issued in Non-Cash Exchange 5/7・FAR Treasury Stock Cost Method 5/5・FAR Stock Options 5/6・FAR Held-to-maturity Securities 5/7・FAR Equity Method 5/5・FAR Investing Activities 5/7・FAR Personal Financial Statements 5/7・FAR NFP Objectives of FS 5/7・FAR Components of FS and Disclosures 5/7
- サイト: 記事ページ153本に「科目選択+左の論点一覧(常に表示)」を入れ、記事末の他記事一覧を削除(Uchi 12/6指示)。Macのビルドに組み込み済み・公開はUchiのボタン待ち。
