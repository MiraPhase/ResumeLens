# ResumeLens

[购买 Pro 1.1 离线版 · ¥9.90](https://zhuankuai.com/o/bread/uCjnVU8Ny)　一次买断，付款后在订单内下载 ZIP。解压后用电脑浏览器打开 Pro.html。只查一个会话可用下方免费版。

[直接自查](https://resumelens.xstephenmoody1982x.chatgpt.site/) · [试用模拟数据](https://resumelens.xstephenmoody1982x.chatgpt.site/#demo) · [下载单文件版](https://github.com/MiraPhase/ResumeLens/releases/latest/download/ResumeLens.html)

隔夜打开一条很长的 Codex 对话，发了一句话，输入里有多少来自缓存？

ResumeLens 对照同一会话里相邻两次请求的输入和缓存记录，把未缓存输入突增的请求按规模排序。浏览器直接读本机文件，不需要 API Key。没有日志也可以点「查看示例」体验。

![ResumeLens 首页，示例数据](preview.png)

## 在自己电脑上试

1. 打开网页版，或下载 `ResumeLens.html`，断网后用桌面 Chrome / Edge 打开。
2. 点「免费自查」。在文件选择框里进入 Windows 的 `%USERPROFILE%\.codex\sessions` 或 macOS、Linux 的 `~/.codex/sessions`。自定义了 `CODEX_HOME` 时，请从相应目录下的 `sessions` 进入。
3. 按会话开始日期找到一条长对话的 `rollout-*.jsonl`。看停顿前后的命中率，核对是否切换模型、压缩上下文或有后台任务。

免费版一次分析一个未压缩日志。不要把原始日志、完整截图或账号凭据贴到公开 Issue。Pro 版的批量检查、项目筛选和 CSV 导出见[版本比较](https://resumelens.xstephenmoody1982x.chatgpt.site/#compare)。

## Codex CLI

Open [ResumeLens.html](https://github.com/MiraPhase/ResumeLens/releases/latest/download/ResumeLens.html) in desktop Chrome or Edge. The UI is in Simplified Chinese. Choose **免费自查** and select one uncompressed `rollout-*.jsonl` under `~/.codex/sessions/YYYY/MM/DD/` or `$CODEX_HOME/sessions/`. Dates follow the start of the session. On Windows the default folder is `%USERPROFILE%\.codex\sessions`.

To reproduce a cache drop without using private data, run `python example.py` in a writable copy of this repository. It creates a synthetic file called `rollout-resumelens-demo.jsonl` alongside the script and refuses to overwrite a file. Select it in the free tool. Expect **3** unique responses and **1** flagged interval. The previous request was 99.6% cached. After 8 h 50 min the share fell to 2.6%, leaving 253,400 − 6,520 = **246,880** uncached input tokens. The duplicated response and a counter snapshot do not increase the count.

The free single-session tool works offline, has no signup and is free to use for personal analysis. Source is visible in the HTML. There is no open-source license grant for the app. Pro is a separate, optional one-time purchase at CNY 9.90 for multi-session scans, project filtering, CSV and handoff templates. No payment is needed for the example or single-file results.

## 如何理解数字

未缓存输入等于 `input_tokens - cached_input_tokens`。近 30 天的两条不同用量记录间隔至少 60 秒，前一次输入至少 50,000 且缓存占比至少 80%，才纳入对照。仅当后一次命中率低于 10% 且未缓存输入至少 50,000 时标记。样例为模拟数据。

同一会话优先读取 `token_usage_record.payload.usage`，按响应 ID 去重。没有有效逐次记录时使用 `event_msg.token_count`，剔除相同累计输入快照。新旧混合文件可能遗漏更新之前的部分。前后都有模型名且不同时标记“已切换模型”。

间隔可能是工具执行或其他后台活动。2 小时是对照分组的选择，不代表服务端缓存期限。日志无法用来推断实际扣费，也不能预测下一次请求的缓存命中率。工具不修改 Codex，不发送预热请求。

可在本仓库 Watch → Custom 中勾选 Releases 接收版本通知。请勿把日志上传到 GitHub。

## Privacy

Single-file Codex cache inspection. Open the HTML locally and choose one uncompressed rollout JSONL. Computation runs in your browser. The file contains embedded font subsets and their SIL OFL notices. No analytics, external scripts or sign-in required. The tool is independent of OpenAI.
