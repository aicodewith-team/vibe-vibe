<script setup lang="ts">
import { onMounted } from 'vue'
import { useData, withBase } from 'vitepress'

const { isDark } = useData()
const ASSETS = '/images/AICodeWith/'
const paths = [
  { title: '零基础入门', description: '用 AI 做出第一个可运行的网页。', action: '阅读基础篇', href: '/Basic/', icon: 'M3 5.5c4-1.6 6.7-1.1 9 1.2 2.3-2.3 5-2.8 9-1.2v13c-3.4-1.4-6.4-1.1-9 1.2-2.6-2.3-5.6-2.6-9-1.2zM12 7v12.7' },
  { title: '有基础进阶', description: '从原型出发，学习全栈开发与部署。', action: '进入进阶篇', href: '/Advanced/', icon: 'M4 20h17M5 18v-5h5V8h5V3h5' },
  { title: '动手做项目', description: '挑一个真实场景，跟着案例练习。', action: '浏览实践篇', href: '/Practice/', icon: 'M3.3 5.6h7l1.9 2.2h8.5v11.6H3.3zM7 13h8M7 16h4' },
  { title: '优质好文章', description: '阅读方法与经验，拓宽创作思路。', action: '阅读精选文章', href: '/Articles/', icon: 'M5 3.5h11.5l2.5 2.7v14.3H5zM8 9h8M8 12.5h8M8 16h5' }
]

onMounted(() => {
  // 保留原中文站的根路径跳转，预渲染的根页仍具备完整内容。
  if (window.location.pathname === withBase('/')) {
    window.location.replace(withBase('/zh/') + window.location.search + window.location.hash)
  }
})
</script>

<template>
  <div class="acw-vibe">
    <a class="skip" href="#vibe-content">跳到主要内容</a>
    <header class="vibe-header">
      <div class="vibe-shell vibe-header-inner">
        <a :href="withBase('/zh/')" class="vibe-brand" aria-label="AICodeWith Vibe 首页">
          <img :src="withBase(ASSETS + 'vibe-wordmark.png')" alt="AICodeWith" width="144" height="32" />
          <span>Vibe</span>
        </a>
        <nav class="vibe-nav" aria-label="主导航">
          <a :href="withBase('/zh/')" aria-current="page">首页</a>
          <a href="#learning-path">学习路径</a>
          <a :href="withBase('/Practice/')">项目实战</a>
          <a :href="withBase('/Articles/')">精选文章</a>
          <a class="vibe-out" href="https://aicodewith.ai/zh" target="_blank" rel="noopener noreferrer">AICodeWith 官网 <span aria-hidden="true">↗</span></a>
        </nav>
      </div>
    </header>

    <main id="vibe-content" class="vibe-shell vibe-main">
      <section class="vibe-hero" aria-labelledby="vibe-title">
        <div class="vibe-copy">
          <p class="vibe-kicker"><span aria-hidden="true"></span>AICodeWith Vibe · AI 编程开源教程</p>
          <h1 id="vibe-title">说出你的想法，<br /><span>做出第一个作品。</span></h1>
          <p class="vibe-intro">从零开始，用自然语言和 AI 一起搭建原型、改进功能，<br class="desktop-break" />再把自己的项目部署上线。</p>
          <div class="vibe-actions">
            <a class="vibe-primary" :href="withBase('/Basic/')">开始学习 <span aria-hidden="true">→</span></a>
            <a class="vibe-quiet" :href="withBase('/Practice/')">浏览实战项目 <span aria-hidden="true">↗</span></a>
          </div>
        </div>
        <figure class="vibe-art">
          <div class="vibe-plate" aria-hidden="true"><div class="vibe-orbit"></div></div>
          <span class="vibe-index" aria-hidden="true">FIG. 01</span>
          <img :src="withBase(ASSETS + 'vibe-hero.webp')" alt="从打开的蓝色手册中飞出纸飞机与应用界面，象征把创意变成作品" width="1040" height="1040" fetchpriority="high" />
          <figcaption>原型 → 上线</figcaption>
        </figure>
      </section>

      <section id="learning-path" class="vibe-paths" aria-labelledby="vibe-paths-heading">
        <p class="vibe-label"><span aria-hidden="true"></span>学习路径</p>
        <div class="vibe-path-heading">
          <h2 id="vibe-paths-heading">选择适合你的起点</h2>
          <p>第一次接触 AI 编程？从「零基础入门」开始。</p>
        </div>
        <div class="vibe-cards">
          <a v-for="(path, index) in paths" :key="path.href" :href="withBase(path.href)" class="vibe-card" :class="{ 'vibe-card-first': index === 0 }">
            <div class="vibe-card-meta">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path :d="path.icon" /></svg>
              <span>0{{ index + 1 }} / 04</span>
            </div>
            <h3>{{ path.title }}</h3>
            <p>{{ path.description }}</p>
            <span class="vibe-card-link">{{ path.action }} <span aria-hidden="true">→</span></span>
          </a>
        </div>
      </section>

      <section class="vibe-config" aria-labelledby="vibe-config-heading">
        <div>
          <p class="vibe-config-label">AICodeWith 工具与模型</p>
          <h2 id="vibe-config-heading">准备好你的开发环境</h2>
          <p class="vibe-cost">课程免费学习，模型服务按实际用量计费。</p>
        </div>
        <div class="vibe-config-links">
          <a :href="withBase('/Advanced/01-environment-setup/00-quick-start.html#config-glm')">工具配置 <span aria-hidden="true">↗</span></a>
          <a href="https://aicodewith.ai/zh/dashboard/api-keys" target="_blank" rel="noopener noreferrer">获取 API Key <span aria-hidden="true">↗</span></a>
          <a href="https://aicodewith.ai/zh/models" target="_blank" rel="noopener noreferrer">选择模型 <span aria-hidden="true">↗</span></a>
          <a class="vibe-config-button" href="https://aicodewith.ai/zh" target="_blank" rel="noopener noreferrer">体验 AICodeWith <span aria-hidden="true">↗</span></a>
        </div>
      </section>
      <div class="vibe-extra">
        <a :href="withBase('/Basic/00-preface/')">了解课程</a>
        <a :href="withBase('/deployment/')">私有化部署指南</a>
        <a href="https://aicodewith.ai/zh/contact" target="_blank" rel="noopener noreferrer">模型与配置问题？联系客服 <span aria-hidden="true">↗</span></a>
        <button type="button" class="vibe-theme" :aria-label="isDark ? '切换到浅色模式' : '切换到深色模式'" @click="isDark = !isDark">{{ isDark ? '浅色模式' : '深色模式' }}</button>
      </div>
    </main>

    <footer class="vibe-footer">
      <div class="vibe-shell vibe-footer-inner">
        <div>
          <strong>开源出处</strong>
          <p>基于 <a href="https://github.com/datawhalechina/vibe-vibe" target="_blank" rel="noopener noreferrer">Datawhale / Vibe Vibe</a> 开源教程（<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener noreferrer">CC BY-NC-SA 4.0</a>），由 AICodeWith 补充模型接入与实践配置。</p>
        </div>
        <a class="vibe-address" href="https://vibe.aicodewith.ai/zh/">vibe.aicodewith.ai/zh/ <span aria-hidden="true">↗</span></a>
      </div>
    </footer>
  </div>
</template>

<style scoped>
.acw-vibe{--paper:#fbfcf8;--white:#fff;--ink:#152940;--muted:#46596b;--line:#cbd4ce;--accent:#2143df;--card:#fff;--card-highlight:#eff3ff;--card-line:#d1d9d4;--plate:#eaf0fb;--plate-grid:#cfdaed;--orbit:#b8c8e3;--footer:#f1f4ef;min-height:100vh;display:flex;flex-direction:column;background:var(--paper);color:var(--ink);font-family:Arial,-apple-system,BlinkMacSystemFont,"PingFang SC","Noto Sans CJK SC","Microsoft YaHei",sans-serif;font-size:16px;line-height:1.55}
:global(.dark) .acw-vibe{--paper:#141c29;--white:#172334;--ink:#eef3ff;--muted:#b5c3d6;--line:#35475a;--accent:#8da6ff;--card:#192635;--card-highlight:#1c3057;--card-line:#40516a;--plate:#233654;--plate-grid:#30476c;--orbit:#4d68a2;--footer:#192635}
.acw-vibe *, .acw-vibe *::before,.acw-vibe *::after{box-sizing:border-box}
.acw-vibe a{text-decoration:none;color:inherit}
.acw-vibe a:focus-visible,.acw-vibe button:focus-visible{outline:2px solid var(--accent);outline-offset:4px}
.vibe-shell{width:min(100%,1440px);padding-inline:clamp(24px,5.15vw,74px);margin-inline:auto}
.skip{position:absolute;top:-60px;left:16px;z-index:9;background:#fff;color:#132b46!important;padding:12px}.skip:focus{top:12px}
.vibe-header{background:var(--white);border-bottom:1px solid var(--line)}
.vibe-header-inner{min-height:80px;display:flex;align-items:center;justify-content:space-between;gap:24px;padding-top:10px;padding-bottom:10px}
.vibe-brand{display:inline-flex;align-items:center;gap:7px;flex-shrink:0;white-space:nowrap}
.vibe-brand img{display:block;width:144px;height:auto}
:global(.dark) .vibe-brand img{filter:brightness(0) invert(1)}
.vibe-brand span{color:var(--accent);font:italic 700 34px/1 Georgia,serif;letter-spacing:-1px}
.vibe-nav{display:flex;align-items:center;justify-content:flex-end;gap:clamp(16px,2.1vw,34px);font-size:15px;white-space:nowrap;color:var(--muted)}
.vibe-nav a{min-height:40px;display:flex;align-items:center;gap:4px;font-weight:600}
.vibe-nav a:hover,.vibe-nav a[aria-current="page"]{color:var(--accent)}
.vibe-nav .vibe-out{border:1px solid var(--line);border-radius:6px;padding:8px 15px;color:var(--accent)}
.vibe-nav .vibe-out:hover{border-color:var(--accent)}
.vibe-main{flex:1}
.vibe-hero{position:relative;display:grid;grid-template-columns:1.22fr 1fr;align-items:center;gap:28px;min-height:465px;padding:34px 0 35px;border-bottom:1px solid var(--line)}
.vibe-copy{min-width:0}
.vibe-kicker{display:flex;align-items:center;gap:11px;font-size:15px;font-weight:700;color:var(--accent);letter-spacing:.04em;margin:0 0 18px}
.vibe-kicker>span{display:inline-block;width:25px;height:3px;flex:none;background:#ff6941}
.vibe-copy h1{font-size:clamp(40px,4.52vw,66px);font-weight:750;line-height:1.22;letter-spacing:-.045em;margin:0 0 22px}
.vibe-copy h1 span{color:var(--accent)}
.vibe-intro{font-size:18px;line-height:1.9;color:var(--muted);margin:0}
.vibe-actions{display:flex;gap:24px;align-items:center;flex-wrap:wrap;margin-top:27px}
.vibe-actions a{font-size:17px;font-weight:700;min-height:51px;display:inline-flex;align-items:center;gap:18px}
.vibe-primary{padding:10px 22px;border-radius:6px;background:#1e41df;color:white!important}
.vibe-primary:hover{background:#1734b8}
.vibe-quiet:hover{color:var(--accent)}
.vibe-art{position:relative;margin:0;aspect-ratio:1.25;min-width:0}
.vibe-plate{position:absolute;inset:30px 0 13px 10px;background-color:var(--plate);background-image:linear-gradient(to right,var(--plate-grid) 1px,transparent 1px),linear-gradient(to bottom,var(--plate-grid) 1px,transparent 1px);background-size:27px 27px;clip-path:polygon(0 0,94% 0,100% 8%,100% 100%,6% 100%,0 92%);display:flex;align-items:center;justify-content:center;overflow:hidden}
.vibe-orbit{width:63%;aspect-ratio:1;border:1px solid var(--orbit);border-radius:50%}
.vibe-art img{position:absolute;inset:-1% 5% auto;height:106%;width:90%;object-fit:contain;filter:drop-shadow(0 8px 5px #1a325124)}
.vibe-index{position:absolute;top:44px;left:26px;font:12px/1.2 ui-monospace,monospace;letter-spacing:1px;color:var(--muted)}
.vibe-art figcaption{position:absolute;bottom:24px;right:13px;font-size:12px;color:var(--muted);background:var(--plate);padding:2px 6px}
.vibe-paths{padding:32px 0 34px;scroll-margin-top:24px}
.vibe-label{display:flex;align-items:center;gap:9px;font-size:13px;letter-spacing:1.5px;font-weight:700;color:var(--accent);margin:0 0 9px}
.vibe-label span{width:8px;height:8px;display:block;background:#ff7043}
.vibe-path-heading{display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin-bottom:20px}
.vibe-path-heading h2{margin:0;font-size:34px;letter-spacing:-.035em;font-weight:750;line-height:1.4}
.vibe-path-heading p{margin:0;color:var(--muted);font-size:15px}
.vibe-cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.vibe-card{min-height:180px;padding:18px 20px;display:flex;flex-direction:column;align-items:stretch;border:1px solid var(--card-line);border-top:3px solid #aeb9c4;border-radius:4px 4px 8px 8px;background:var(--card);transition:border-color .15s,transform .15s}
.vibe-card-first{background:var(--card-highlight);border-color:#a9bceb;border-top-color:var(--accent)}
.vibe-card:hover{border-color:var(--accent);transform:translateY(-2px)}
.vibe-card-meta{display:flex;align-items:center;justify-content:space-between;color:var(--accent)}
.vibe-card-meta svg{width:26px;height:26px}
.vibe-card-meta span{color:var(--muted);font:12px ui-monospace,monospace}
.vibe-card h3{margin:16px 0 4px;font-size:21px;font-weight:700;letter-spacing:-.02em}
.vibe-card p{margin:0;font-size:14px;color:var(--muted);line-height:1.7;flex:1}
.vibe-card-link{display:block;color:var(--accent);margin-top:12px;font-size:14px;font-weight:700}
.vibe-config{display:flex;justify-content:space-between;align-items:center;gap:25px;flex-wrap:wrap;background:#132b46;color:#fff;padding:22px 27px;border-radius:5px}
.vibe-config-label{font-size:13px;color:#b1c9e6;letter-spacing:.05em;margin:0 0 4px}
.vibe-config h2{font-size:27px;line-height:1.4;letter-spacing:-.02em;margin:0;font-weight:700}
.vibe-cost{font-size:12px;line-height:1.5;color:#b1c9e6;margin:4px 0 0}
.vibe-config-links{display:flex;justify-content:flex-end;align-items:center;gap:25px;flex-wrap:wrap}
.vibe-config-links a{font-size:15px;font-weight:650;color:#e5eefe;display:inline-flex;align-items:center;min-height:42px;gap:4px;white-space:nowrap}
.vibe-config-links a:hover{text-decoration:underline}
.vibe-config-button{border:1px solid #8199c0;border-radius:5px;padding:7px 12px}
.vibe-extra{display:flex;flex-wrap:wrap;justify-content:flex-end;gap:10px 22px;color:var(--muted);font-size:12px;padding:14px 0 24px}
.vibe-extra a:hover,.vibe-theme:hover{text-decoration:underline;color:var(--accent)}
.vibe-theme{display:inline-block;font:inherit;color:inherit;cursor:pointer;background:transparent;border:0;padding:0}
.vibe-footer{padding:19px 0 24px;background:var(--footer);border-top:1px solid var(--line);font-size:12px;color:var(--muted)}
.vibe-footer-inner{display:flex;gap:25px;align-items:center;justify-content:space-between}
.vibe-footer strong{font-weight:700;color:var(--ink)}
.vibe-footer p{margin:4px 0 0;line-height:1.8}
.vibe-footer p a{font-weight:650;text-decoration:underline;text-underline-offset:2px}
.vibe-footer .vibe-address{flex:none;font:14px ui-monospace,monospace;color:var(--accent)}
@media(max-width:1050px){.vibe-header-inner{flex-wrap:wrap;justify-content:center;gap:10px}.vibe-nav{flex-wrap:wrap;justify-content:center}.vibe-copy h1{font-size:clamp(34px,4.6vw,57px)}.vibe-config-links{justify-content:flex-start}.vibe-cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:767px){.vibe-header-inner{justify-content:flex-start;min-height:0;padding-top:14px;padding-bottom:12px;gap:12px}.vibe-brand img{width:126px}.vibe-brand span{font-size:29px}.vibe-nav{width:100%;justify-content:flex-start;gap:4px 17px;font-size:13px;white-space:normal}.vibe-nav .vibe-out{font-size:12px;padding:5px 9px;min-height:34px}.vibe-hero{min-height:0;padding-top:39px;padding-bottom:25px;grid-template-columns:1fr;gap:10px}.vibe-kicker{font-size:12px;line-height:1.5}.vibe-copy h1{font-size:clamp(31px,8vw,52px)}.vibe-intro{font-size:16px}.desktop-break{display:none}.vibe-actions{gap:16px}.vibe-actions a{font-size:15px}.vibe-art{width:min(100%,450px);margin:0 auto}.vibe-path-heading{display:block}.vibe-path-heading h2{font-size:28px;margin-bottom:4px}.vibe-path-heading p{font-size:14px}.vibe-cards{gap:10px}.vibe-card{padding:15px;min-height:170px}.vibe-card h3{font-size:18px}.vibe-card p{font-size:13px}.vibe-config{padding:20px 19px;gap:12px}.vibe-config h2{font-size:24px}.vibe-config-links{gap:5px 18px}.vibe-config-links a{font-size:14px}.vibe-extra{justify-content:flex-start}.vibe-footer-inner{flex-wrap:wrap;gap:10px}}
@media(max-width:370px){.vibe-shell{padding-inline:16px}.vibe-cards{grid-template-columns:1fr}.vibe-copy h1{font-size:29px}.vibe-card{min-height:145px}}
@media(prefers-reduced-motion:reduce){.vibe-card{transition:none}.vibe-card:hover{transform:none}}
</style>
