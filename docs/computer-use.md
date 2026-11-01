# Computer Use 当前开发与发布方式

此项目将官方 Cua Driver 0.38.0 整合为 MCP 目录扩展，首发 Windows x86_64。正式宿主来自 `D:\GIT\mdo` 当前主线；本仓库保留的旧 mdo `app/` 源码是历史快照，不作为当前产品构建来源。

本次发布及验收结果见 [2026-11-01 发布记录](publication-20261101.md)。

## 产物和目录

```powershell
python -m computer_use driver
python -m computer_use package
```

输出 `.build/computer-use/computer-use-windows-x86_64.zip`。ZIP 根部包含 `extension.json`、v1 `mcp.json`、全部六个官方驱动文件、`LICENSE.md`、`README.md` 和固定来源 `provenance.json`。程序逐个核对原版 SHA-256；不会将 ZIP、程序或资源编码进 JSON。旧的 `--template-only`、JSON 包发布和旧模板导入命令已经淘汰。

稳定 ID 为 `mcp:mdo.computer-use`，别名为 `cua-driver`。平台安装位置为 `mdo-home/mcp/<作品XID>/`；程序配置使用 `cua-driver.exe` 相对路径，mdo 在运行时解析。私有连接及工作数据在 Home 的 data 目录，不能放进公开包。

## 用户安装

使用包含截图传递修复的 Windows mdo 0.8.3 或更新版，在 MCP 商店安装 Computer Use，确认信任后由下载任务完成安装。进入本机 MCP 管理创建连接、检查启动方案并启用。运行需要已登录的 Windows 交互桌面，以及支持图片输入和工具调用的模型；用户不需要 Python。

默认方案不预授权访问现有浏览器配置。需要时由用户选择独立的“Windows 桌面及现有浏览器（显式授权）”方案，加入官方 `--grant existing-profile`，保持标准权限。mdo 的工具权限与这项浏览器授权分别生效。

基础包不包含 FFmpeg、Perception 或视觉模型，也不在安装时自动下载它们。录屏、OCR 等相关功能另行准备依赖；本包不承诺这些可选依赖已经可用。保持官方程序不变，不注入 Skill、额外 Agent 提示词或隐藏重试。

## 本机开发

复用主线已经校验的 SDK，不创建新的 SDK 导出、工作树或应用副本：

```powershell
python -m computer_use build --xserver-repository D:\GIT\mdo\.build\process-tools-20261029\sdk
python -m computer_use run
```

默认读取相邻 `mdo` 主线源码；显式指定其他已校验源码时使用 `MDO_SOURCE_ROOT`。`build` 将主线产品直接生成到本项目 `mdo.exe`，复用主线已有构建对象。`run` 使用本项目原有 `mdo-home`，不分发或复制其账号、会话和浏览器数据。

## 当前验收

```powershell
python -m unittest discover -s tests -p test_computer_use.py
python tests/test_current_host_native.py --url http://127.0.0.1:端口 --home D:\GIT\mdo-computer-use\mdo-home
python tests/test_current_directory.py --url http://127.0.0.1:端口 --home D:\GIT\mdo-computer-use\mdo-home
python tests/test_current_models.py --url http://127.0.0.1:端口 --scope desktop --output .build/computer-use/desktop-current.json
python tests/test_current_models.py --url http://127.0.0.1:端口 --scope browser --model mdo-online.glm-5.3-flash --output .build/computer-use/browser-current.json
python tests/test_current_store.py --url http://127.0.0.1:端口 --home D:\GIT\mdo-computer-use\mdo-home --output .build/computer-use/store-current.json
```

第一组验证普通 ZIP、声明、许可、哈希和授权方案。第二组在当前运行产品中通过真实 XS/TCC 验证 Responses 文本/图像、目录引用生命周期、已有产物的长文本预算和大图。第三组上传真实 ZIP、安装并核对官方文件、发现 63 个工具、连接中更新、预览两种授权方案并完整卸载。测试不会替换既有同名扩展；`--keep` 可保留本轮连接供后续模型验收，`--resume` 仅用于继续已明确属于该测试的条目。

原生回归还覆盖 UTF-8 工具说明截断。目录测试可加 `--relocate`，在原位置测试文件夹重命名后的程序解析与项目连接，再卸载。真实模型测试使用既有账号和原生工具，只把宿主连接绑定到当前进程，不修改任务提示词。模型思考档位采用该模型的原生默认值。商店测试走客户端相同的 SDK 后台安装操作，轮询持久化任务并分段读取回执；不要用短超时的同步 HTTP 请求代替大文件下载任务。`--resume-plan` 仅用于明确归属本测试、版本匹配的已有计划。

`tests/test_mcp_directory_install.py` 等旧快照验收仍记录旧协议，不能作为当前发布验证。以 `test_current_*` 和本次发布回执为准。真实模型测试另行记录耗时、工具调用和独立窗口/页面状态，不能把协议成功当作任务完成。

上游已知 UWP 窗口映射、部分后台组合键和取消延迟等限制保留原样。历史复杂模型任务约十分钟且存在失败记录；详见 `COMPUTER_USE.md` 和 `tests/acceptance/computer-use/`。发布通过当前 MCP 商店与创作中心审核流程，无需另建鉴权或分发系统。
