# 彼女の不動産相談室

宅地建物取引士・横山の個人ブログ。Netlify が `public/` をそのまま公開する（ビルドなし）。

## 記事を追加する手順（Claude向け）
1. 横山さんの話をもとに記事を書き、横山さんのOKをもらう（OKの前に公開しない）。
2. `post.json` を作り、`python3 tools/add_post.py post.json` を実行（記事ページ・ブログ一覧・トップの新着3件が更新される）。
3. 画像は `public/images/` に置き、`eyecatch` に `/images/ファイル名` を書く。
4. commit して main に push すると Netlify が自動で公開する。

## 守ること
- フッターの運営者情報と「売買・媒介は株式会社YOLO ESTATEを通じて行う」の文は消さない。
- お客様が特定できる情報（名前・詳しい住所・事情）は書かない。
- お問い合わせは Netlify Forms（form name="contact"）。通知先は kanojo.fudousan@gmail.com（Netlifyの管理画面で設定）。
- 色：メイン #C2405A／見出し #99445B／背景 #FFF8F3／淡いピンク #FFE9DD。見出し Shippori Mincho、本文 Zen Maru Gothic。

## フォームの状態
- 2026-12-14：Netlify の Form detection をオンにした。フォーム名は contact。
