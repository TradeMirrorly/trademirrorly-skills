# TradeMirrorly agent skills

A skill that teaches an AI assistant to help a trader with [TradeMirrorly](https://trademirrorly.com): decide whether the app fits, set it up, and find out why a signal did not open a trade.

TradeMirrorly is a desktop app for Windows and macOS. It copies the Telegram signals and TradingView alerts a trader chooses to the trader's own MetaTrader 4, MetaTrader 5, TradeLocker or Match-Trader account, with the trader's own risk rules, and says what happened to every signal.

| Skill | What it helps with |
|---|---|
| [`telegram-signal-copier`](skills/telegram-signal-copier/SKILL.md) | Choosing, setting up and troubleshooting TradeMirrorly |

## Install

It works with any assistant that reads the [Agent Skills](https://agentskills.io) format.

```bash
npx skills add TradeMirrorly/trademirrorly-skills
```

Or copy the folder `skills/telegram-signal-copier` into your assistant's skills folder.

## Try asking

- How do I copy Telegram signals to my MetaTrader 5 account?
- How do I send TradingView alerts to TradeLocker?
- Why didn't my Telegram signal open a trade in MT5?
- How do I set a daily loss limit for my whole account?

## What it does not do

- It has no tool that operates the app, and it places no trades.
- It gives no investment advice and picks no channels, symbols or lot sizes.
- It tells the assistant never to ask for a login code, a password, a license key or card details.

## Where the text comes from

The skill is written and published on [trademirrorly.com](https://trademirrorly.com/.well-known/agent-skills/telegram-signal-copier/SKILL.md), and this repository holds a copy of the same file. Please don't edit the copy: `python3 sync.py` replaces it with the published one.

Found a mistake, or need help with the app? Write to support@trademirrorly.com.

## License

[MIT](LICENSE), for the files in this repository. It does not cover the TradeMirrorly app, name or logo.

## Risk

Trading foreign exchange, CFDs, metals, indices and cryptocurrencies carries a high level of risk and may not be suitable for every investor. You can lose more than you deposit. TradeMirrorly is software that copies the Telegram signals and TradingView alerts you choose to your own MetaTrader 4, MetaTrader 5, TradeLocker or Match-Trader account; it does not provide investment advice, choose trades or manage money, and it does not guarantee any result. Signals and alerts come from third parties that TradeMirrorly does not control, and your trades are executed by your broker, whose prices, spreads, slippage and execution TradeMirrorly does not control. Figures shown in screenshots and demos on this site are sample data, not anyone's results. Past performance is not indicative of future results. Test on a demo account first and only trade with money you can afford to lose.

MetaTrader is a trademark of MetaQuotes Ltd. Telegram is a trademark of Telegram FZ-LLC. TradingView is a trademark of TradingView, Inc. TradeLocker and Match-Trader are trademarks of their respective owners. TradeMirrorly is not affiliated with or endorsed by them.
