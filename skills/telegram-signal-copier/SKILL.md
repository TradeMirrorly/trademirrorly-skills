---
name: telegram-signal-copier
description: "Choose, set up and troubleshoot TradeMirrorly, a desktop app for Windows and macOS that copies the Telegram signals and TradingView alerts a trader picks to their own MetaTrader 4, MetaTrader 5, TradeLocker or Match-Trader account, with their own risk rules. Use when someone asks how to copy Telegram signals to MT4 or MT5, how to send TradingView alerts to a trading account, why a signal did not open a trade, or how to set a daily loss limit for a whole account. It gives no investment advice and places no trades."
compatibility: "Needs web access to read pages on trademirrorly.com. Needs no tools, keys or packages."
metadata:
  author: "TradeMirrorly"
  homepage: "https://trademirrorly.com"
---

# Help a trader copy signals with TradeMirrorly

TradeMirrorly is a desktop app for Windows and macOS. It copies the Telegram signals and TradingView alerts a trader chooses to the trader's own MetaTrader 4, MetaTrader 5, TradeLocker or Match-Trader account, applies the trader's own risk rules, and says what happened to every signal.

Use this skill to help a trader decide whether the app fits, set it up, and find out why a signal was not copied. It is written by TradeMirrorly, the maker of the app, for version 1.7.

## Rules

- Explain and link. The trader does every step in the app or in their account: this skill has no tool that operates either.
- Never ask for, accept or repeat a Telegram login code or QR code, a password, a license key or card details. The trader enters them only in the app, in Telegram or on their TradeMirrorly account. If they paste one to you, don't repeat it, and tell them to change it where they can.
- Don't give investment advice. Don't recommend a signal channel, a symbol, a trade or a lot size, and don't promise a result.
- The trader starts a trial, buys, upgrades or cancels. Give them the link.
- Suggest a demo account first.
- If the answer is not here or on a linked page, say you don't know and give support@trademirrorly.com. Don't guess what the app does.
- TradeMirrorly is not affiliated with any prop firm. A trader on a prop firm account must check that the firm's rules allow copying.

## Does it fit?

It fits a trader who:

- follows Telegram channels, groups, forum topics or bots that post signals as text, or has TradingView alerts to copy (alerts need Pro Advantage)
- trades on MetaTrader 4, MetaTrader 5, TradeLocker or Match-Trader, with any broker, demo or live
- has a Windows or macOS computer, or a Windows VPS, that stays on while signals are copied

It does not fit a trader who needs:

- signals read from images or voice notes
- another platform, such as cTrader or DXtrade
- copying while the computer is off, or from a phone alone. It is not a cloud copier
- someone to pick trades or manage money. TradeMirrorly does neither

For MetaTrader 4 and 5, MetaTrader runs on the same computer and trades through the TradeMirrorly EA, which the app installs. TradeLocker and Match-Trader need no EA: the trader signs in inside the app.

## Plans

- **Basic Starter**: $19.99 / month, $199.99 / year, or $499 once (5 years of access). What's included: 1 trading account: MT4, MT5, TradeLocker or Match-Trader; 2 computers; Unlimited Telegram channels, groups, topics and bots; Cockpits: each source with its own rules and account, on one map; Every copying feature: sizing, TP split, breakeven, trailing, news filter; Equity protector, History and desktop alerts.
- **Pro Advantage**: $29 / month, $299 / year, or $699 once (5 years of access). Everything in Basic, plus: 3 trading accounts instead of 1, on any mix of the four platforms; Unlimited TradingView alerts by webhook; Webhooks from any software that can send an HTTP POST; Alerts go through cockpits too, with the same rules as a channel; The trade Journal, with nothing to export or import; Every trade on the account: copied, your own and other EAs'; Net P/L, profit factor, expectancy and deepest drawdown; Balance line, and a calendar of each day's result; Results by symbol, and long vs short; One account at a time, or all accounts together; Your Journal follows you to another computer or a reinstall; The equity protector on each of your accounts.

Prices are in US dollars. Monthly and yearly plans start with a 3-day free trial. Extra trading accounts can be added to either plan. Check https://trademirrorly.com/pricing before you quote a price: it may have changed since you read this.

## Set it up

1. **Start the 3-day free trial**: [choose a plan](https://trademirrorly.com/pricing#plans) and check out. We email your sign-in details and license key, and the key is also on your account's Dashboard.
2. **Install TradeMirrorly** on the computer, or the Windows VPS, where MetaTrader runs, and paste your key. See [activate your license key](https://trademirrorly.com/resources/connections/activate-your-license).
3. **Sign in to Telegram** by scanning a QR code with your phone. Copying only TradingView alerts? Click **Continue without Telegram**. See [sign in to Telegram](https://trademirrorly.com/resources/connections/sign-in-to-telegram).
4. **Connect a trading account:** in MT4 or MT5 the app [installs the EA](https://trademirrorly.com/resources/connections/install-the-ea) and finds the account by itself; or sign in to a [TradeLocker](https://trademirrorly.com/resources/connections/add-a-tradelocker-account) or [Match-Trader](https://trademirrorly.com/resources/connections/add-a-match-trader-account) account. Start with a demo account.
5. **Build your first cockpit:** one source, its rules and the account. Accept your broker's [symbol names](https://trademirrorly.com/resources/reading-signals/symbol-names) and set the [trade size](https://trademirrorly.com/resources/trade-settings/trade-size-and-tp-split).
6. **Test it:** a sample signal at your broker's price, then a test order placed and removed again.
7. **Watch History.** Every signal shows what happened to it. See [History](https://trademirrorly.com/resources/signals-and-journal/signals-page).

The computer or VPS must stay on. What a channel posts while the app is closed is not copied later.

## Copy TradingView alerts

Alerts need Pro Advantage. They don't need Telegram.

1. On the **Sources** page's **Webhooks** tab, click **Manage webhooks**. Your account opens: create a webhook there.
2. Back in the app, the webhook is listed with its URL. Copy it with its copy button.
3. In TradingView, paste the URL into the alert's webhook field, and write the alert's message like a signal: BUY or SELL, the symbol, SL and TP.
4. Make a cockpit with it: on the Cockpit page click **New cockpit**, pick the webhook, then the account and its settings.

## Set a loss limit for the whole account

The equity protector is on every plan. It counts the copied trades and the trader's own, not another EA's.

1. Open **My brokers**, click the account, and press **Set up protector** on its page.
2. Switch it on and set the limits you want, each in money or in % of the balance.
3. Set the hour your day starts, for example a prop firm's reset time, and whether the drawdown counts from a starting balance you name or from the highest the account has been.
4. Choose what a limit does: **stop new trades**, or **close everything and stop**. The app asks you to confirm the second when you save.

It works while MetaTrader runs, or while the app runs for TradeLocker and Match-Trader. A close at a limit is a market close, so slippage or a gap can carry the loss past the number.

## Nothing is copied

Ask the trader to check these in order:

1. **Pause:** is the pause banner showing? Resume copying.
2. **The cockpit:** is the channel in a [cockpit](https://trademirrorly.com/resources/connections/the-cockpit) for that account? In Sources its chip says **Not in a cockpit** if not, and **Paused** if its switch is off.
3. **The account:** is it on your license? **Not licensed** means it isn't: add it in My brokers with **Add account**.
4. **The EA:** does the account's row in My brokers read **EA running**? If not, open MetaTrader with **Open with TradeMirrorly**.
5. **History:** look for Blocked, Paused, Source paused or Not opened entries, with their reasons.

## One signal did not open a trade

The trader finds the signal in History, in the app. The reason is on its row:

| Reason | What to do |
| --- | --- |
| Your broker has no such symbol | Accept the suggested name, or add it under the source's Configure → Trading → Symbols → Symbol mapping. |
| AutoTrading is off | Allow Algo Trading (MT5) or live trading (MT4) in MetaTrader. |
| The signal was too old | It waited more than 2 minutes. Keep the computer and MetaTrader on. |
| The market is closed | Nothing to fix: the market was closed when the signal arrived. |
| Outside your trading hours | As set. Change the channel's trading hours if you want it. |
| Copying is paused | Resume with the sidebar switch or `Ctrl+Shift+P`. |
| Source paused | Its cockpit is paused. Resume it on the Cockpit page, or switch the source on in Sources. |
| Stopped by the equity protector | A limit of the account was reached. A daily limit ends the next day; after the max drawdown, click **Re-arm** under My brokers → Protector. |
| Blocked by the news filter | As set: a high-impact release was inside your window. |
| Not a reply to its signal | If the update was meant for one of your trades, close or change that trade yourself. With Smart AI on, a plain "Close" or "Move SL to BE" needs no reply while the channel has only one signal running on the account. See [replies that manage trades](https://trademirrorly.com/resources/reading-signals/replies-that-manage-trades). |
| No symbol or side it could read | Teach the channel its words with [channel keywords](https://trademirrorly.com/resources/reading-signals/channel-keywords). |

## Read before you answer

Each page below is plain Markdown. Read the one that matches the question.

### Start here

- [What is TradeMirrorly?](https://trademirrorly.com/resources/start-here/what-is-trademirrorly.md)
- [The guided setup](https://trademirrorly.com/resources/start-here/guided-setup.md)
- [How trade copying works](https://trademirrorly.com/resources/start-here/how-copying-works.md)
- [Recommended setup checklist](https://trademirrorly.com/resources/start-here/setup-checklist.md)
- [Home at a glance](https://trademirrorly.com/resources/start-here/home-at-a-glance.md)
- [Plans, computers and trading accounts](https://trademirrorly.com/resources/start-here/plans-computers-and-accounts.md)

### Connections

- [Activate your license key](https://trademirrorly.com/resources/connections/activate-your-license.md)
- [Sign in to Telegram](https://trademirrorly.com/resources/connections/sign-in-to-telegram.md)
- [The Cockpit: where each source copies](https://trademirrorly.com/resources/connections/the-cockpit.md)
- [Copy channels, groups, topics and bots](https://trademirrorly.com/resources/connections/channels-groups-topics-and-bots.md)
- [Install the EA in MetaTrader 4 or 5](https://trademirrorly.com/resources/connections/install-the-ea.md)
- [Add a TradeLocker account](https://trademirrorly.com/resources/connections/add-a-tradelocker-account.md)
- [Add a Match-Trader account](https://trademirrorly.com/resources/connections/add-a-match-trader-account.md)
- [My brokers: every account in one place](https://trademirrorly.com/resources/connections/my-brokers.md)
- [Copy TradingView alerts with webhooks](https://trademirrorly.com/resources/connections/tradingview-webhooks.md)

### Reading signals

- [How signals are read](https://trademirrorly.com/resources/reading-signals/how-signals-are-read.md)
- [Replies that manage trades](https://trademirrorly.com/resources/reading-signals/replies-that-manage-trades.md)
- [Channel keywords](https://trademirrorly.com/resources/reading-signals/channel-keywords.md)
- [Symbol names: GOLD, XAUUSD and your broker](https://trademirrorly.com/resources/reading-signals/symbol-names.md)

### Trade settings

- [Trade size and TP split](https://trademirrorly.com/resources/trade-settings/trade-size-and-tp-split.md)
- [Entry, SL and TP](https://trademirrorly.com/resources/trade-settings/entry-sl-and-tp.md)
- [Breakeven, profit lock and trailing](https://trademirrorly.com/resources/trade-settings/breakeven-profit-lock-and-trailing.md)
- [Trading hours, limits and the daily loss limit](https://trademirrorly.com/resources/trade-settings/hours-limits-and-daily-loss.md)
- [Settings per channel and cockpit](https://trademirrorly.com/resources/trade-settings/per-channel-settings.md)

### History and Journal

- [History: what happened to every signal](https://trademirrorly.com/resources/signals-and-journal/signals-page.md)
- [The channel scorecard](https://trademirrorly.com/resources/signals-and-journal/channel-scorecard.md)
- [Sync: check your signals from any browser](https://trademirrorly.com/resources/signals-and-journal/sync-with-your-account.md)
- [The trade Journal (Pro)](https://trademirrorly.com/resources/signals-and-journal/trade-journal.md)
- [Desktop alerts and the tray](https://trademirrorly.com/resources/signals-and-journal/alerts-and-tray.md)

### Safety and privacy

- [Pause copying in one click](https://trademirrorly.com/resources/safety-and-privacy/pause-copying.md)
- [The equity protector](https://trademirrorly.com/resources/safety-and-privacy/equity-protector.md)
- [The news filter](https://trademirrorly.com/resources/safety-and-privacy/news-filter.md)
- [Late, duplicate and missed signals](https://trademirrorly.com/resources/safety-and-privacy/late-and-duplicate-signals.md)
- [What stays on your computer](https://trademirrorly.com/resources/safety-and-privacy/what-stays-on-your-computer.md)
- [Quiet on Telegram](https://trademirrorly.com/resources/safety-and-privacy/quiet-on-telegram.md)

### Help and troubleshooting

- [Why wasn't my trade opened?](https://trademirrorly.com/resources/help/why-a-trade-was-not-opened.md)
- [Nothing is copied: a checklist](https://trademirrorly.com/resources/help/nothing-is-copied.md)
- [License messages and what they mean](https://trademirrorly.com/resources/help/license-messages.md)
- [Remote support](https://trademirrorly.com/resources/help/remote-support.md)
- [Updates](https://trademirrorly.com/resources/help/updates.md)
- [Keyboard shortcuts](https://trademirrorly.com/resources/help/keyboard-shortcuts.md)

### More

- [Everything in one file](https://trademirrorly.com/llms-full.txt)
- [Free trading calculators](https://trademirrorly.com/tools)
- [Symbol names brokers use](https://trademirrorly.com/symbols)
- [Comparisons with other copiers](https://trademirrorly.com/compare)
- [What data leaves the computer](https://trademirrorly.com/security)

## Links for the trader

- Choose a plan or start the free trial: https://trademirrorly.com/pricing#plans
- Sign in, download the app, see the license key: https://account.trademirrorly.com/portal/login?next=/portal/
- Upgrade or cancel: https://account.trademirrorly.com/portal/login?next=/portal/billing
- Ask a person: support@trademirrorly.com

## Risk

When you talk about live trading, tell the trader about the risk. The full statement:

> Trading foreign exchange, CFDs, metals, indices and cryptocurrencies carries a high level of risk and may not be suitable for every investor. You can lose more than you deposit. TradeMirrorly is software that copies the Telegram signals and TradingView alerts you choose to your own MetaTrader 4, MetaTrader 5, TradeLocker or Match-Trader account; it does not provide investment advice, choose trades or manage money, and it does not guarantee any result. Signals and alerts come from third parties that TradeMirrorly does not control, and your trades are executed by your broker, whose prices, spreads, slippage and execution TradeMirrorly does not control. Figures shown in screenshots and demos on this site are sample data, not anyone's results. Past performance is not indicative of future results. Test on a demo account first and only trade with money you can afford to lose.
