<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useData, useRoute, withBase } from 'vitepress'
import VPImage from 'vitepress/dist/client/theme-default/components/VPImage.vue'
import VPMenu from 'vitepress/dist/client/theme-default/components/VPMenu.vue'

const { theme } = useData()
const route = useRoute()
const home = withBase('/zh/')
const items = [
  { text: '模型平台', link: 'https://aicodewith.ai/zh' },
  { text: '工具配置教程', link: 'https://docs.aicodewith.ai/zh/docs/quickstart' },
  { text: '模型与价格', link: 'https://aicodewith.ai/zh/models' }
]

const dropdown = ref<HTMLElement>()
const trigger = ref<HTMLButtonElement>()
const popup = ref<HTMLElement>()
const open = ref(false)
const hoverOnly = ref(false)

function close() {
  open.value = false
  hoverOnly.value = false
}

function onPointerEnter(event: PointerEvent) {
  if (event.pointerType === 'mouse' && !open.value) {
    open.value = true
    hoverOnly.value = true
  }
}

function onPointerLeave(event: PointerEvent) {
  if (event.pointerType === 'mouse' && hoverOnly.value) close()
}

function toggle() {
  if (hoverOnly.value) {
    // A mouse click pins a menu that was already opened by hover.
    hoverOnly.value = false
  } else {
    open.value = !open.value
  }
}

function onFocusOut(event: FocusEvent) {
  if (event.relatedTarget instanceof Node && dropdown.value?.contains(event.relatedTarget)) return
  close()
}

function onOutsidePointerDown(event: PointerEvent) {
  if (event.target instanceof Node && !dropdown.value?.contains(event.target)) close()
}

function onEscape(event: KeyboardEvent) {
  if (!open.value) return
  event.preventDefault()
  event.stopPropagation()
  close()
  trigger.value?.focus()
}

function focusFirst() {
  open.value = true
  hoverOnly.value = false
  // The items are already in the DOM, but the popup's visibility changes next tick.
  requestAnimationFrame(() => popup.value?.querySelector<HTMLAnchorElement>('a')?.focus())
}

onMounted(() => document.addEventListener('pointerdown', onOutsidePointerDown))
onBeforeUnmount(() => document.removeEventListener('pointerdown', onOutsidePointerDown))
watch(() => route.path, close)
</script>

<template>
  <div class="VPNavBarTitle acw-brand-title">
    <div class="title">
      <slot name="nav-bar-title-before" />
      <a class="brand-home brand-logo" :href="home" aria-label="AICodeWith Vibe 首页">
        <VPImage v-if="theme.logo" class="logo" :image="theme.logo" />
      </a>

      <!-- The brand menu is a sibling of both home links, never inside an anchor. -->
      <div
        ref="dropdown"
        class="brand-dropdown"
        @pointerenter="onPointerEnter"
        @pointerleave="onPointerLeave"
        @focusout="onFocusOut"
        @keydown.esc="onEscape"
      >
        <button
          ref="trigger"
          class="brand-button"
          type="button"
          :aria-expanded="open"
          aria-haspopup="true"
          aria-controls="acw-brand-menu"
          @click="toggle"
          @keydown.down.prevent="focusFirst"
        >
          <span class="brand-text">AICodeWith<span class="vpi-chevron-down text-icon" aria-hidden="true" /></span>
        </button>
        <div
          id="acw-brand-menu"
          ref="popup"
          class="brand-popup"
          :class="{ 'is-open': open }"
          @focusin="hoverOnly = false"
          @click="close"
        >
          <VPMenu :items="items" />
        </div>
      </div>

      <a class="brand-home brand-vibe" :href="home" aria-label="Vibe 首页">Vibe</a>
      <slot name="nav-bar-title-after" />
    </div>
  </div>
</template>

<style scoped>
/* Keep the default VitePress title sizing and sidebar divider. */
.title {
  display: flex;
  align-items: center;
  width: 100%;
  height: var(--vp-nav-height);
  border-bottom: 1px solid transparent;
  white-space: nowrap;
  color: var(--vp-c-text-1);
  font-size: 16px;
  font-weight: 600;
}

@media (min-width: 960px) {
  .title {
    flex-shrink: 0;
  }
  :global(.VPNavBar.has-sidebar) .title {
    border-bottom-color: var(--vp-c-divider);
  }
}

.brand-home {
  display: inline-flex;
  align-items: center;
  height: 100%;
  flex-shrink: 0;
  color: inherit;
}

.brand-home:focus-visible,
.brand-button:focus-visible {
  outline: 2px solid var(--vp-c-brand-1);
  outline-offset: -2px;
  border-radius: 6px;
}

.brand-logo {
  margin-right: 8px;
}

.brand-logo :deep(.logo) {
  height: var(--vp-nav-logo-height);
}

/* Match the original right-side VitePress flyout's 14px/500 weight and chevron.
   Only remove its horizontal button padding for the inline brand wordmark. */
.brand-dropdown {
  position: relative;
  flex-shrink: 0;
}

.brand-button {
  display: flex;
  align-items: center;
  height: var(--vp-nav-height);
  padding: 0;
  color: var(--vp-c-text-1);
}

.brand-text {
  display: flex;
  align-items: center;
  line-height: var(--vp-nav-height);
  font-size: 14px;
  font-weight: 500;
  color: var(--vp-c-text-1);
  transition: color 0.25s;
}

.brand-button:hover .brand-text,
.brand-button[aria-expanded="true"] .brand-text {
  color: var(--vp-c-text-2);
}

.text-icon {
  margin-left: 4px;
  font-size: 14px;
}

.brand-vibe {
  margin-left: 5px;
}

/* Left alignment keeps all three existing links inside mobile viewports. */
.brand-popup {
  position: absolute;
  top: calc(var(--vp-nav-height) / 2 + 20px);
  left: 0;
  z-index: 20;
  opacity: 0;
  visibility: hidden;
  transition: opacity 0.25s, visibility 0.25s;
}

.brand-popup.is-open {
  opacity: 1;
  visibility: visible;
}
</style>
