# VibeVibe 运维手册

[打开网站](https://vibe.aicodewith.ai/) · [进入测试面板](https://dokploy.mergio.dev/dashboard/project/weYlOTN8dUE4ni8dWKgP4/environment/NnuwHcBaA5ckAQAZDuELK) · [AI 排障 Skill](.agents/skills/vibe-vibe-ops/SKILL.md)

## 接手后先确认目标

| 项目 | 应有值 |
| --- | --- |
| 仓库与分支 | [aicodewith-team/vibe-vibe](https://github.com/aicodewith-team/vibe-vibe) · main |
| Dokploy | dokploy.mergio.dev · MCP 连接名 dokploy-test |
| 项目 / 环境 | learn-tutorials / test |
| Application | vibe-vibe · `V_fGYL9Wsf53OIAkC5LQw` |
| 访问策略 | 公开 HTTPS，无登录弹窗。管理后台仍需认证 |

同一项目还有另一个教程应用。只操作上表中的应用。遇到同名项目时按面板域名、环境、应用 ID 三项核对。历史上曾误选 dokploy.aicodewith.com，那里登记过同一台远程主机，不能凭主机名判断面板。旧的 learn 子域名不参与本站发布。

## 首次排查

在本仓库根目录运行下面的只读检查。需要 Git 和 Python 3.9+，无需密码。

~~~sh
git remote get-url origin
git ls-remote origin refs/heads/main
python3 .agents/skills/vibe-vibe-ops/scripts/check.py
~~~

请在本地核对 origin，分享结果前隐藏 URL 中可能携带的凭据。探测页面为 [/](https://vibe.aicodewith.ai/)、[/Basic/](https://vibe.aicodewith.ai/Basic/)。脚本对每页抽检同域 JS 和 CSS，检查 TLS、响应类型和页面内容，失败返回非零。若上游更改路由，先从首页确认真实链接。通过后仍要在无痕窗口打开课程、硬刷新、检查图片和本次改动，静态探测不能验证浏览器执行结果或线上版本。

## 一次发布如何完成

1. 开发者向团队 Fork 的 main 推送或合并 PR。只在本地 commit、只推功能分支或上游 Datawhale 有新提交都不会更新此分支。同步上游时先评审差异，保留署名、许可和本仓库运维文件。
2. GitHub Provider 通知 Dokploy。配置基线为 autoDeploy 开启、事件 push、分支 main、无 watchPaths 限制。文档提交也可能触发。逐次比对推送时间、提交 SHA 和触发来源，手动部署成功不能证明推送通知已送达。
3. Dokploy 拉取提交并构建镜像，Swarm 更新应用副本。Traefik 按域名转发到静态服务。Cloudflare 管理 DNS，代理开关以当前记录为准。
4. 验收要求目标 SHA 对应部署成功、当前副本稳定（通常 1/1）、域名和深链匿名通过，且能看到预期内容。记录时间、SHA、部署 ID、触发方式和检查结果。

## 本地复现构建

使用仓库根目录的 [Dockerfile](Dockerfile)，构建上下文为仓库根。Node 24 Alpine 安装 pnpm，按 pnpm-lock.yaml 冻结安装，执行 `pnpm build`。镜像将 `docs/.vitepress/dist` 复制到 Nginx 的 `/usr/share/nginx/html`，容器监听 80。仅在本地干净工作区复现，避免将本地配置复制进构建上下文。

~~~sh
docker build --progress=plain -t vibe-vibe-check .
docker run --rm -p 127.0.0.1:18080:80 vibe-vibe-check
# 另开终端
curl -fsS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:18080/Basic/
~~~

[package.json](package.json) 声明 pnpm 10.21.0，Dockerfile 全局安装 pnpm。锁文件或 postinstall 报错时记录实际 pnpm 版本、首条失败命令和 patch-package 输出。检查补丁文件是否在安装步骤前复制。保留锁文件，避免靠跳过冻结安装掩盖依赖变化。镜像本地正常但线上深链失败时，对照 Dokploy 挂载的 Nginx 配置。

## 按最先出现的异常定位

| 现象 | 下一步 |
| --- | --- |
| main 已更新却没有部署记录 | 对比目标 SHA 与最新记录。核对仓库所有者、分支、push 开关、路径过滤和 GitHub App 的仓库访问范围。有权限时检查 push 投递状态。先查队列，避免重复触发。 |
| Github Provider not found | 核对当前测试面板绑定的 Provider 及其仓库授权。不要复用别的实例的 ID 或扩大组织共享。 |
| exit code 1 或空日志 | 从该次 Deployment 取时间、ID 和首个原始错误。对照正确实例的 worker 日志、实际目标节点和构建目录。区分拉取、安装、构建和启动。没有 stderr 时把原因标为待查。 |
| 构建成功但没有服务，或 502/503 | 看应用运行日志、任务退出原因、监听端口、路由目标和配置挂载。若出现 invalid resolution mode: ingress，核对 Swarm endpoint mode 应为 vip，端口发布模式是另一个字段。 |
| 401 或登录弹窗 | 检查应用专属认证、Traefik 中间件、Nginx auth_basic 和残留挂载。先记录 WWW-Authenticate，不要关闭后台或全局安全策略。 |
| 首页正常，深链 404 或 JS 返回 HTML | 比对构建产物路径、大小写、尾斜杠、资源前缀和 Nginx 路由。不要把所有 404 都改写到首页。 |
| 域名解析错误、证书异常或版本旧 | 查 DNS 目标、TLS 域名、Traefik Host 规则、缓存头及 HTML 引用的资源哈希。经授权用 curl --resolve 指向已核实的测试源站对照，保留 TLS 校验。勿清全域缓存。 |

有测试机只读权限时，可在已核实的 Swarm manager 上补查。服务名从应用面板和服务清单交叉确认，避免使用显示名猜测。

~~~sh
docker service ls --format '{{.Name}} {{.Replicas}} {{.Image}}'
# 将下面占位值替换为核实过的服务名
SERVICE='REPLACE_ME'
docker service ps --no-trunc "$SERVICE"
docker service logs --tail 80 "$SERVICE"
~~~

分享日志只摘录脱敏的首个异常和时间。不要复制环境变量、令牌、完整 webhook 或认证文件。

## 恢复与回滚

先记下当前镜像、最近正常 SHA 和配置差异。已有健康副本时保留它。确认有发布权限后，若仅遗漏触发，可在确认 main 仍是目标 SHA 后对本应用手动部署一次，再单独检查触发链路。若内容回归，优先回滚到已知健康镜像（面板支持且镜像仍在时），或通过 revert PR 恢复 main。配置故障需单独恢复对应配置。禁止强推或重置共享分支。恢复后重做首次排查，并确认下一次自动发布不会带回故障。

## 交给 AI

复制下面这段到能读取仓库的助手。若客户端没有自动发现 Skill，直接让它读取指定文件。

> 请按 .agents/skills/vibe-vibe-ops/SKILL.md 排查 vibe.aicodewith.ai。目标提交为 ___，现象和发生时间为 ___。只读核对发布链和线上结果，报告首个失败点、证据、最小修复和回滚方式。无法访问的环节请明确标注，先不要改动。
