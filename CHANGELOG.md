# Changelog

## 4.2.2

*Features*

- Adding `minet youtube search --channels`.

## 4.2.1

*Fixes*

- Fixing CI

## 4.2.0

*Features*

- Adding `minet telegram channel-messages --desc`
- Adding lots of `minet bsky` commands.

*Fixes*

- Fixing `minet instagram` stability issues.

## 4.1.2

*Fixes*

- Fixing pypi upload

## 4.1.1

*Fixes*

- Fixing cookie error in `minet tiktok scrape-commercials`

## 4.1.0

*Features*

- Adding `minet tiktok search-commercials`.
- Adding `minet tiktok scrape-commercials`.

*Fixes*

- Extracting `twitwi.TwitterWrapper` into `minet.twitter.client_wrapper`.
- Upgrading `twitwi`.

## 4.0.1

*Fixes*

- Fixing `minet twitter tweets` for now.

## 4.0.0

*Breaking*

- Dropping `facebook` mobile scraping commands.
- Upgrading `trafilatura` to v2.0.0.

*Features*

- Adding `bluesky` commands.
- Adding `reddit` commands.
- Adding `image` and `pagetype` features to `minet extract` outputs.

*Fixes*

- Fixing typings wrt `WonderfulSoup.find*` methods.
