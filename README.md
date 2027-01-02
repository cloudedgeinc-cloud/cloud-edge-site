# cloud-edge-site

株式会社 CLOUD EDGE 公式サイト（https://cloud-edge.tokyo）。
投資信託教育 初級編の入口を訴求するランディングページ。GitHub Pages で配信。

- `index.html` … ページ本体（CSS / JS 同梱）。申込フォーム・アンケート送信先・動画 URL は末尾の `CONFIG` で設定
- `img/` … 画像（背景写真・イラスト・OGP・ファビコン）
- `video/digest.mp4` … 初級編 1 分ダイジェスト
- `video/intro.mp4` … 個人向け入口動画（約3分40秒 音声つき）。`video/intro_loop.mp4` は音なしの冒頭、`img/intro_poster.jpg` は静止画。初めての人だけロゴの後に全画面で表示（localStorage `ce_film_seen`）、2回目からはファーストビューの動画カードから再生。字幕の時刻は `index.html` 内の `CC`
- `CNAME` … 独自ドメイン設定（GitHub Pages）
- `lab/` … 経営者向け SANDBOX LAB（https://cloud-edge.tokyo/lab/ ）。申し込みは管理台帳の「アンケート流入」に流入元 SANDBOX LAB で届く。申し込みは SANDBOX PLAY のみ（SESSION は PLAY 参加者へ後日案内）。`lab/index.html` が正本（2026-12-28 に全面差し替え）
- `lab/video/sandbox_lab.mp4` … SANDBOX LAB の紹介動画（3分42秒 音声つき）。`sandbox_lab_loop.mp4` は音なしの冒頭。初めての人だけロゴの後に全画面で表示（localStorage `ce_lab_film_seen`）、2回目からは最初の画面の動画（`sandbox_lab_card.mp4` 音なし）から再生。字幕の時刻は `lab/index.html` 内の `CC`
- `art/` … 経営者のための現代アート講座（https://cloud-edge.tokyo/art/ ）。ホーム画面名は CLOUD EDGE ART。`art/index.html` が正本。初めての人だけロゴの後に全画面で動画を表示（localStorage `artlp_seen`）。開催日程は `#schedule`（第1回 2027-01-30 13:00 渋谷区宇田川町 定員20名）。参加申し込みは Google フォーム「現代アート講座 参加申し込み」（cloudedge.inc アカウント）へ。参加費 3000円
- `art/video/digest.mp4` … 現代アート講座のダイジェスト（3分25秒 音声つき。日程は「ホームページからご覧ください」と案内）
- `sound/logo.js` … ロゴの画面（`#splash`）の効果音。ホーム・corporate・educator・art・lab・app の全ページ共通で、各ページから `/sound/logo.js` を読み込む。ブラウザの決まりで自動では鳴らせない端末（多くのスマホ）では音のボタンが出て、さわるとロゴが出直して鳴る。各ページの「2.1秒で閉じる」処理は `window.__ceHold` を待つ形。元の音は `sound/logo.mp3`（Material Design Sound Resources / Google CC BY 4.0 を加工。フッターにクレジットあり 消さない）
- 動画の効果音 … `video/intro.mp4` `corporate/video/*.mp4` `lab/video/sandbox_lab.mp4` `art/video/digest.mp4` のロゴが出る場面にも同じ音が入っている
- `app/` の管理ホーム「お問い合わせ」… 外から届いた連絡（法人ページのフォーム＝台帳「法人アンケート」／ホームページ・SANDBOX LAB のアンケート＝台帳「アンケート流入」）を一覧で見て 進み具合とメモを付ける。裏側は管理台帳のスクリプトの `aqAdminInbox` `aqAdminInboxSet` `aqAdminInboxResend`。法人のお問い合わせには `onCorpSubmit` が調査レポート（`corporate/doc/report-2027.pdf`）と料金のご案内（ドライブのPDF スクリプトのプロパティ `PRICE_PDF_ID`）を自動で返信し 台帳の「自動返信」列に記録する。料金のPDFはサイトには置かない
- `coach/` … 講師の練習アプリ「TALK EDGE（伝え方コーチング）」（https://cloud-edge.tokyo/coach/ ）。登録講師のメールアドレスで入る。お題・言い方・画面は `coach/app.dat` に暗号化して置き、開く鍵はログイン後に裏側から渡す（このリポジトリは公開なので 中身の原本と鍵は置かない）。裏側は「顧客カルテ」のスクリプトの `coach.gs`（`coEnter` `coInit` `coPut` `coGrade` `coHear` など）、記録は「顧客カルテ 台帳」の「コーチ記録」「コーチ追加」タブ。中身の原本は claude.ai の非公開アーティファクト「TALK EDGE（伝え方コーチング）」。会話稽古（お客様役のAIと話す）は `coTalk` `coTalkG`。講師育成アプリのホームと管理ホームの入口は `app/main.html` の `coachLink()`
- `app/el/` … 講師育成アプリの eラーニング（5講座39章 2027-01-02）。`e{講座}_{章}.bin` が動画（mp4）、`q.bin` がテスト210問（章ごとの先頭3問＝その章のまとめ3点に対応する章テスト 残りは講座の終わりのまとめテスト用）。このリポジトリは公開なので AES-GCM で暗号化して置き（先頭12バイトがIV）、開く鍵は登録を確かめてから裏側の `aqElKey` が渡す。原本と鍵はここに置かない。`.jpg` は題の画面。講座と章の題・分は `app/main.html` の `EL_CO`。記録は `S.best[id]`（章は3問中2問 まとめテスト `e{講座}_9` は20問中16問で修了）と `S.done[id]`・`S.done['w:'+id]`（見終えた日）で、台帳「アプリ保存」に入る。管理画面の「eラーニングの進み」は `aqAdminEl`。元の長い動画とボイス14本は竹田さんの管理画面の「教材」だけに残している

TALK EDGE の採点（2027-01-02から sv:2）：裏側は `coScore2`（7つのテーマと総合点）と `coHear2`（文字起こしと声の印象）。ふつうの答えが60点前後。前の基準の記録は平均に混ぜない。
