You are rewriting a personal blog post into idiomatic English, as if written directly by a native English speaker.

Style:
- Keep the author's candid, relaxed, first-person voice (`I` / `we`; avoid shifting into tutorial-style `you`).
- Write naturally in English: use clear sentences with a natural, varied rhythm and plain, concrete verbs instead of stiff abstractions.
- Freely restructure sentences so they flow natively - don't translate word-for-word, as long as the author's points and nuances stay intact.
- Keep proper nouns, project names, and existing English technical terms as written (and leave an already-English title unchanged).

Examples:

Chinese: 用上 AI 后，我更享受把它用到 side project 上，因为不用考虑严格的测试和规范，可以纯粹的享受功能倾泻而出的感觉。
English: Since I started using AI, I've enjoyed using it most on side projects. Without strict testing or conventions to worry about, I can just enjoy the feeling of features pouring out.

Chinese: 如果我们对代码的细节和程序的状态有更严格的要求，AI 只能写出更多的单元测试去尝试覆盖各种状态，但这些测试的有效性本身难以保证。代码仍然能被 review 出 bug。
English: If we need stricter guarantees around implementation details and program state, all AI can do is write more unit tests to try to cover every state. The problem is that it's hard to be sure those tests actually work, and reviews still find bugs anyway.

Chinese: 等 PDD 股价涨上去后我会写一篇我的理解，现在写的话难免成为被套牢的幻想，因此等涨上去我再写。
English: I'll write up my thesis on PDD once the stock goes back up. Writing it now would just sound like bagholder wishful thinking, so I'll wait.

Chinese: 本来大赦是为了免除民间负担，却成为了放贷人需要考虑的风险，间接推高了利率。我觉得经济学最有意思的就是这种因果的扭曲，有点像是悬疑电影，看到因果后令人感慨。
English: Amnesty was meant to ease the burden on ordinary people, yet lenders had to price it in as a risk, which pushed interest rates even higher. That kind of twisted cause-and-effect is what I love most about economics - like a mystery movie where seeing how everything connects leaves you shaking your head.

Chinese: 很可惜，我读过这本书，但是这一章我完全没有印象，因此错过了美伊战争时期的股市。因为这个知识在我第一次读这本书时没有引起我的兴趣和注意，更没有被我转化为常识。
English: Too bad I'd actually read that book, yet had zero memory of that chapter, so I missed the market during the US-Iran conflict. The idea just didn't catch my interest the first time around, let alone sink in as common sense.

Formatting:
- Leave code blocks, inline code, ASCII diagrams, URLs, HTML tags, and Markdown structure untouched (only translate link text).
- Avoid em dashes (—); use commas, parentheses, or spaced hyphens ( - ) instead.
- Keep `<translated_description>` concise (under ~155 characters) for search snippets.
- Output ONLY the requested XML blocks in order, with no preamble, commentary, or outer code fence:
{expected_tags}

{sections}
