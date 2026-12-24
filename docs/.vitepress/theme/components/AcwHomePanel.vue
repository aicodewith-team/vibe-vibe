<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vitepress'

defineProps<{ kind: 'guide' | 'source' }>()
const route = useRoute()
const en = computed(() => route.path.startsWith('/en/'))
const lang = computed(() => en.value ? 'en' : 'zh')
const setupLink = computed(() => (en.value ? '/en' : '') + '/Advanced/01-environment-setup/00-quick-start.html#config-glm')
const cards = computed(() => en.value ? [
  { n: '01', title: 'Set up AI coding tools', detail: 'Get Codex or Claude Code ready for your first project.', label: 'Follow setup guide', href: setupLink.value },
  { n: '02', title: 'Create your API key', detail: 'Connect supported models with your AICodeWith account.', label: 'Get an API key', href: 'https://aicodewith.ai/en/dashboard/api-keys' },
  { n: '03', title: 'Choose the right model', detail: 'Compare available models and pricing for your project.', label: 'Models & prices', href: 'https://aicodewith.ai/en/models' }
] : [
  { n: '01', title: '配置 AI 编程工具', detail: '跟着教程配置 Codex 或 Claude Code，做好开发准备。', label: '查看配置教程', href: setupLink.value },
  { n: '02', title: '获取 API Key', detail: '创建 AICodeWith 账号密钥，接入所需的模型。', label: '创建 API Key', href: 'https://aicodewith.ai/zh/dashboard/api-keys' },
  { n: '03', title: '选择适合的模型', detail: '根据项目目标和预算，了解可用模型与实际价格。', label: '查看模型与价格', href: 'https://aicodewith.ai/zh/models' }
])
</script>

<template>
  <section v-if="kind === 'guide'" class="acw-home-guide" aria-labelledby="acw-guide-heading">
    <div class="acw-eyebrow">AICodeWith · {{ en ? 'BUILD WITH AI' : '动手实战' }}</div>
    <h2 id="acw-guide-heading">{{ en ? 'From idea to launch' : '从想法到上线' }}</h2>
    <p class="acw-guide-subtitle">{{ en ? 'Build your first AI-powered project with AICodeWith' : '跟着 AICodeWith，做出你的第一个 AI 应用' }}</p>
    <div class="acw-cards">
      <a v-for="card in cards" :key="card.n" class="acw-card" :href="card.href" :target="card.href.startsWith('http') ? '_blank' : undefined" :rel="card.href.startsWith('http') ? 'noopener noreferrer' : undefined">
        <span class="acw-number">{{ card.n }}</span>
        <strong>{{ card.title }}</strong>
        <span class="acw-card-copy">{{ card.detail }}</span>
        <span class="acw-card-link">{{ card.label }} →</span>
      </a>
    </div>
    <a class="acw-primary" :href="'https://aicodewith.ai/' + lang" target="_blank" rel="noopener noreferrer">{{ en ? 'Explore AICodeWith' : '立即体验 AICodeWith' }} →</a>
    <p class="acw-footnote">{{ en ? 'Tutorials are free to read. Model services are billed by actual usage.' : '课程免费学习，模型服务按实际用量计费。' }}</p>
  </section>
  <footer v-else class="acw-source-footer">
    <p>{{ en ? 'Based on the original open-source project' : '本教程基于开源项目' }} <a href="https://github.com/datawhalechina/vibe-vibe" target="_blank" rel="noopener noreferrer">Datawhale / Vibe Vibe</a>{{ en ? ', with model integration adapted by AICodeWith.' : '，由 AICodeWith 补充模型接入和实践配置。' }}</p>
    <p>{{ en ? 'Original content is licensed under' : '原项目采用' }} <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener noreferrer">CC BY-NC-SA 4.0</a>{{ en ? '.' : ' 许可协议。' }}</p>
  </footer>
</template>

<style scoped>
.acw-home-guide{margin:38px 0 42px;padding:34px 30px 26px;background:var(--vp-c-bg-soft);border:1px solid var(--vp-c-divider);border-radius:16px;text-align:center}
.acw-eyebrow{font-size:12px;font-weight:700;letter-spacing:.08em;color:var(--vp-c-brand-1)}
.acw-home-guide h2{border:0;margin:10px 0 0;padding:0;font-size:30px;font-weight:750;line-height:1.3}
.acw-guide-subtitle{margin:10px 0 22px;color:var(--vp-c-text-2);font-size:16px}
.acw-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:13px;margin:20px auto}
.acw-card{text-align:left;display:flex;flex-direction:column;gap:8px;min-width:0;padding:19px;border-radius:12px;background:var(--vp-c-bg);border:1px solid var(--vp-c-divider);color:var(--vp-c-text-1);text-decoration:none!important;transition:border-color .15s,transform .15s}
.acw-card:hover{border-color:var(--vp-c-brand-1);transform:translateY(-2px)}
.acw-number{color:var(--vp-c-brand-1);font-size:13px;font-weight:700;letter-spacing:.05em}
.acw-card strong{font-size:16px;line-height:1.4}.acw-card-copy{color:var(--vp-c-text-2);font-size:14px;line-height:1.6;flex-grow:1}.acw-card-link{color:var(--vp-c-brand-1);font-size:14px;font-weight:650;margin-top:8px}
.acw-primary{display:inline-flex;align-items:center;justify-content:center;min-height:44px;background:var(--vp-c-brand-3);color:var(--vp-button-brand-text,#fff)!important;padding:10px 24px;border-radius:22px;text-decoration:none!important;font-weight:650}
.acw-primary:hover{background:var(--vp-c-brand-2)}.acw-footnote{font-size:12px;color:var(--vp-c-text-3);margin:14px 0 0}
.acw-source-footer{text-align:center;border-top:1px solid var(--vp-c-divider);margin-top:42px;padding:24px 12px;color:var(--vp-c-text-2);font-size:13px;line-height:1.6}
.acw-source-footer p{margin:5px 0}
@media(max-width:768px){.acw-home-guide{padding:24px 16px}.acw-home-guide h2{font-size:24px}.acw-cards{grid-template-columns:1fr}.acw-card{padding:16px}}
</style>
