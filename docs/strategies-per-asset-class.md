# Trading Strategies by Asset Class (v254 Enhanced)

Strategies consume normalized snapshots including multi-horizon indicators (EMA, Supertrend, ADX, Ichimoku, CCI, Williams %R, MFI, CMF, Aroon, RSI divergence proxy, volume profile proxy), momentum (RSI, StochRSI, MACD), volume (OBV, Force Index, VWAP, BB), anomaly, and regime flags. They produce structured signals with adaptive confluence and volatility-aware size scaling.

## Bitcoin (BTC)

Conservative multi-horizon trend with high ADX/Ichimoku/CCI/Williams%R/MFI/CMF/Aroon/RSI-divergence preference, wider ATR-based risk, and adaptive size reduction in non-trending regimes.

## Ethereum (ETH)

Trend + funding rate + ETH/BTC relative strength, with CMF/Aroon/RSI-div confirmation.

## Major Altcoins

Momentum ranking with liquidity, volume, relative strength, CMF, and volume profile filters.

## Mid/Small Caps

High-volatility breakouts with strict liquidity and higher anomaly sensitivity.

## Stablecoins

Peg deviation and yield monitoring (informational).

## DeFi Tokens

Technical confluence + TVL/on-chain proxies; smaller size due to smart-contract risk, with CMF/RSI-div confirmation.

All signals must pass the deterministic RiskGate before any paper action.
