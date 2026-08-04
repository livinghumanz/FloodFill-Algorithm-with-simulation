<template>
  <div id="app" class="app">
    <header class="app-header">Maze Demo — Vite + Vue</header>

    <section class="controls">
      <label>Rows <input v-model.number="rows" type="number" min="2"/></label>
      <label>Cols <input v-model.number="cols" type="number" min="2"/></label>
      <label>Start R <input v-model.number="startR" type="number" :min="0" :max="rows-1"/></label>
      <label>Start C <input v-model.number="startC" type="number" :min="0" :max="cols-1"/></label>
      <label>End R <input v-model.number="endR" type="number" :min="0" :max="rows-1"/></label>
      <label>End C <input v-model.number="endC" type="number" :min="0" :max="cols-1"/></label>
      <button @click="generate">Generate</button>
      <button @click="regenerate">Regenerate</button>
    </section>

    <Maze :rows="rows" :cols="cols" :start="[startR,startC]" :goal="[endR,endC]" @status="onStatus" ref="mazeComp"/>

    <footer class="status">{{status}}</footer>
  </div>
</template>

<script>
import { ref } from 'vue'
import Maze from './components/Maze.vue'

export default {
  name: 'App',
  components: { Maze },
  setup() {
    const rows = ref(12)
    const cols = ref(12)
    const startR = ref(0)
    const startC = ref(0)
    const endR = ref(11)
    const endC = ref(11)
    const status = ref('')
    const mazeComp = ref(null)

    function generate() {
      mazeComp.value && mazeComp.value.generate(parseInt(rows.value), parseInt(cols.value), [startR.value, startC.value], [endR.value, endC.value])
    }
    function regenerate() {
      mazeComp.value && mazeComp.value.regenerate()
    }
    function onStatus(s) { status.value = s }

    return { rows, cols, startR, startC, endR, endC, generate, regenerate, status, mazeComp, onStatus }
  }
}
</script>

<style>
:root{ --bg:#f6f8fa; --panel:#fff; --accent:#2980b9 }
body{font-family:Inter,Segoe UI,Arial,Helvetica,sans-serif;background:var(--bg);margin:0}
.app{max-width:1100px;margin:18px auto;padding:12px}
.app-header{font-size:18px;font-weight:600;margin-bottom:8px}
.controls{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px}
.controls label{font-size:13px;background:var(--panel);padding:6px;border-radius:6px;border:1px solid #e5e7eb}
.controls input{width:60px;margin-left:6px}
button{padding:8px 12px;border-radius:8px;border:0;background:var(--accent);color:#fff;cursor:pointer}
.status{margin-top:10px;font-family:monospace}
</style>
