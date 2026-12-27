# ResumeLens

[直接自查](https://resumelens.xstephenmoody1982x.chatgpt.site/) · [下载单文件版](https://github.com/MiraPhase/ResumeLens/releases/latest/download/ResumeLens.html)

隔夜打开一条很长的 Codex 对话，发了一句话，输入里有多少来自缓存？

ResumeLens 对照同一会话里相邻两次请求的输入和缓存记录，把未缓存输入突增的请求按规模排序。浏览器直接读本机文件，不需要 API Key。没有日志也可以点「查看示例」体验。

![ResumeLens 首页，示例数据](preview.png)

## 在自己电脑上试

1. 打开网页版，或下载 `ResumeLens.html`，断网后用桌面 Chrome / Edge 打开。
2. 点「免费自查」。在文件选择框里进入 Windows 的 `%USERPROFILE%\.codex\sessions` 或 macOS、Linux 的 `~/.codex/sessions`。自定义了 `CODEX_HOME` 时，请从相应目录下的 `sessions` 进入。
3. 按会话开始日期找到一条长对话的 `rollout-*.jsonl`。看停顿前后的命中率，核对是否切换模型、压缩上下文或有后台任务。

免费版一次分析一个未压缩日志。不要把原始日志、完整截图或账号凭据贴到公开 Issue。Pro 版的批量检查、项目筛选和 CSV 导出见[版本比较](https://resumelens.xstephenmoody1982x.chatgpt.site/#compare)。

## 如何理解数字

未缓存输入等于 `input_tokens - cached_input_tokens`。近 30 天的两条不同用量记录间隔至少 60 秒，前一次输入至少 50,000 且缓存占比至少 80%，才纳入对照。仅当后一次命中率低于 10% 且未缓存输入至少 50,000 时标记。样例为模拟数据。

间隔可能是工具执行或其他后台活动。2 小时是对照分组的选择，不代表服务端缓存期限。日志无法用来推断实际扣费，也不能预测下一次请求的缓存命中率。工具不修改 Codex，不发送预热请求。

## Privacy

Single-file Codex cache inspection. Open the HTML locally and choose one uncompressed rollout JSONL. Computation runs in your browser. The file contains embedded font subsets and their SIL OFL notices. No analytics, external scripts or sign-in required. The tool is independent of OpenAI.
