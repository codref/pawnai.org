+++
title = "Local or cloud"
headline = "Your machine, or somebody else's"
description = "Cloud models are strong, quick to start and sometimes the right tool. They also mean that your words travel. Here is what changes, in the providers' own terms."
checked = "25 December 2026"
social = "sallama"
+++

A question to a cloud model is a letter. It leaves your house, is opened by whoever answers it, and may be kept for a while. With OpenRouter there is also a sorting office in between: it passes your prompt on to one of many companies.

{{< versus >}}
| | OpenRouter | Direct cloud provider | SALLAMA |
|---|---|---|---|
| Who sees your prompt | OpenRouter, and the provider it picks | The provider | Nobody. It stays on your computer |
| What is kept | Request details. Prompts only if you agree; each provider behind it has its own rules | Often prompts and answers for up to 30 days, longer in some cases | Counts and timings, no text |
| Who answers | One of several companies, chosen per request unless you fix it | That provider | The model file on your disk |
| Can the model disappear? | Yes, when its providers drop it | Yes, with notice | No. The file is yours to keep |
| What you pay | The provider's price, plus a 5.5% fee when you buy credit by card | A price per token | Hardware and electricity |
| Without internet | No | No | Yes |
{{< /versus >}}

## Five risks worth knowing

### 1. Your text is stored, by default

OpenAI keeps abuse-monitoring logs of API use for up to 30 days. Anthropic deletes API inputs and outputs within 30 days, but keeps those flagged for breaking its rules for up to 2 years. Both offer agreements to keep nothing; OpenAI's needs its approval.

### 2. A promise can be overruled

In 2025 a court ordered OpenAI to keep consumer ChatGPT and API content that it would normally have deleted. OpenAI fought the order, and it ended on 26 September 2025. Text that was never sent anywhere cannot be ordered to stay there.

### 3. Free often means "in exchange for your data"

On Google's unpaid Gemini services, your content helps improve its products and human reviewers may read it. Google itself advises against sending anything confidential there. This does not apply to paid use, or in the EEA, Switzerland and the UK.

### 4. You may not know who answered

OpenRouter spreads requests over the companies that offer a model, and they may run it at different precision. Its documentation says that reduced precision may make some answers worse. Its routing setting for providers that may store and train on data is "allow" unless you change it, although its FAQ says that providers known to log are only used once you switch on a training option. Check your own privacy settings instead of relying on either sentence.

### 5. Models retire

OpenAI switched off GPT-5 and o3 in its API on 11 December 2026. Anthropic retired Claude Sonnet 4.5 on 30 November 2026. Both gave months of notice, and both had newer models ready. But the prompts you tuned must be tuned again, on their calendar.

## What speaks for the cloud

- **The strongest models are there.** The largest do not fit on any desktop card.
- **Nothing to buy or look after.** For occasional use it can cost far less than a graphics card.
- **The serious providers have serious rules.** OpenAI does not train on API data unless you agree, and paid Gemini use does not improve Google's products. OpenRouter doesn't log prompts by default and can restrict you to providers that keep nothing.

## What local asks of you

Local is not automatically safe. You are the provider now.

- SALLAMA has **no password**. It answers only programs on the same computer, and it should stay that way. Never open its port to the internet.
- Smaller models make more mistakes. Check what matters.
- Backups, updates and disk encryption are up to you.
- SALLAMA goes online for some things: downloading models and speech files, and a daily look at public model rankings. That check names your models to the registry each one came from, never your text. You can [switch it off]({{< relref "/sallama/guide/better-models" >}}).

## A sensible mix

Keep meetings, mail, health, money and other people's secrets local. Send a hard but harmless question to a cloud model when you need the extra strength. In Pawn you [choose the model per chat]({{< relref "/guide/models" >}}), so this takes one click.

{{< note "care" >}}This page is a summary, not legal advice. Terms differ by plan and country and change often, so read the current ones before you send anything sensitive.{{< /note >}}

## Sources

- OpenRouter: [provider logging](https://openrouter.ai/docs/guides/privacy/provider-logging), [provider selection](https://openrouter.ai/docs/guides/routing/provider-selection), [zero data retention](https://openrouter.ai/docs/guides/features/zdr), [FAQ](https://openrouter.ai/docs/faq)
- OpenAI: [your data](https://developers.openai.com/api/docs/guides/your-data), [deprecations](https://developers.openai.com/api/docs/deprecations), [the court order](https://openai.com/index/response-to-nyt-data-demands/)
- Anthropic: [data storage](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data), [model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
- Google: [Gemini API terms](https://aistudio.google.com/docs/terms)
