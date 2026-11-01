# mdo Computer Use

## Current delivery — 2026-11-01

The supported publisher is now `python -m computer_use package`, producing
`computer-use-windows-x86_64.zip`. The ZIP root contains `extension.json`,
`mcp.json`, all six unmodified official Cua files, license, README and provenance.
The logical identity is `mcp:mdo.computer-use`; installation directories use the
platform work XID. Public JSON never contains file bytes. The old JSON/v2
publisher, template-only distribution and import commands have been removed.

Development and current acceptance use `D:\GIT\mdo` as the authoritative host
source, reusing its verified SDK and runtime. The old `app/` source snapshot and
the observations below are historical; they must not be used to rebuild a new
product or to infer compatibility with the current directory store.

Current four native media/lifetime regressions and actual Cua ZIP install,
63-tool discovery, connected identical-update and authorization variant checks
have passed on a newly built mainline Windows 0.8.3 host. New model, relocation,
uninstall and publication acceptance are recorded separately as they complete.
No upstream Cua program or Agent prompt is patched.

See [current operating guide](docs/computer-use.md). The following dated stages
retain their original results and are not the current publishing instructions.

This repository develops Computer Use on the mdo baseline
`fdd32d6b` from <https://gitee.com/xywhsoft/mdo>. Its own remote is
<https://gitee.com/xywhsoft/mdo-computer-use>.

The implementation uses an unmodified Cua Driver over mdo's existing stdio MCP
transport with protocol `2026-07-28`. Windows is the first validated platform;
Linux and macOS will use platform-specific launch profiles. No additional Agent
prompt, Skill, recovery policy, or Cua compatibility patch is installed.

## Delivery status — 2026-10-27

Directory distribution now ships the official driver together with its MCP
configuration. The native authoring API copied and compressed all six files
into a 45,821,254-byte package (43.70 MiB), with 98,317,262 original bytes.
The package uses version 0.2.0 and requires mdo build 70000057 or newer.
Its installed layout is `mdo-home/mcp/cua-driver/mcp.json` beside the driver.

Native acceptance passed initial installation, personal aliases, project
connections, update while all three instances were connected, Home relocation,
and uninstall. Every connected case discovered 63 tools. All official file
hashes were preserved. The same cases passed on the reused GUI runtime; no
SDK/application copy or new model request was needed. See
[`windows-directory-2026-10-27.json`](tests/acceptance/computer-use/windows-directory-2026-10-27.json).

The client and platform validators, creator preview and reviewed-file download
support the new packages. Platform source commits are `c5fc0f60` and `031efd4b`;
online deployment and marketplace submission have not been performed.
The following model and per-tool acceptance records are earlier integration
results, not a new model stability claim for this packaging change.

The Windows integration and remaining acceptance are complete. The existing
account model completed both full desktop and browser tasks on the default
Responses route, checked against independent oracles and retained tool images.
All 63 official tools have functional acceptance, with 75 explicit cases,
including real H.264 recording, trajectory replay, signed perception/OCR,
clipboard restoration, browser file upload/download and page dialogs. Both
template variants pass native lifecycle checks. Runtime data including the one
SDK export, optional dependencies, caches and Home is about 1.73 GiB.

Cua remains byte-identical to 0.38.0; no extra Agent prompt, Skill or retry
policy was added. Known Cua and model limitations remain documented. Linux and
macOS retain platform extension points and are not device-validated targets.
Single successful model trials do not establish reliability or performance.

Start with the [Chinese operating guide](docs/computer-use.md). The sanitized
[current acceptance record](tests/acceptance/computer-use/windows-2026-10-27.json)
and [earlier observations](tests/acceptance/computer-use/windows-2026-10-26.json)
retain successes, failures and tested limits without account credentials.

## Milestones and historical observations

1. Deploy and smoke-test mdo directly in this checkout, reusing a local executable.
2. Pin the official Cua artifact; supply an installable MCP service template and
   configure a device-local connection without embedding machine paths in it.
3. Validate actual mdo MCP discovery, tool loading, desktop actions and images.
4. Validate the ordinary Agent/model loop, lifecycle and user installation flow.
5. Record known upstream limitations and supported platform scope.

Each completed milestone is committed separately. Runtime files are ignored;
the source checkout and one runtime Home are reused for all stages.

### Stage 1 — environment deployed

Validated on Windows 10 on 2026-10-26: `deploy` reused the existing 6,312,853-byte
mdo executable, and `smoke` started the real application in this checkout,
observed bootstrap `ready`, and stopped its owned process. Its SHA-256 is
`188febb4ad13dc0972ad056d8bb612eaa9c96ee864128c1de3053a18d33d8b4d`.
No SDK checkout, Android toolchain, or duplicate validation application was
created. This stage does not yet configure Cua or a model.

### Stage 2 — official driver and MCP template

The pinned ZIP and all six extracted files have been SHA-256 verified. The
complete official driver is installed once under
`.build/computer-use/cua/0.38.0/`. A second install verifies/reuses it. The
project-local MCP definition starts disabled and mdo's real native parser
accepts it without connecting. The generated service package passes mdo's
`plan_import` API and reports that device configuration is required.

```powershell
python -m computer_use driver --archive PATH_TO_OFFICIAL_ZIP
python -m computer_use configure
python -m computer_use package
python -m unittest discover -s tests -p test_computer_use.py
```

Omit `--archive` to download exactly the pinned official release. The package
output is `.build/computer-use/computer-use.mdo-extension.json`; its contents
contain only a public MCP template. It does not contain the local driver path,
driver binaries, credentials or Agent instructions. Enable the device connection
explicitly with `python -m computer_use configure --enable --replace` while mdo
is stopped, then launch it. On Windows the binary files remain byte-identical
to the official archive. Other platforms are not advertised as validated yet;
their future templates can use the same MCP contract with native launch modes.

### Stage 3 — actual mdo transport and installation flow

`probe` has passed against the real deployed application and official driver:
protocol `2026-07-28`, 63 discovered tools, two discovery requests, successful
refresh operation, and explicit transport disconnect. No alternate MCP client
or driver shim is involved. There were no remaining Cua processes after exit.

`install-template` imports the package through mdo's normal plan/import API.
`verify-template` has passed native parameter preview, creation of a disabled
template-bound connection, and removal of that test connection. It uses the
same project Home and executable, without changing the active Cua connection.

```powershell
python -m computer_use probe
python -m computer_use install-template
python -m computer_use verify-template
```

The existing mdo account is available in this development Home using its
device-protected saved session. No plaintext token or account data is included
in source control. The available account model currently includes
`ornith-1.5-35b` with image and tool capabilities; actual Agent execution is the
next milestone.

### Stage 4 — source-matched build and native acceptance runner

The first real model run exposed that the initially reused executable reported
0.6.0, while this checkout contains 0.7.0. That run exited abnormally during
tool loading before it changed the test controls. It is not a completed desktop
acceptance result or evidence that Cua caused the exit.

The environment now builds the current checkout with the exact SDK lock. One
streamed SDK source export is reused under `.build/computer-use/sdk`; there are
no dependency worktrees or duplicate test deployments. The standard mdo build
uses its existing locked SDK overlay, with no changes to Cua. Startup now
rejects a deployed version that differs from `app/release.json`.

```powershell
python -m computer_use build --xserver-repository D:\GIT\xserver
python -m computer_use smoke
python -m computer_use acceptance --model ornith-1.5-35b
```

The fresh 0.7.0 application passes readiness, 63-tool Cua discovery and template
lifecycle checks. The project Home limits parallel tools and subagents to one
using the standard settings fields, matching this task's sequential constraint.
The acceptance runner uses the existing account, ordinary default Agent and a
normal user task against `tests/fixtures/computer-use-win32.c`. Its fixture is
compiled once and reused; the app and Home remain in this checkout. A real
model outcome is recorded separately from transport success.

### Stage 5 — deterministic host lifetime regression

The fresh 0.7.0 host also exits during dynamic tool loading, before Cua input.
A model-free, Cua-free native regression now reproduces the underlying lifetime
gap: adding a tool retires a catalog whose entries are still borrowed by the
active execution and executor tool view. It prints
`catalog_retired_while_borrowed owners=1` and exits deliberately before accessing
the freed data. Run it directly in this checkout:

```powershell
python tests/test_computer_use_catalog.py
```

This is a generic mdo host integration defect, separate from the deferred Cua
window/cancellation behavior. The required correction belongs to mdo's catalog
ownership; the official Cua binaries and Agent instructions remain unchanged.

### Stage 6 — retained host catalog ownership

The mdo SDK overlay now retains the active tool catalog for the full execution
callback and retains the executor's borrowed descriptor strings until its tool
view is rebuilt or unbound. The public ABI is unchanged. Both ownership paths
are exercised by the native regression, including release counts after unbind
and Agent destruction. It now reports `catalog_lifetime=PASS`.

The authoritative change is in the existing mdo SDK overlay and `deps.lock`,
not just a local SDK edit. Reverse/clean application of the complete overlay
and dependency tree verification passed. The rebuilt 0.7.0 app again passes
readiness, Cua's 63-tool discovery, template connection lifecycle and the four
package checks. Cua's six official files still match the pinned release.

### Stage 7 — reproduced missing multimodal tool output

An offline native test uses the public `xllmClientBuildRequestJson` API without
network calls or credentials. Plain text and one typed text part survive, while
text plus image, image-only and multiple text parts become empty strings in
Responses function outputs. Run `python tests/test_computer_use_responses.py`;
its initial expected failure captures the exact wire defect. The real model
test remains incomplete until this generic host serialization path is fixed.

### Stage 8 — multimodal Responses outputs retained

The generic Responses serializer now emits typed output arrays for multipart
and image-only tool results, as supported by the official function-calling
format. Both existing string forms remain unchanged. All five native wire
checks pass after rebuilding mdo 0.7.0. Catalog lifetime, readiness and the four
package checks also pass. The overlay applies cleanly to its locked SDK base,
and dependency hashes are updated. Real desktop/model acceptance follows next.

### Stage 9 — real model observation, with an independent visual challenge

The Windows fixture now draws a fresh six-digit code only in its canvas; the
accessible tree does not contain it. On 2026-10-26 the existing account model
`ornith-1.5-35b` correctly read that code from the Cua screenshot in its ordinary
assistant response. This verifies the image reached the real model through
mdo's default Responses route after the serialization fix.

The complete action task **failed** after 184.11 seconds: the model repeatedly
generated an invalid `run_steps` field (`args>`), and mdo stopped it with
`loop_guard` after 22 model calls / 31 tool calls. No fixture controls changed;
the app did not crash. This is not a completed autonomous desktop acceptance.
No model retries, corrective prompts or Cua changes were added. The harness
now recognizes every terminal state, uses the native DELETE cancellation route,
records bounded evidence and always disconnects its transport.

### Stage 10 — deterministic native desktop and browser acceptance

`python -m computer_use transport-check` passes 8 desktop checks and 10 browser
checks. The test-only harness uses this checkout's existing native host and the
same public xwork MCP client used by mdo; it does not reimplement the MCP codec
or add a production control API. All 63 official tool schemas load successfully.
This is deterministic transport/action evidence, separate from model autonomy.

The Win32 oracle confirms Chinese text, one button click, checkbox, Green
selection and one canvas pixel click; both captures return image bytes. The
browser oracle confirms Chinese typing, one click, checkbox, Green selection and
600 px scrolling. Exact tab binding, image capture, stale-ref refusal and ending
the owned browser session also pass. The browser fixture runs only on loopback;
Cua owns its disposable test profile and closes it with the session. No user
profile is copied or changed, and no Cua processes remain after the tests.

Cua may report `effect: refused` inside a successful MCP result. The tests inspect
its structured action result and independent application state; an MCP transport
success alone is not treated as proof that an action happened.

### Stage 11 — browser model outcome and protocol-selectable acceptance

The unchanged default Agent/model browser task ended with `timed_out` at
301.16 seconds, after 30 model calls / 38 tool calls. It opened the local test
page, encountered Cua's ordinary existing-profile authorization boundary, then
created and exactly bound a driver-owned browser. It subsequently tried to
address the browser's URL bar through page tools on `about:blank`; no form
values changed. The owned browser ended on disconnect. The extra local test
tab opened by the model was closed explicitly after checking its exact title,
without closing the user's browser process or other tabs.

`acceptance --scope browser` now records that independent oracle and compact
session evidence. `--protocol` selects mdo's existing per-session protocol for
explicit compatibility comparisons; it does not alter defaults or add retries.
Separate protocol reports preserve earlier outcomes. Autonomous completion with
the current account model is not yet established by either default-route task.

### Stage 12 — protocol comparison and a completed real closed loop

The same model's Anthropic Messages route timed out on its first model request
at 300.19 seconds, before any tool call. Chat Completions made real progress:
the independent oracle confirms Chinese input, one button click and checkbox
selection. That form run timed out at 300.89 seconds (25 model calls / 43 tools)
while resolving the dropdown, so it is still a failed complete-form test.

A separate, ordinary single-click/read-image task **passed** on the default
Responses route in 172.62 seconds (11 model calls / 10 tools). The real account
model found the window, clicked once, re-read it, and reported `Counter: 1`
and the fresh six-digit canvas code in its final answer. The oracle confirms
one click, an image arrived after the click, and only discovery/loading/Cua
tools were used; the model did not read the fixture source or oracle file.

```powershell
python -m computer_use acceptance --scenario click
```

This establishes a real model/action/visual-feedback loop without additional
prompts or retries. It does not make the failed form or browser tasks pass.

### Stage 13 — explicit official existing-browser authorization

The 0.1.1 service template adds a separate `windows-existing-profile` variant
using official `mcp --direct --grant existing-profile`. The original variant
remains standard and ungranted. The CLI exposes the same explicit choice with
`configure --grant-existing-profile`; it never enables this grant implicitly.
The public package still contains only one MCP template and no Cua changes.

Both variants pass real mdo preview/save-disabled/delete validation. A separate
owned empty Chrome profile verifies 7 checks: refusal without the grant,
attachment with the explicit grant, Unicode input, exact binding, screenshot,
preservation of the externally owned browser on disconnect, and removal of
the test profile after the runner closes it. This test does not attach to a
personal profile or enable remote debugging in the user's browser.

```powershell
python -m computer_use transport-check --scope browser-grant
```

## Local environment

### Remaining acceptance — explicit Responses strictness

The resumed work reproduces another generic host wire mismatch: a non-strict
tool definition omits `strict` instead of sending `false`. Responses may try
strict normalization when this field is omitted, unlike Chat Completions.
An offline native regression checks that both boolean values and open argument
maps survive serialization. This is a possible contributor to malformed batch
arguments; a real model run is still required to establish that relationship.
Reference: https://developers.openai.com/api/docs/guides/function-calling

The generic serializer correction is now source-built and passes the explicit
false/true wire checks as well as the earlier image and catalog regressions.

Python 3.12+ is sufficient for the integration commands. Build this checkout's
Windows product with the locked SDK, without building Android/Linux products:

```powershell
python -m computer_use build --xserver-repository D:\GIT\xserver
python -m computer_use smoke
python -m computer_use run
```

The executable is deployed as `mdo.exe`, the runtime Home is `mdo-home/`, and
bounded stage results/logs live in `.build/computer-use/`. The generated root
`xs.json` is local runtime configuration. `run` opens the desktop UI; `run
--headless` serves the same app on loopback without a visible window. The
default development port is 5391.

The deployment receipt records commit/dirty status, dependency-lock and overlay
hashes, plus binary SHA-256. `deploy --mdo PATH` remains available for explicitly
reusing a version-compatible executable, but does not claim a source build.
Normal source builds use `tools/build_mdo.py` and its locked dependencies.

## Deferred observations

The prior Cua 0.38.0 evaluation found a UWP inner/outer-window discovery/capture
issue and a cancellation delay on ordinary stdio `verify_state`. They remain
unmodified and will be measured separately. Current mdo forwards one supported
MCP image up to 1 MiB to the model; tests must distinguish a returned screenshot
from a screenshot actually reaching the model.

### 2026-10-27 完整桌面模型验收

Responses 工具 strict 值按定义显式传递后，使用同一完整任务和现有账号模型 ornith-1.5-35b 通过中文输入、一次点击、复选框、Green 下拉项和截图验证码。耗时 694.48 秒，51 次模型调用、50 次工具调用。模型自行从 UIA 缓存错误恢复，未添加提示词、重试策略或 Cua 修改；单次通过不代表稳定性与效率达标。完整浏览器、录屏、视觉扩展及工具逐项覆盖仍在验收。证据：tests/acceptance/computer-use/windows-2026-10-27.json。

### 2026-10-27 大型 MCP 状态输出

完整浏览器复测已导航至验收页，随后 native session 因单条结果超限中止。复现证实：工具先保存 typed JSON 附件后，会绕过原有 12 KiB inline spill；浏览器状态 31577 字节超过会话 16 KiB 上限。现对已有附件同样执行 inline 预算，复用原附件供分页读取，保留图片，不重复保存。原生回归验证 40 KB 结果压至 279 字节并可追加会话，纯文本/带图片均通过；既有目录生命周期和 Responses 回归继续通过。此修复属于 mdo SDK 输出接入，Cua 保持不变。

### 2026-10-27 服务发现元数据

完整浏览器任务的一次独立复测未进入 Cua：模型搜索 browser / computer use 时，原描述仅 Cua Driver desktop automation，与任一检索词都不匹配。native tool_search 按服务 ID/description 搜索，并不搜索展示 name。现将插件 description 补全为准确中英文能力说明（Computer Use / browser / 浏览器等），模板版本 0.1.2；仅改服务元数据，无行为提示、Skill 或重试策略。保留未完成会话证据。

### 2026-10-27 完整浏览器模型验收

服务描述完善后，同一用户任务通过：现有账号 ornith-1.5-35b / Responses，临时浏览器真实完成中文输入、Apply 一次、勾选、Green、滚动 2000px，工具截图进入模型上下文。耗时 607.81 秒，51 次模型调用、63 次工具调用。独立 HTTP oracle 和实际图片 parts 用于判定；模型最终文本生成了无效的 base64 图片，不将其当作截图证据，保留为模型输出质量限制。无新增 Agent 提示、Skill、重试策略或 Cua 修改。

### 2026-10-27 大图保留

原 MCP 解码层存在独立于连接上限的 1 MiB 图片限制，超过时工具仍返回成功而不给模型图片。已按已有传输消息预算接收图片，由下游 result writer 继续执行结果预算；不调整 Cua 图片大小或内容。原生回归在修复前返回 image_bytes=0，修复后保留 1921165 字节有效 PNG，逐字节比对通过。大型 typed 结果分页及图片回归继续通过。

### 2026-10-27 剩余任务完成

63/63 项工具均取得功能验收，桌面 59 个与浏览器 16 个明确用例通过；边界用例单独标识，不以拒绝代替功能通过。已验证 H.264 视频的时长与帧数、轨迹回放的独立拖动计数、签名扩展安装与 OCR、上传 SHA-256、下载字节、网页弹窗，以及剪贴板中文往返和原有所有受支持格式逐字节恢复。

原生回归、5 项包检查、4 项 MCP 合约检查、0.1.2 两方案模板生命周期、63 工具发现和可选依赖启动检查通过。官方 Cua 六文件再次校验一致，测试进程清理完成；普通 Agent 配置和 Cua 无补丁。验收命令默认时间预算改为 900 秒，以覆盖已测完整任务；分项工具检查分别报告用例通过 passed 与完整覆盖 complete。

保留的限制：后台组合键在特定 Win32 Edit 上未形成选区，前台通过；展开菜单后的完整路径曾被拒绝，从实际菜单项路径调用通过；同步网页 prompt 的点击曾超时，预先注册观察并处理延迟 prompt 通过；原有 UWP/取消问题不变。光标只核对状态和位置；FFmpeg 工具检查已有便携依赖，不执行全局包管理器。模型完整任务单次通过约 10–12 分钟，不代表稳定性或效率保证。Linux/macOS 继续预留平台模板接口。

项目运行数据（含一份 SDK、全部缓存、扩展、Home）约 1.73 GiB，无额外工作树、验证副本或并行开发。使用方式与依赖许可见 docs/computer-use.md；逐工具矩阵和失败历史见 tests/acceptance/computer-use/windows-2026-10-27.json。未向远端推送。
